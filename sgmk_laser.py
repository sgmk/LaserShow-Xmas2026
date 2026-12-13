#!/usr/bin/python3
"""
SGMK X-MAS UMTRUNK 2026 @ PONYHOF34 — Unified Rich Terminal CLI + HTML Web Laser Deck.

Launches BOTH:
  - A live true-color Rich terminal dashboard (with Braille CRT preview & single-key controls)
  - A live HTML/WebSocket control deck on http://0.0.0.0:8080 (synced in real time)
"""

import argparse
import asyncio
import json
import os
import select
import signal
import socket
import sys
import termios
import threading
import time
import tty
from typing import Any, Dict, List, Set, Tuple

from aiohttp import WSMsgType, web
from rich import box
from rich.console import Console
from rich.layout import Layout
from rich.live import Live
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from laser_engine import LaserEngine

WEB_HTML_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "web_ui.html")

# Unicode Braille subpixel bit mapping: (dx in 0..1, dy in 0..3) -> bit
BRAILLE_BITS = (
    (0x01, 0x08),
    (0x02, 0x10),
    (0x04, 0x20),
    (0x40, 0x80),
)


def get_local_ip() -> str:
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("10.255.255.255", 1))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"


def render_braille_canvas(
    strokes: List[List[Tuple[float, float, int, int, int]]],
    laser_enabled: bool,
    cols: int = 38,
    rows: int = 16,
) -> Text:
    """Render normalized [-1, 1] vector strokes onto a true-color Unicode Braille CRT grid."""
    pw = cols * 2
    ph = rows * 4
    bits = [[0] * cols for _ in range(rows)]
    colors: List[List[Tuple[int, int, int]]] = [[(0, 0, 0)] * cols for _ in range(rows)]

    def plot(px: int, py: int, r: int, g: int, b: int):
        if 0 <= px < pw and 0 <= py < ph:
            cx, cy = px // 2, py // 4
            bits[cy][cx] |= BRAILLE_BITS[py % 4][px % 2]
            cr, cg, cb = colors[cy][cx]
            if (r + g + b) >= (cr + cg + cb):
                colors[cy][cx] = (r, g, b)

    dim = 1.0 if laser_enabled else 0.48
    for st in strokes:
        if len(st) < 2:
            continue
        for i in range(len(st) - 1):
            x0, y0, r0, g0, b0 = st[i]
            x1, y1, _r1, _g1, _b1 = st[i + 1]
            peak = max(r0, g0, b0, 1)
            boost = min(3.2, 235.0 / peak) * dim
            rr = min(255, int(r0 * boost))
            gg = min(255, int(g0 * boost))
            bb = min(255, int(b0 * boost))

            sx0 = int(round((x0 * 0.45 + 0.5) * (pw - 1)))
            sy0 = int(round((-y0 * 0.45 + 0.5) * (ph - 1)))
            sx1 = int(round((x1 * 0.45 + 0.5) * (pw - 1)))
            sy1 = int(round((-y1 * 0.45 + 0.5) * (ph - 1)))

            steps = max(1, abs(sx1 - sx0), abs(sy1 - sy0))
            for k in range(steps + 1):
                t = k / float(steps)
                px = int(round(sx0 + (sx1 - sx0) * t))
                py = int(round(sy0 + (sy1 - sy0) * t))
                plot(px, py, rr, gg, bb)

    out = Text()
    for y in range(rows):
        for x in range(cols):
            bmask = bits[y][x]
            if bmask:
                r, g, b = colors[y][x]
                out.append(chr(0x2800 | bmask), style=f"rgb({r},{g},{b})")
            else:
                # Subtle oscilloscope crosshair dots
                if x == cols // 2 and y == rows // 2:
                    out.append("┼", style="rgb(40,80,50)")
                elif x == cols // 2 or y == rows // 2:
                    out.append("·", style="rgb(24,46,30)")
                else:
                    out.append(" ")
        if y < rows - 1:
            out.append("\n")
    return out


def make_bar(value: float, width: int = 16, color: str = "#39ff14") -> Text:
    v = max(0.0, min(1.0, value))
    filled = int(round(v * width))
    t = Text()
    t.append("█" * filled, style=color)
    t.append("░" * (width - filled), style="grey30")
    return t


class WebDeckServer:
    """Async aiohttp HTTP + WebSocket server running cleanly in a background thread."""

    def __init__(self, engine: LaserEngine, host: str = "0.0.0.0", port: int = 8080):
        self.engine = engine
        self.host = host
        self.port = port
        self._clients: Set[web.WebSocketResponse] = set()
        self._loop: asyncio.AbstractEventLoop | None = None
        self._thread: threading.Thread | None = None
        self._stop_future: asyncio.Future | None = None
        self.ready = threading.Event()
        self.error: str = ""

    def start(self):
        self._thread = threading.Thread(target=self._run_thread, name="web-deck", daemon=True)
        self._thread.start()
        self.ready.wait(timeout=3.0)

    def stop(self):
        if self._loop and self._stop_future and not self._stop_future.done():
            self._loop.call_soon_threadsafe(self._stop_future.set_result, True)
        if self._thread and self._thread.is_alive():
            self._thread.join(timeout=2.0)

    def _run_thread(self):
        self._loop = asyncio.new_event_loop()
        self._loop.set_exception_handler(lambda _loop, _ctx: None)
        asyncio.set_event_loop(self._loop)
        try:
            self._loop.run_until_complete(self._serve())
        except Exception as exc:
            self.error = str(exc)
            self.ready.set()
        finally:
            self._loop.close()

    async def _serve(self):
        app = web.Application()
        app.router.add_get("/", self._handle_index)
        app.router.add_get("/api/state", self._handle_get_state)
        app.router.add_post("/api/state", self._handle_post_state)
        app.router.add_post("/api/save", self._handle_save)
        app.router.add_get("/ws", self._handle_ws)

        runner = web.AppRunner(app, access_log=None)
        await runner.setup()
        site = web.TCPSite(runner, self.host, self.port)
        await site.start()
        self.ready.set()

        self._stop_future = self._loop.create_future()
        broadcast_task = asyncio.create_task(self._broadcast_loop())
        try:
            await self._stop_future
        finally:
            broadcast_task.cancel()
            for ws in list(self._clients):
                await ws.close()
            await runner.cleanup()

    async def _handle_index(self, _request: web.Request) -> web.StreamResponse:
        return web.FileResponse(WEB_HTML_PATH)

    async def _handle_get_state(self, _request: web.Request) -> web.Response:
        return web.json_response(self.engine.get_state_dict())

    async def _handle_post_state(self, request: web.Request) -> web.Response:
        patch = await request.json()
        new_state = self.engine.update(**patch)
        await self._broadcast_state(new_state)
        return web.json_response(new_state)

    async def _handle_save(self, _request: web.Request) -> web.Response:
        try:
            path = self.engine.save_config()
            return web.json_response({"ok": True, "path": path})
        except Exception as exc:
            return web.json_response({"ok": False, "error": str(exc)}, status=500)

    async def _handle_ws(self, request: web.Request) -> web.WebSocketResponse:
        ws = web.WebSocketResponse(heartbeat=20)
        await ws.prepare(request)
        self._clients.add(ws)
        try:
            await ws.send_json({"type": "state", "state": self.engine.get_state_dict()})
            async for msg in ws:
                if msg.type == WSMsgType.TEXT:
                    try:
                        data = json.loads(msg.data)
                        if data.get("type") == "update" and isinstance(data.get("patch"), dict):
                            new_state = self.engine.update(**data["patch"])
                            await self._broadcast_state(new_state)
                    except Exception:
                        pass
                elif msg.type == WSMsgType.ERROR:
                    break
        finally:
            self._clients.discard(ws)
        return ws

    async def _broadcast_state(self, st: Dict[str, Any]):
        payload = json.dumps({"type": "state", "state": st})
        for ws in list(self._clients):
            try:
                await ws.send_str(payload)
            except Exception:
                self._clients.discard(ws)

    async def _broadcast_loop(self):
        last_state_json = ""
        while True:
            await asyncio.sleep(0.05)  # ~20 Hz preview + instant state sync
            if not self._clients:
                continue
            st = self.engine.get_state_dict()
            # Keep UI in sync even when changed from the Rich terminal CLI!
            sync_keys = {k: st[k] for k in st if k not in ("fps", "points", "audio_level")}
            st_json = json.dumps(sync_keys, sort_keys=True)
            if st_json != last_state_json:
                last_state_json = st_json
                await self._broadcast_state(st)

            preview = json.dumps(self.engine.get_preview_payload())
            for ws in list(self._clients):
                try:
                    await ws.send_str(preview)
                except Exception:
                    self._clients.discard(ws)


def build_rich_dashboard(engine: LaserEngine, web_url: str, toast: str = "") -> Layout:
    st = engine.get_state_dict()
    with engine.lock:
        strokes = list(engine.preview_strokes)

    layout = Layout()
    layout.split_column(
        Layout(name="header", size=4),
        Layout(name="body", ratio=1),
        Layout(name="footer", size=4),
    )
    layout["body"].split_row(
        Layout(name="scope", ratio=5),
        Layout(name="controls", ratio=6),
    )
    scenes_live = st["scenes"]
    layout["controls"].split_column(
        Layout(name="scenes", size=min(14, max(10, len(scenes_live) + 2))),
        Layout(name="params", ratio=1),
    )

    # HEADER with SGMK Constructivist emblem
    hdr = Table.grid(expand=True)
    hdr.add_column(justify="left", ratio=3)
    hdr.add_column(justify="right", ratio=2)

    title_txt = Text()
    title_txt.append("■", style="bold #e6192e")
    title_txt.append("■ ", style="bold white")
    title_txt.append("SGMK X-MAS UMTRUNK 2026", style="bold white")
    title_txt.append(" // ", style="grey50")
    title_txt.append("PONYHOF34", style="bold #ffaa22")
    title_txt.append(f"\n  WEB UI: {web_url}", style="bold #00e5ff")
    if toast:
        title_txt.append(f"   [{toast}]", style="bold #39ff14")

    status_txt = Text()
    if st["laser_enabled"]:
        status_txt.append(" ◉ LASER LIVE ", style="bold black on #39ff14")
    else:
        status_txt.append(" ■ BLACKOUT / STANDBY ", style="bold white on #e6192e")
    dac_style = "#39ff14" if st["dac_connected"] else "#ffaa22"
    status_txt.append(f"\nDAC: {st['dac_name']}", style=dac_style)

    hdr.add_row(title_txt, status_txt)
    layout["header"].update(Panel(hdr, box=box.HEAVY, border_style="#e6192e" if not st["laser_enabled"] else "#39ff14"))

    # LEFT: LIVE BRAILLE CRT PREVIEW
    braille = render_braille_canvas(strokes, st["laser_enabled"], cols=38, rows=16)
    scope_sub = (
        f"[#00e5ff]FPS[/] {st['fps']:4.1f}  "
        f"[#00e5ff]PTS[/] {st['points']:4d}  "
        f"[#00e5ff]PPS[/] {st['pps']//1000}k  "
        f"[#ffaa22]SCENE[/] {st['scene'].upper()}"
    )
    layout["scope"].update(
        Panel(
            braille,
            title="[bold #39ff14]CRT VECTOR MONITOR[/]",
            subtitle=scope_sub,
            box=box.ROUNDED,
            border_style="#39ff14" if st["laser_enabled"] else "grey37",
        )
    )

    # RIGHT TOP: SCENE DECK
    sc_tbl = Table(box=None, expand=True, show_header=False, pad_edge=False, padding=(0, 1))
    sc_tbl.add_column("k", min_width=3, no_wrap=True)
    sc_tbl.add_column("name", min_width=16, no_wrap=True)
    sc_tbl.add_column("desc", ratio=1, no_wrap=True, overflow="ellipsis")
    for sc in scenes_live:
        active = sc["id"] == st["scene"]
        k_style = "bold black on #39ff14" if active else "bold #ffaa22"
        n_style = "bold #39ff14" if active else "bold white"
        d_style = "white" if active else "grey62"
        marker = "▶" if active else " "
        sc_tbl.add_row(
            Text(f" {sc['key']} ", style=k_style),
            Text(f"{marker}{sc['name']}", style=n_style),
            Text(sc["desc"], style=d_style),
        )
    layout["scenes"].update(Panel(sc_tbl, title=f"[bold #ffaa22]SCENE DECK (HOT-RELOAD v{st.get('reload_count', 0)})[/]", box=box.ROUNDED, border_style="grey42"))

    # RIGHT BOTTOM: PARAMETERS & CALIBRATION
    p_tbl = Table(box=None, expand=True, show_header=False, pad_edge=False)
    p_tbl.add_column("lbl", width=17, no_wrap=True)
    p_tbl.add_column("bar", width=21, no_wrap=True)
    p_tbl.add_column("val", justify="right", no_wrap=True)

    p_tbl.add_row(Text("Brightness [/]"), make_bar(st["brightness"], 16, "#39ff14"), f"[bold]{int(st['brightness']*100)}%[/]")
    p_tbl.add_row(Text("Scan Size [-/+]"), make_bar((st["scale"] - 0.1) / 0.8, 16, "#00e5ff"), f"[bold]{int(st['scale']*100)}%[/]")
    p_tbl.add_row(Text("Scan Rate [{/}]"), make_bar((st["pps"] - 10000) / 35000, 16, "#ffaa22"), f"[bold]{st['pps']} pps[/]")
    p_tbl.add_row(Text("Density [d/D]"), make_bar(st["density"], 16, "#ff66cc"), f"[bold]{int(st['density']*100)}%[/]")
    p_tbl.add_row(
        Text("Audio [v]"),
        make_bar(st["audio_level"], 16, "#e6192e" if st["audio_level"] > 0.7 else "#39ff14"),
        "[bold #39ff14]ON[/]" if st["audio_reactive"] else "[grey50]OFF[/]",
    )
    txt_clean = st["text"].replace("\n", " / ")
    p_tbl.add_row(
        Text("Live Text [c/l/m]"),
        Text(txt_clean[:18], style="bold #00e5ff"),
        Text.assemble(
            ("TxtLoop[l]:", "white"),
            ("ON" if st["cue_loop"] else "OFF", "bold #39ff14" if st["cue_loop"] else "grey50"),
            (" Auto:", "white"),
            ("ON" if st["auto_mode"] else "OFF", "bold #39ff14" if st["auto_mode"] else "grey50"),
        ),
    )
    p_tbl.add_row(
        Text("White Bal R/G/B"),
        Text(f"R:{st['r_trim']:.2f} G:{st['g_trim']:.2f} B:{st['b_trim']:.2f}", style="white"),
        Text(f"X:{'1' if st['invert_x'] else '0'} Y:{'1' if st['invert_y'] else '0'} RB[b]:{'1' if st['swap_rb'] else '0'}", style="grey78"),
    )
    layout["params"].update(Panel(p_tbl, title="[bold #00e5ff]HARDWARE & CALIBRATION[/]", box=box.ROUNDED, border_style="grey42"))

    # FOOTER HOTKEYS
    keys = Text(justify="center")
    items = [
        ("SPACE", "ARM/BLACKOUT", "bold white on #e6192e"),
        ("1-9", "Scene", "bold #ffaa22"),
        ("c", "Next Cue", "bold #00e5ff"),
        ("m", "Type Text", "bold #00e5ff"),
        ("[/]", "Bright", "bold #39ff14"),
        ("-/+", "Size", "bold #39ff14"),
        ("a", "Auto", "bold #ffaa22"),
        ("v", "Audio", "bold #ff66cc"),
        ("s", "Save", "bold white"),
        ("q", "Quit", "bold grey70"),
    ]
    for k, lbl, st_str in items:
        keys.append(f" {k} ", style=st_str)
        keys.append(f" {lbl}  ", style="grey78")
    layout["footer"].update(Panel(keys, box=box.ROUNDED, border_style="grey37"))
    return layout


def run_rich_cli(engine: LaserEngine, web_url: str):
    console = Console()
    stop_flag = [False]
    toast_msg = [""]
    toast_until = [0.0]
    cue_idx = [0]

    def set_toast(msg: str, secs: float = 2.5):
        toast_msg[0] = msg
        toast_until[0] = time.monotonic() + secs

    def on_sig(_s, _f):
        stop_flag[0] = True

    signal.signal(signal.SIGINT, on_sig)
    signal.signal(signal.SIGTERM, on_sig)

    is_tty = sys.stdin.isatty()
    old_term = termios.tcgetattr(sys.stdin) if is_tty else None

    try:
        if is_tty:
            tty.setcbreak(sys.stdin.fileno())

        with Live(build_rich_dashboard(engine, web_url), console=console, refresh_per_second=14, screen=True) as live:
            while not stop_flag[0]:
                if toast_msg[0] and time.monotonic() > toast_until[0]:
                    toast_msg[0] = ""

                # Non-blocking key read
                if is_tty and select.select([sys.stdin], [], [], 0.05)[0]:
                    ch = sys.stdin.read(1)
                    st = engine.get_state_dict()
                    if ch in ("q", "Q", "\x03", "\x1b"):
                        stop_flag[0] = True
                        break
                    elif ch == " ":
                        armed = engine.toggle_laser()
                        set_toast("LASER LIVE!" if armed else "BLACKOUT")
                    elif ch in "1234567890":
                        scenes_live = st["scenes"]
                        matched = next((sc for sc in scenes_live if sc.get("key") == ch), None)
                        if matched:
                            engine.update(scene=matched["id"])
                            set_toast(f"Scene -> {matched['name']}")
                    elif ch == "[":
                        engine.update(brightness=st["brightness"] - 0.05)
                    elif ch == "]":
                        engine.update(brightness=st["brightness"] + 0.05)
                    elif ch == "-":
                        engine.update(scale=st["scale"] - 0.05)
                    elif ch in ("+", "="):
                        engine.update(scale=st["scale"] + 0.05)
                    elif ch == "{":
                        engine.update(pps=st["pps"] - 1000)
                    elif ch == "}":
                        engine.update(pps=st["pps"] + 1000)
                    elif ch == ",":
                        engine.update(speed=st["speed"] - 0.2)
                    elif ch == ".":
                        engine.update(speed=st["speed"] + 0.2)
                    elif ch == "d":
                        engine.update(density=st["density"] - 0.1)
                    elif ch == "D":
                        engine.update(density=st["density"] + 0.1)
                    elif ch in ("l", "L"):
                        ns = engine.update(cue_loop=not st["cue_loop"])
                        set_toast(f"Loop All Texts {'ON' if ns['cue_loop'] else 'OFF'}")
                    elif ch in ("a", "A"):
                        ns = engine.update(auto_mode=not st["auto_mode"])
                        set_toast(f"Auto-Show {'ON' if ns['auto_mode'] else 'OFF'}")
                    elif ch in ("v", "V"):
                        ns = engine.update(audio_reactive=not st["audio_reactive"])
                        set_toast(f"Audio Reactive {'ON' if ns['audio_reactive'] else 'OFF'}")
                    elif ch in ("x", "X"):
                        ns = engine.update(invert_x=not st["invert_x"])
                        set_toast(f"Invert X {'ON' if ns['invert_x'] else 'OFF'}")
                    elif ch in ("y", "Y"):
                        ns = engine.update(invert_y=not st["invert_y"])
                        set_toast(f"Invert Y {'ON' if ns['invert_y'] else 'OFF'}")
                    elif ch in ("b", "B"):
                        ns = engine.update(swap_rb=not st["swap_rb"])
                        set_toast(f"Swap R<->B {'ON' if ns['swap_rb'] else 'OFF'}")
                    elif ch in ("c", "C"):
                        cues_live = st["cues"]
                        if cues_live:
                            cue_idx[0] = (cue_idx[0] + 1) % len(cues_live)
                            cue = cues_live[cue_idx[0]]
                            engine.update(text=cue["text"], scene="text", cue_loop=False)
                            set_toast(f"Cue -> {cue['label']}")
                    elif ch in ("s", "S"):
                        engine.save_config()
                        set_toast("Saved projector_config.json")
                    elif ch in ("m", "M"):
                        # Temporarily exit live screen to prompt for custom laser text
                        live.stop()
                        if old_term:
                            termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_term)
                        try:
                            console.print("\n[bold #00e5ff]Enter laser text[/] (use \\n for 2 lines, empty to cancel): ", end="")
                            new_txt = input().strip()
                            if new_txt:
                                engine.update(text=new_txt.replace("\\n", "\n"), scene="text")
                                set_toast(f"Text -> {new_txt}")
                        except EOFError:
                            pass
                        if is_tty:
                            tty.setcbreak(sys.stdin.fileno())
                        live.start()
                else:
                    time.sleep(0.05)

                live.update(build_rich_dashboard(engine, web_url, toast_msg[0]))
    finally:
        if old_term:
            termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_term)


def main():
    parser = argparse.ArgumentParser(description="SGMK X-mas Umtrunk 2026 Laser Deck (Rich CLI + HTML Web UI).")
    parser.add_argument("--host", default="0.0.0.0", help="Web server bind host (default: 0.0.0.0)")
    parser.add_argument("--port", type=int, default=8080, help="Web server port (default: 8080)")
    parser.add_argument("--arm", action="store_true", help="Start with laser ARMED immediately (default: safe STANDBY)")
    parser.add_argument("--sim", action="store_true", help="Run in simulator mode without opening Helios USB DAC")
    parser.add_argument("--web-only", action="store_true", help="Run only the HTML Web UI (no interactive TUI)")
    parser.add_argument("--cli-only", action="store_true", help="Run only the Rich terminal CLI (no Web UI)")
    args = parser.parse_args()

    engine = LaserEngine(simulate=args.sim, start_armed=args.arm)
    engine.start()

    web_server = None
    ip = get_local_ip()
    web_url = f"http://{ip}:{args.port}"

    if not args.cli_only:
        web_server = WebDeckServer(engine, host=args.host, port=args.port)
        web_server.start()
        if web_server.error:
            Console().print(f"[bold #e6192e]Web UI failed to bind port {args.port}:[/] {web_server.error}")
            web_url = "OFFLINE"

    try:
        if args.web_only:
            console = Console()
            console.print(
                Panel(
                    f"[bold white]SGMK X-MAS UMTRUNK 2026 // PONYHOF34[/]\n\n"
                    f"  [bold #00e5ff]Local UI:[/]   http://localhost:{args.port}\n"
                    f"  [bold #00e5ff]LAN / Phone:[/] {web_url}\n"
                    f"  [bold #39ff14]DAC Status:[/] {engine.dac_name}\n"
                    f"  [bold #ffaa22]Initial:[/]    {'ARMED' if args.arm else 'STANDBY (click ARM in browser)'}\n\n"
                    f"Press [bold]Ctrl+C[/] to blackout and shut down.",
                    title="[bold #e6192e]■[/][bold white]■ SGMK LASER SERVER[/]",
                    border_style="#39ff14",
                )
            )
            stop_evt = threading.Event()
            signal.signal(signal.SIGINT, lambda *_: stop_evt.set())
            signal.signal(signal.SIGTERM, lambda *_: stop_evt.set())
            while not stop_evt.is_set():
                time.sleep(0.2)
        else:
            run_rich_cli(engine, web_url)
    finally:
        engine.blackout()
        if web_server:
            web_server.stop()
        engine.stop()


if __name__ == "__main__":
    main()
