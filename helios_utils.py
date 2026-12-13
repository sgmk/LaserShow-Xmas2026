#!/usr/bin/env python3
"""Reusable Helios Laser DAC ctypes wrapper and safe ILDA path rasterizer."""

import ctypes
import math
import os
import time
from typing import List, Sequence, Tuple

MAX_COORD = 4095
CENTER = 2048.0

# Point tuple: (x_norm, y_norm, r, g, b) where x_norm, y_norm in [-1.0, 1.0], rgb in [0, 255]
Stroke = List[Tuple[float, float, int, int, int]]


class HeliosPoint(ctypes.Structure):
    _fields_ = [
        ("x", ctypes.c_uint16),
        ("y", ctypes.c_uint16),
        ("r", ctypes.c_uint8),
        ("g", ctypes.c_uint8),
        ("b", ctypes.c_uint8),
        ("i", ctypes.c_uint8),
    ]


class HeliosDAC:
    """Thin context-managed wrapper around libHeliosDacAPI.so."""

    def __init__(self, lib_path: str | None = None, dac_index: int = 0):
        if lib_path is None:
            lib_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "libHeliosDacAPI.so")
        self.lib_path = lib_path
        self.dac_index = dac_index
        self.lib = self._load_lib(lib_path)
        self.num_devices = 0

    @staticmethod
    def _load_lib(lib_path: str) -> ctypes.CDLL:
        lib = ctypes.cdll.LoadLibrary(lib_path)
        lib.OpenDevicesOnlyUsb.restype = ctypes.c_int
        lib.GetStatus.argtypes = [ctypes.c_uint]
        lib.GetStatus.restype = ctypes.c_int
        lib.GetName.argtypes = [ctypes.c_uint, ctypes.c_char_p]
        lib.GetName.restype = ctypes.c_int
        lib.GetFirmwareVersion.argtypes = [ctypes.c_uint]
        lib.GetFirmwareVersion.restype = ctypes.c_int
        lib.SetShutter.argtypes = [ctypes.c_uint, ctypes.c_bool]
        lib.SetShutter.restype = ctypes.c_int
        lib.Stop.argtypes = [ctypes.c_uint]
        lib.Stop.restype = ctypes.c_int
        lib.CloseDevices.restype = ctypes.c_int
        lib.WriteFrame.argtypes = [
            ctypes.c_uint,
            ctypes.c_int,
            ctypes.c_uint8,
            ctypes.POINTER(HeliosPoint),
            ctypes.c_int,
        ]
        lib.WriteFrame.restype = ctypes.c_int
        return lib

    def open(self) -> int:
        self.num_devices = self.lib.OpenDevicesOnlyUsb()
        if self.num_devices <= self.dac_index:
            self.lib.CloseDevices()
            raise RuntimeError(f"Helios DAC index {self.dac_index} not found (opened {self.num_devices}).")
        return self.num_devices

    def close(self):
        if self.num_devices > 0:
            for i in range(self.num_devices):
                self.lib.Stop(i)
                self.lib.SetShutter(i, False)
            self.lib.CloseDevices()
            self.num_devices = 0

    def __enter__(self):
        self.open()
        return self

    def __exit__(self, exc_type, exc, tb):
        self.close()

    def write_frame_blocking(self, frame, num_points: int, pps: int = 20000, timeout: float = 1.0) -> bool:
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            status = self.lib.GetStatus(self.dac_index)
            if status == 1:
                rc = self.lib.WriteFrame(self.dac_index, pps, 0, frame, num_points)
                if rc < 0:
                    raise RuntimeError(f"WriteFrame failed with code {rc}")
                return True
            if status < 0:
                raise RuntimeError(f"GetStatus failed with code {status}")
            time.sleep(0.001)
        return False

    def stop(self):
        self.lib.Stop(self.dac_index)
        self.lib.SetShutter(self.dac_index, False)


def norm_to_dac(x: float, y: float, scale: float = 0.5, invert_x: bool = False, invert_y: bool = False) -> Tuple[int, int]:
    """Convert normalized [-1, 1] coordinates into 12-bit Helios coordinates [0, 4095]."""
    if invert_x:
        x = -x
    if invert_y:
        y = -y
    half = 2047.0 * max(0.05, min(scale, 0.95))
    dx = int(round(CENTER + x * half))
    dy = int(round(CENTER + y * half))
    return max(0, min(MAX_COORD, dx)), max(0, min(MAX_COORD, dy))


def optimize_stroke_order(strokes: Sequence[Stroke]) -> List[Stroke]:
    """Greedy nearest-neighbor sorting (allowing stroke reversal) to minimize blanking jumps."""
    remaining = [list(s) for s in strokes if len(s) >= 2]
    if len(remaining) <= 1:
        return remaining

    ordered: List[Stroke] = [remaining.pop(0)]
    while remaining:
        ex, ey = ordered[-1][-1][0], ordered[-1][-1][1]
        best_idx = 0
        best_rev = False
        best_dist = float("inf")
        for idx, st in enumerate(remaining):
            d_fwd = math.hypot(st[0][0] - ex, st[0][1] - ey)
            if d_fwd < best_dist:
                best_dist = d_fwd
                best_idx = idx
                best_rev = False
            d_rev = math.hypot(st[-1][0] - ex, st[-1][1] - ey)
            if d_rev < best_dist:
                best_dist = d_rev
                best_idx = idx
                best_rev = True
        nxt = remaining.pop(best_idx)
        if best_rev:
            nxt.reverse()
        ordered.append(nxt)
    return ordered


def compile_strokes(
    strokes: Sequence[Stroke],
    scale: float = 0.45,
    invert_x: bool = False,
    invert_y: bool = False,
    swap_rb: bool = False,
    optimize_order: bool = True,
    max_visible_step: float = 0.015,
    max_blank_step: float = 0.06,
    corner_dwell: int = 5,
    blank_pre_dwell: int = 6,
    blank_post_dwell: int = 4,
    min_blank_transit: int = 10,
    max_points: int = 4000,
):
    """Compile normalized strokes into a HeliosPoint ctypes array with safe blanking & dwell."""
    raw_pts: List[Tuple[int, int, int, int, int, int]] = []

    def add_pt(xn: float, yn: float, r: int, g: int, b: int):
        dx, dy = norm_to_dac(xn, yn, scale=scale, invert_x=invert_x, invert_y=invert_y)
        intensity = max(r, g, b)
        if swap_rb:
            r, b = b, r
        raw_pts.append((dx, dy, r, g, b, intensity))

    def add_blank_move(x0: float, y0: float, x1: float, y1: float):
        dist = math.hypot(x1 - x0, y1 - y0)
        if dist < 1e-4:
            return
        steps = max(min_blank_transit, int(math.ceil(dist / max_blank_step)))
        for s in range(1, steps + 1):
            t = s / float(steps)
            add_pt(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, 0, 0, 0)

    valid_strokes = optimize_stroke_order(strokes) if optimize_order else [s for s in strokes if len(s) >= 2]
    if not valid_strokes:
        frame = (HeliosPoint * 2)()
        frame[0] = HeliosPoint(2048, 2048, 0, 0, 0, 0)
        frame[1] = HeliosPoint(2048, 2048, 0, 0, 0, 0)
        return frame, 2

    prev_end = valid_strokes[-1][-1][:2]

    for stroke in valid_strokes:
        sx, sy = stroke[0][0], stroke[0][1]
        # Blanked move from previous stroke's end to this stroke's start
        add_blank_move(prev_end[0], prev_end[1], sx, sy)
        # Settle blanked at start vertex before turning laser on
        for _ in range(blank_pre_dwell):
            add_pt(sx, sy, 0, 0, 0)

        # Trace stroke with linear interpolation and vertex dwell
        for idx in range(len(stroke) - 1):
            x0, y0, r0, g0, b0 = stroke[idx]
            x1, y1, r1, g1, b1 = stroke[idx + 1]
            if idx == 0:
                for _ in range(corner_dwell):
                    add_pt(x0, y0, r0, g0, b0)
            dist = math.hypot(x1 - x0, y1 - y0)
            steps = max(1, int(math.ceil(dist / max_visible_step)))
            for s in range(1, steps + 1):
                t = s / float(steps)
                x = x0 + (x1 - x0) * t
                y = y0 + (y1 - y0) * t
                r = int(round(r0 + (r1 - r0) * t))
                g = int(round(g0 + (g1 - g0) * t))
                b = int(round(b0 + (b1 - b0) * t))
                add_pt(x, y, r, g, b)
            for _ in range(corner_dwell):
                add_pt(x1, y1, r1, g1, b1)

        # Turn laser off and dwell briefly at stroke end before moving
        ex, ey = stroke[-1][0], stroke[-1][1]
        for _ in range(blank_post_dwell):
            add_pt(ex, ey, 0, 0, 0)
        prev_end = (ex, ey)

    # Cap to Helios 4095-point hardware limit via uniform subsampling if needed
    if len(raw_pts) > max_points:
        step = len(raw_pts) / float(max_points)
        raw_pts = [raw_pts[int(i * step)] for i in range(max_points)]

    npts = len(raw_pts)
    frame_type = HeliosPoint * npts
    frame = frame_type()
    for i, (dx, dy, r, g, b, inten) in enumerate(raw_pts):
        frame[i] = HeliosPoint(dx, dy, r, g, b, inten)
    return frame, npts


def circle_stroke(cx: float, cy: float, radius: float, r: int, g: int, b: int, segments: int = 48) -> Stroke:
    pts: Stroke = []
    for i in range(segments + 1):
        a = (2.0 * math.pi * i) / segments
        pts.append((cx + radius * math.cos(a), cy + radius * math.sin(a), r, g, b))
    return pts


def line_stroke(x0: float, y0: float, x1: float, y1: float, r: int, g: int, b: int) -> Stroke:
    return [(x0, y0, r, g, b), (x1, y1, r, g, b)]
