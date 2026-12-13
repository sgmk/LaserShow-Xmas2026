#!/usr/bin/env python3
"""Low-brightness diagnostic suite for verifying an ILDA laser projector on Helios DAC."""

import argparse
import signal
import sys
import time

from helios_utils import HeliosDAC, circle_stroke, compile_strokes, line_stroke


def build_brightness_circle(brightness: int, scale: float, invert_x: bool, invert_y: bool):
    strokes = [circle_stroke(0.0, 0.0, 0.55, 0, brightness, 0, segments=64)]
    return compile_strokes(strokes, scale=scale, invert_x=invert_x, invert_y=invert_y, corner_dwell=0)


def build_rgb_trio(brightness: int, scale: float, invert_x: bool, invert_y: bool):
    """Left=Red, Center=Green, Right=Blue circles to verify RGB channels & thresholds."""
    v = brightness
    strokes = [
        circle_stroke(-0.65, 0.0, 0.25, v, 0, 0, segments=40),
        circle_stroke(0.0, 0.0, 0.25, 0, v, 0, segments=40),
        circle_stroke(0.65, 0.0, 0.25, 0, 0, v, segments=40),
    ]
    return compile_strokes(strokes, scale=scale, invert_x=invert_x, invert_y=invert_y, corner_dwell=0)


def build_white_convergence(brightness: int, scale: float, invert_x: bool, invert_y: bool):
    """Single white circle + center cross to check R/G/B beam overlap/convergence."""
    v = brightness
    strokes = [
        circle_stroke(0.0, 0.0, 0.65, v, v, v, segments=60),
        line_stroke(-0.25, 0.0, 0.25, 0.0, v, v, v),
        line_stroke(0.0, -0.25, 0.0, 0.25, v, v, v),
    ]
    return compile_strokes(strokes, scale=scale, invert_x=invert_x, invert_y=invert_y, corner_dwell=3)


def build_orientation_f(brightness: int, scale: float, invert_x: bool, invert_y: bool):
    """
    Draw an upright letter 'F' + colored orientation cues:
      - Vertical spine on the LEFT (x=-0.35, y=-0.65..+0.65) in GREEN
      - Top bar extending RIGHT (+X) at TOP (+Y) in RED
      - Middle bar extending RIGHT (+X) in BLUE
    If upright and unmirrored: reads as 'F', RED on top, arms pointing right.
    """
    v = brightness
    strokes = [
        # Green vertical spine (bottom to top)
        line_stroke(-0.35, -0.65, -0.35, 0.65, 0, v, 0),
        # Red top bar extending +X (right) at +Y (top)
        line_stroke(-0.35, 0.65, 0.45, 0.65, v, 0, 0),
        # Blue middle bar extending +X (right)
        line_stroke(-0.35, 0.05, 0.25, 0.05, 0, 0, v),
    ]
    return compile_strokes(strokes, scale=scale, invert_x=invert_x, invert_y=invert_y, corner_dwell=6)


def build_mini_ilda(brightness: int, scale: float, invert_x: bool, invert_y: bool):
    """Mini ILDA test frame: outer square + inscribed circle + disconnected center X."""
    v = brightness
    square = [
        (-0.8, -0.8, 0, v, 0),
        (0.8, -0.8, 0, v, 0),
        (0.8, 0.8, 0, v, 0),
        (-0.8, 0.8, 0, v, 0),
        (-0.8, -0.8, 0, v, 0),
    ]
    strokes = [
        square,
        circle_stroke(0.0, 0.0, 0.78, v, 0, 0, segments=56),
        line_stroke(-0.3, -0.3, 0.3, 0.3, 0, 0, v),
        line_stroke(-0.3, 0.3, 0.3, -0.3, 0, 0, v),
    ]
    return compile_strokes(strokes, scale=scale, invert_x=invert_x, invert_y=invert_y, corner_dwell=6)


def play_frame(dac: HeliosDAC, frame, npts: int, pps: int, duration: float, stop_flag):
    t_end = time.monotonic() + duration
    count = 0
    while not stop_flag[0] and time.monotonic() < t_end:
        if dac.write_frame_blocking(frame, npts, pps=pps, timeout=0.25):
            count += 1
    return count


def main():
    parser = argparse.ArgumentParser(description="Low-brightness ILDA projector diagnostics.")
    parser.add_argument(
        "--test",
        choices=["all", "brightness", "rgb", "white", "orient", "ilda"],
        default="all",
        help="Which diagnostic stage to run (default: all)",
    )
    parser.add_argument("--brightness", type=int, default=70, help="Base brightness 1..255 (default: 70)")
    parser.add_argument("--pps", type=int, default=20000, help="Scan rate in pps (default: 20000)")
    parser.add_argument("--scale", type=float, default=0.45, help="Scan field size 0.05..0.9 (default: 0.45)")
    parser.add_argument("--seconds", type=float, default=3.5, help="Seconds per stage (default: 3.5)")
    parser.add_argument("--invert-x", action="store_true", help="Flip X axis")
    parser.add_argument("--invert-y", action="store_true", help="Flip Y axis")
    args = parser.parse_args()

    stop_flag = [False]

    def on_sig(_sig, _frm):
        stop_flag[0] = True

    signal.signal(signal.SIGINT, on_sig)
    signal.signal(signal.SIGTERM, on_sig)

    with HeliosDAC() as dac:
        if args.test in ("all", "brightness") and not stop_flag[0]:
            print("\n[1/5] BRIGHTNESS STEP (green circle: 30 -> 60 -> 100 -> 140)", flush=True)
            for lvl in (30, 60, 100, 140):
                if stop_flag[0]:
                    break
                frame, npts = build_brightness_circle(lvl, args.scale, args.invert_x, args.invert_y)
                print(f"  -> brightness={lvl}/255 ({npts} pts)", flush=True)
                play_frame(dac, frame, npts, args.pps, max(1.0, args.seconds / 3.0), stop_flag)

        if args.test in ("all", "rgb") and not stop_flag[0]:
            frame, npts = build_rgb_trio(args.brightness, args.scale, args.invert_x, args.invert_y)
            print(
                f"\n[2/5] RGB CHANNELS @ brightness={args.brightness}: "
                f"Left=RED, Center=GREEN, Right=BLUE ({npts} pts)",
                flush=True,
            )
            play_frame(dac, frame, npts, args.pps, args.seconds, stop_flag)

        if args.test in ("all", "white") and not stop_flag[0]:
            frame, npts = build_white_convergence(args.brightness, args.scale, args.invert_x, args.invert_y)
            print(
                f"\n[3/5] WHITE CONVERGENCE @ brightness={args.brightness}: "
                f"White circle + center cross ({npts} pts)",
                flush=True,
            )
            play_frame(dac, frame, npts, args.pps, args.seconds, stop_flag)

        if args.test in ("all", "orient") and not stop_flag[0]:
            frame, npts = build_orientation_f(args.brightness, args.scale, args.invert_x, args.invert_y)
            print(
                f"\n[4/5] ORIENTATION 'F' @ brightness={args.brightness}: "
                f"Green spine on left, RED bar on TOP pointing RIGHT, BLUE middle bar ({npts} pts)",
                flush=True,
            )
            play_frame(dac, frame, npts, args.pps, args.seconds, stop_flag)

        if args.test in ("all", "ilda") and not stop_flag[0]:
            frame, npts = build_mini_ilda(args.brightness, args.scale, args.invert_x, args.invert_y)
            print(
                f"\n[5/5] MINI ILDA CALIBRATION @ brightness={args.brightness}: "
                f"Green square + Red circle + Blue center X ({npts} pts)",
                flush=True,
            )
            play_frame(dac, frame, npts, args.pps, args.seconds, stop_flag)

        print("\nDiagnostics finished. Blanking and closing DAC.", flush=True)


if __name__ == "__main__":
    main()
