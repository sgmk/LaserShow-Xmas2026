#!/usr/bin/env python3
"""Thread-safe shared laser engine driving Helios DAC, audio reactivity, and live previews."""

import importlib
import json
import math
import os
import subprocess
import threading
import time
from dataclasses import asdict, dataclass
from typing import Any, Dict, List, Optional

import numpy as np

import scenes as scenes_mod
from helios_utils import HeliosDAC, Stroke, compile_strokes

CONFIG_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "projector_config.json")


@dataclass
class ShowState:
    laser_enabled: bool = False  # Starts in safe STANDBY/BLACKOUT unless --arm is passed
    scene: str = "sgmk_mark"
    auto_mode: bool = False
    auto_interval: float = 12.0
    cue_loop: bool = False
    cue_interval: float = 4.5
    text: str = "SGMK\nX-MAS"
    brightness: float = 0.40  # Safe default (40%)
    scale: float = 0.45
    pps: int = 25000
    density: float = 0.35  # 0.0 = max FPS / least flicker, 1.0 = max corner sharpness
    speed: float = 1.0
    invert_x: bool = True
    invert_y: bool = False
    swap_rb: bool = True
    r_trim: float = 1.0
    g_trim: float = 0.5833
    b_trim: float = 0.50
    audio_reactive: bool = False
    audio_gain: float = 2.0


class AudioEnvelopeReader:
    """Optional non-blocking PipeWire/PulseAudio RMS level reader via parec."""

    def __init__(self):
        self._stop = threading.Event()
        self._thread: Optional[threading.Thread] = None
        self._proc: Optional[subprocess.Popen] = None
        self.level: float = 0.0
        self.available: bool = False
        self.status: str = "idle"

    def start(self):
        if self._thread and self._thread.is_alive():
            return
        self._stop.clear()
        self._thread = threading.Thread(target=self._run, name="audio-meter", daemon=True)
        self._thread.start()

    def stop(self):
        self._stop.set()
        if self._proc:
            try:
                self._proc.terminate()
            except Exception:
                pass
            self._proc = None
        self.level = 0.0
        self.status = "off"

    def _run(self):
        try:
            self._proc = subprocess.Popen(
                ["parec", "--format=s16le", "--channels=1", "--rate=16000", "--latency-msec=30"],
                stdout=subprocess.PIPE,
                stderr=subprocess.DEVNULL,
            )
            self.available = True
            self.status = "listening"
            chunk_bytes = 512 * 2  # ~32ms window
            smooth = 0.0
            while not self._stop.is_set() and self._proc and self._proc.stdout:
                data = self._proc.stdout.read(chunk_bytes)
                if not data:
                    break
                samples = np.frombuffer(data, dtype=np.int16).astype(np.float32) / 32768.0
                rms = float(np.sqrt(np.mean(samples * samples))) if samples.size else 0.0
                # Fast attack, smooth decay
                target = min(1.0, rms * 5.0)
                smooth = target if target > smooth else smooth * 0.82 + target * 0.18
                self.level = smooth
        except FileNotFoundError:
            self.available = False
            self.status = "parec not found"
        except Exception as exc:
            self.available = False
            self.status = f"audio err: {exc}"
        finally:
            if self._proc:
                try:
                    self._proc.terminate()
                except Exception:
                    pass
                self._proc = None


class LaserEngine:
    """Runs the real-time Helios DAC output thread and shares state/preview with CLI & Web UI."""

    def __init__(self, simulate: bool = False, start_armed: bool = False):
        self.lock = threading.RLock()
        self.state = ShowState(laser_enabled=start_armed)
        self.simulate = simulate
        self._load_config()

        self._stop_evt = threading.Event()
        self._thread: Optional[threading.Thread] = None
        self._dac: Optional[HeliosDAC] = None
        self._audio = AudioEnvelopeReader()

        # Telemetry & live preview
        self.dac_connected: bool = False
        self.dac_name: str = "SIMULATOR" if simulate else "disconnected"
        self.last_error: str = ""
        self.fps: float = 0.0
        self.points: int = 0
        self.audio_level: float = 0.0
        self.preview_strokes: List[Stroke] = []
        self._anim_t: float = 0.0
        self._last_auto_switch: float = time.monotonic()
        self._last_cue_switch: float = time.monotonic()
        self._cue_index: int = 0
        self._was_enabled: bool = False
        self._scenes_path: str = os.path.abspath(scenes_mod.__file__)
        self._scenes_mtime: float = os.path.getmtime(self._scenes_path)
        self._last_reload_check: float = time.monotonic()
        self.reload_count: int = 0

    def _load_config(self):
        if not os.path.exists(CONFIG_PATH):
            return
        try:
            with open(CONFIG_PATH, "r", encoding="utf-8") as f:
                cfg = json.load(f)
            self.state.invert_x = bool(cfg.get("invert_x", self.state.invert_x))
            self.state.invert_y = bool(cfg.get("invert_y", self.state.invert_y))
            self.state.swap_rb = bool(cfg.get("swap_rb", self.state.swap_rb))
            self.state.pps = int(cfg.get("default_pps", self.state.pps))
            self.state.scale = float(cfg.get("default_scale", self.state.scale))
            self.state.density = float(cfg.get("default_density", self.state.density))
            cs = cfg.get("channel_scale", {})
            self.state.r_trim = float(cs.get("r", self.state.r_trim))
            self.state.g_trim = float(cs.get("g", self.state.g_trim))
            self.state.b_trim = float(cs.get("b", self.state.b_trim))
        except Exception as exc:
            self.last_error = f"Config load warning: {exc}"

    def save_config(self) -> str:
        with self.lock:
            s = self.state
            cfg = {
                "invert_x": s.invert_x,
                "invert_y": s.invert_y,
                "swap_rb": s.swap_rb,
                "white_reference_rgb": [
                    int(round(120 * s.r_trim)),
                    int(round(120 * s.g_trim)),
                    int(round(120 * s.b_trim)),
                ],
                "channel_scale": {
                    "r": round(s.r_trim, 4),
                    "g": round(s.g_trim, 4),
                    "b": round(s.b_trim, 4),
                },
                "default_pps": int(s.pps),
                "default_scale": round(s.scale, 3),
                "default_density": round(s.density, 3),
            }
        with open(CONFIG_PATH, "w", encoding="utf-8") as f:
            json.dump(cfg, f, indent=2)
        return CONFIG_PATH

    def start(self):
        if not self.simulate:
            try:
                dac = HeliosDAC()
                dac.open()
                import ctypes

                buf = ctypes.create_string_buffer(32)
                dac.lib.GetName(0, buf)
                self.dac_name = buf.value.decode("utf-8", errors="replace") or "Helios USB"
                dac.stop()
                self._dac = dac
                self.dac_connected = True
            except Exception as exc:
                self.last_error = f"DAC open failed (running in simulator mode): {exc}"
                self.dac_connected = False
                self.dac_name = "SIMULATOR (no DAC)"
                self._dac = None

        self._stop_evt.clear()
        self._thread = threading.Thread(target=self._loop, name="helios-render", daemon=True)
        self._thread.start()

    def stop(self):
        self._stop_evt.set()
        self._audio.stop()
        if self._thread and self._thread.is_alive():
            self._thread.join(timeout=1.5)
        if self._dac:
            try:
                self._dac.close()
            except Exception:
                pass
            self._dac = None
            self.dac_connected = False

    def update(self, **kwargs) -> Dict[str, Any]:
        valid_scenes = {s["id"] for s in scenes_mod.SCENE_LIST}
        with self.lock:
            for k, v in kwargs.items():
                if not hasattr(self.state, k):
                    continue
                if k == "scene" and v not in valid_scenes:
                    continue
                if k == "brightness":
                    v = max(0.05, min(1.0, float(v)))
                elif k == "scale":
                    v = max(0.10, min(0.90, float(v)))
                elif k == "pps":
                    v = max(10000, min(45000, int(v)))
                elif k == "density":
                    v = max(0.0, min(1.0, float(v)))
                elif k == "speed":
                    v = max(0.1, min(3.0, float(v)))
                elif k == "auto_interval":
                    v = max(3.0, min(120.0, float(v)))
                elif k == "cue_interval":
                    v = max(1.5, min(60.0, float(v)))
                elif k in ("r_trim", "g_trim", "b_trim"):
                    v = max(0.05, min(1.0, float(v)))
                elif k == "audio_gain":
                    v = max(0.2, min(5.0, float(v)))
                elif k in ("laser_enabled", "auto_mode", "cue_loop", "invert_x", "invert_y", "swap_rb", "audio_reactive"):
                    v = bool(v)
                elif k == "text":
                    v = str(v)[:36]
                setattr(self.state, k, v)

            if kwargs.get("cue_loop") is True:
                self.state.scene = "text"
                self.state.auto_mode = False
                self._last_cue_switch = time.monotonic()
                cues = scenes_mod.PROGRAM_CUES
                self._cue_index %= max(1, len(cues))
                self.state.text = cues[self._cue_index]["text"]
            elif "scene" in kwargs and kwargs["scene"] != "text":
                self.state.cue_loop = False

            if self.state.audio_reactive:
                self._audio.start()
            else:
                self._audio.stop()

            if "scene" in kwargs:
                self._last_auto_switch = time.monotonic()

            return self.get_state_dict()

    def toggle_laser(self) -> bool:
        with self.lock:
            self.state.laser_enabled = not self.state.laser_enabled
            return self.state.laser_enabled

    def blackout(self):
        with self.lock:
            self.state.laser_enabled = False
        if self._dac:
            try:
                self._dac.stop()
            except Exception:
                pass

    def get_state_dict(self) -> Dict[str, Any]:
        with self.lock:
            d = asdict(self.state)
            d.update(
                {
                    "dac_connected": self.dac_connected,
                    "dac_name": self.dac_name,
                    "fps": round(self.fps, 1),
                    "points": self.points,
                    "audio_level": round(self.audio_level, 3),
                    "audio_status": self._audio.status,
                    "last_error": self.last_error,
                    "reload_count": self.reload_count,
                    "scenes": scenes_mod.SCENE_LIST,
                    "cues": scenes_mod.PROGRAM_CUES,
                }
            )
            return d

    def _maybe_hot_reload_scenes(self, now: float):
        if (now - self._last_reload_check) < 0.45:
            return
        self._last_reload_check = now
        try:
            mtime = os.path.getmtime(self._scenes_path)
            if mtime != self._scenes_mtime:
                self._scenes_mtime = mtime
                importlib.reload(scenes_mod)
                with self.lock:
                    self.reload_count += 1
                    self.last_error = ""
        except Exception as exc:
            with self.lock:
                self.last_error = f"Hot-reload error (kept previous scenes): {exc}"

    def get_preview_payload(self) -> Dict[str, Any]:
        with self.lock:
            # Compact stroke list for WebSocket / CLI Braille preview
            strokes_compact = [
                [[round(p[0], 3), round(p[1], 3), p[2], p[3], p[4]] for p in st]
                for st in self.preview_strokes
            ]
            return {
                "type": "preview",
                "laser_enabled": self.state.laser_enabled,
                "scene": self.state.scene,
                "fps": round(self.fps, 1),
                "points": self.points,
                "pps": self.state.pps,
                "audio_level": round(self.audio_level, 3),
                "strokes": strokes_compact,
            }

    def _loop(self):
        last_tick = time.monotonic()
        frame_counter = 0
        fps_window_start = last_tick

        while not self._stop_evt.is_set():
            now = time.monotonic()
            dt = min(0.1, now - last_tick)
            last_tick = now

            self._maybe_hot_reload_scenes(now)
            scene_ids = [s["id"] for s in scenes_mod.SCENE_LIST]
            cues = scenes_mod.PROGRAM_CUES

            with self.lock:
                st = ShowState(**asdict(self.state))

            # Auto-show scene cycling
            if st.auto_mode and scene_ids and (now - self._last_auto_switch) >= st.auto_interval:
                cur_idx = scene_ids.index(st.scene) if st.scene in scene_ids else 0
                idx = (cur_idx + 1) % len(scene_ids)
                with self.lock:
                    self.state.scene = scene_ids[idx]
                    st.scene = scene_ids[idx]
                self._last_auto_switch = now

            # Loop all Ponyhof34 program texts
            if st.cue_loop and cues and (now - self._last_cue_switch) >= st.cue_interval:
                self._cue_index = (self._cue_index + 1) % len(cues)
                nxt_txt = cues[self._cue_index]["text"]
                with self.lock:
                    self.state.text = nxt_txt
                    self.state.scene = "text"
                    st.text = nxt_txt
                    st.scene = "text"
                self._last_cue_switch = now

            # Audio envelope
            if st.audio_reactive:
                env = min(1.0, self._audio.level * st.audio_gain)
            else:
                env = 0.0

            self._anim_t += dt * st.speed * (1.0 + 0.35 * env)

            # Generate logical strokes for BOTH preview and DAC output
            try:
                strokes = scenes_mod.render_scene(
                    scene_id=st.scene,
                    t=self._anim_t,
                    audio=env,
                    brightness=st.brightness,
                    r_trim=st.r_trim,
                    g_trim=st.g_trim,
                    b_trim=st.b_trim,
                    custom_text=st.text,
                )
            except Exception as exc:
                with self.lock:
                    self.last_error = f"Scene render error: {exc}"
                strokes = []

            # Map density [0.0..1.0] -> low-flicker fast scan vs high-sharpness dense scan
            d = st.density
            vis_step = 0.065 - 0.043 * d      # 0.065 (fast/no flicker) .. 0.022 (dense)
            blk_step = 0.14 - 0.08 * d        # 0.14 .. 0.06
            c_dwell = int(round(1 + 3 * d))   # 1 .. 4 pts
            pre_dw = int(round(2 + 3 * d))    # 2 .. 5 pts
            post_dw = int(round(1 + 2 * d))   # 1 .. 3 pts
            min_blk = int(round(3 + 5 * d))   # 3 .. 8 pts

            # Compile ILDA points (with bidirectional nearest-neighbor stroke optimizer)
            frame, npts = compile_strokes(
                strokes,
                scale=st.scale,
                invert_x=st.invert_x,
                invert_y=st.invert_y,
                swap_rb=st.swap_rb,
                optimize_order=True,
                max_visible_step=vis_step,
                max_blank_step=blk_step,
                corner_dwell=c_dwell,
                blank_pre_dwell=pre_dw,
                blank_post_dwell=post_dw,
                min_blank_transit=min_blk,
            )

            with self.lock:
                self.preview_strokes = strokes
                self.points = npts
                self.audio_level = env

            # Hardware output vs safe blanking
            if self._dac is not None:
                if st.laser_enabled:
                    try:
                        self._dac.write_frame_blocking(frame, npts, pps=st.pps, timeout=0.15)
                        self._was_enabled = True
                        if self.last_error:
                            with self.lock:
                                self.last_error = ""
                    except Exception as exc:
                        with self.lock:
                            self.last_error = f"DAC write error: {exc}"
                        # Auto-recover on closed/timeout errors (-1000 / -5007)
                        if "-1000" in str(exc) or "-5007" in str(exc):
                            try:
                                self._dac.close()
                                time.sleep(0.35)
                                self._dac.open()
                                import ctypes
                                buf = ctypes.create_string_buffer(32)
                                self._dac.lib.GetName(0, buf)
                                with self.lock:
                                    self.dac_name = buf.value.decode("utf-8", errors="replace") or "Helios USB"
                                    self.dac_connected = True
                                    self.last_error = ""
                            except Exception as re_exc:
                                with self.lock:
                                    self.last_error = f"DAC reconnect failed: {re_exc}"
                                time.sleep(0.8)
                        else:
                            time.sleep(0.03)
                else:
                    if self._was_enabled:
                        try:
                            self._dac.stop()
                        except Exception:
                            pass
                        self._was_enabled = False
                    time.sleep(0.03)
            else:
                # Simulator frame pacing (~30 fps)
                target_dt = max(0.025, npts / float(max(10000, st.pps)))
                time.sleep(min(0.04, target_dt))

            frame_counter += 1
            if now - fps_window_start >= 0.5:
                with self.lock:
                    self.fps = frame_counter / (now - fps_window_start)
                frame_counter = 0
                fps_window_start = now
