#!/usr/bin/env python3
"""Safe connection probe and test-pattern script for the Helios Laser DAC."""

import argparse
import ctypes
import math
import os
import signal
import sys
import time


class HeliosPoint(ctypes.Structure):
    _fields_ = [
        ("x", ctypes.c_uint16),
        ("y", ctypes.c_uint16),
        ("r", ctypes.c_uint8),
        ("g", ctypes.c_uint8),
        ("b", ctypes.c_uint8),
        ("i", ctypes.c_uint8),
    ]


def load_helios_lib(lib_path: str) -> ctypes.CDLL:
    lib = ctypes.cdll.LoadLibrary(lib_path)
    lib.OpenDevicesOnlyUsb.restype = ctypes.c_int
    lib.GetStatus.argtypes = [ctypes.c_uint]
    lib.GetStatus.restype = ctypes.c_int
    lib.GetName.argtypes = [ctypes.c_uint, ctypes.c_char_p]
    lib.GetName.restype = ctypes.c_int
    lib.GetFirmwareVersion.argtypes = [ctypes.c_uint]
    lib.GetFirmwareVersion.restype = ctypes.c_int
    lib.GetIsUsb.argtypes = [ctypes.c_uint]
    lib.GetIsUsb.restype = ctypes.c_int
    lib.GetSupportsHigherResolutions.argtypes = [ctypes.c_uint]
    lib.GetSupportsHigherResolutions.restype = ctypes.c_int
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


def make_circle_frame(
    num_points: int = 400,
    scale: float = 0.5,
    r: int = 0,
    g: int = 180,
    b: int = 0,
    intensity: int = 180,
):
    """Build a centered circle with smooth angle spacing (no sharp corners)."""
    frame_type = HeliosPoint * num_points
    frame = frame_type()
    center = 2048.0
    radius = 2047.0 * max(0.05, min(scale, 0.9))
    for idx in range(num_points):
        angle = (2.0 * math.pi * idx) / num_points
        x = int(round(center + radius * math.cos(angle)))
        y = int(round(center + radius * math.sin(angle)))
        frame[idx] = HeliosPoint(x, y, r, g, b, intensity)
    return frame, num_points


def make_square_frame(
    points_per_side: int = 100,
    corner_dwell: int = 10,
    scale: float = 0.5,
    r: int = 0,
    g: int = 180,
    b: int = 0,
    intensity: int = 180,
):
    """Build a centered square with corner dwell points for clean galvo corners."""
    center = 2048.0
    half = 2047.0 * max(0.05, min(scale, 0.9))
    corners = [
        (center - half, center - half),
        (center + half, center - half),
        (center + half, center + half),
        (center - half, center + half),
    ]
    pts = []
    for side in range(4):
        x0, y0 = corners[side]
        x1, y1 = corners[(side + 1) % 4]
        for _ in range(corner_dwell):
            pts.append((int(round(x0)), int(round(y0))))
        for step in range(points_per_side):
            t = step / float(points_per_side)
            x = int(round(x0 + (x1 - x0) * t))
            y = int(round(y0 + (y1 - y0) * t))
            pts.append((x, y))

    frame_type = HeliosPoint * len(pts)
    frame = frame_type()
    for idx, (x, y) in enumerate(pts):
        frame[idx] = HeliosPoint(x, y, r, g, b, intensity)
    return frame, len(pts)


def parse_color(color_name: str, brightness: int):
    v = max(0, min(255, brightness))
    colors = {
        "red": (v, 0, 0),
        "green": (0, v, 0),
        "blue": (0, 0, v),
        "white": (v, v, v),
        "cyan": (0, v, v),
        "magenta": (v, 0, v),
        "yellow": (v, v, 0),
    }
    return colors[color_name]


def main():
    parser = argparse.ArgumentParser(description="Helios Laser DAC probe & safe test pattern.")
    parser.add_argument(
        "--lib",
        default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "libHeliosDacAPI.so"),
        help="Path to libHeliosDacAPI.so",
    )
    parser.add_argument(
        "--pattern",
        choices=["none", "circle", "square"],
        default="none",
        help="Test pattern to emit ('none' probes DAC without opening shutter).",
    )
    parser.add_argument("--pps", type=int, default=20000, help="Scan rate in points/sec (default: 20000)")
    parser.add_argument("--seconds", type=float, default=5.0, help="Duration to output test pattern (default: 5s)")
    parser.add_argument("--scale", type=float, default=0.5, help="Scan field size 0.05..0.9 (default: 0.5)")
    parser.add_argument(
        "--color",
        choices=["red", "green", "blue", "white", "cyan", "magenta", "yellow"],
        default="green",
        help="Pattern color (default: green)",
    )
    parser.add_argument("--brightness", type=int, default=160, help="Color/intensity 0..255 (default: 160)")
    args = parser.parse_args()

    if not os.path.exists(args.lib):
        print(f"ERROR: Shared library not found at {args.lib}", file=sys.stderr)
        sys.exit(1)

    lib = load_helios_lib(args.lib)
    num_devices = lib.OpenDevicesOnlyUsb()
    print(f"OpenDevicesOnlyUsb() -> {num_devices} device(s)")

    if num_devices <= 0:
        print(
            "No Helios USB DAC opened. Check USB cable, udev rules, and group membership (plugdev / uaccess).",
            file=sys.stderr,
        )
        lib.CloseDevices()
        sys.exit(2)

    stop_requested = False

    def handle_sig(signum, _frame):
        nonlocal stop_requested
        stop_requested = True

    signal.signal(signal.SIGINT, handle_sig)
    signal.signal(signal.SIGTERM, handle_sig)

    try:
        for dac in range(num_devices):
            name_buf = ctypes.create_string_buffer(32)
            name_rc = lib.GetName(dac, name_buf)
            fw = lib.GetFirmwareVersion(dac)
            is_usb = lib.GetIsUsb(dac)
            hi_res = lib.GetSupportsHigherResolutions(dac)
            status = lib.GetStatus(dac)
            print(
                f"DAC[{dac}]: name={name_buf.value.decode('utf-8', errors='replace')!r} (rc={name_rc}), "
                f"firmware={fw}, is_usb={is_usb}, high_res={hi_res}, status={status}"
            )

        if args.pattern == "none":
            for dac in range(num_devices):
                lib.Stop(dac)
                lib.SetShutter(dac, False)
            print("Probe complete (no laser output sent).")
            return

        r, g, b = parse_color(args.color, args.brightness)
        if args.pattern == "circle":
            frame, npts = make_circle_frame(scale=args.scale, r=r, g=g, b=b, intensity=args.brightness)
        else:
            frame, npts = make_square_frame(scale=args.scale, r=r, g=g, b=b, intensity=args.brightness)

        pps = max(1000, min(args.pps, 40000))
        print(
            f"Sending '{args.pattern}' ({npts} pts @ {pps} pps, color={args.color}, "
            f"brightness={args.brightness}, scale={args.scale}) for {args.seconds:.1f}s... Press Ctrl+C to stop."
        )

        # HELIOS_FLAGS_DEFAULT = 0 (wait for current frame to finish, loop if starved)
        t_end = time.monotonic() + args.seconds
        frames_sent = 0
        while not stop_requested and time.monotonic() < t_end:
            ready = lib.GetStatus(0)
            if ready == 1:
                rc = lib.WriteFrame(0, pps, 0, frame, npts)
                if rc < 0:
                    print(f"WriteFrame error: {rc}", file=sys.stderr)
                    break
                frames_sent += 1
            elif ready < 0:
                print(f"GetStatus error: {ready}", file=sys.stderr)
                break
            else:
                time.sleep(0.002)

        print(f"Done. Sent {frames_sent} frame(s). Stopping and blanking DAC...")
    finally:
        for dac in range(num_devices):
            lib.Stop(dac)
            lib.SetShutter(dac, False)
        lib.CloseDevices()


if __name__ == "__main__":
    main()
