#!/usr/bin/env python3
"""White-balance and per-channel threshold calibration for Helios ILDA projector."""

import argparse
import json
import os
import signal
import time

from helios_utils import HeliosDAC, Stroke, circle_stroke, compile_strokes, line_stroke

# Simple single/multi-stroke vector digits in [-0.35..0.35] x [-0.45..0.45]
DIGITS = {
    "1": [[(0.0, -0.42), (0.0, 0.42)], [(-0.15, 0.28), (0.0, 0.42)]],
    "2": [[(-0.26, 0.28), (-0.12, 0.42), (0.14, 0.42), (0.26, 0.26), (0.26, 0.08), (-0.26, -0.42), (0.28, -0.42)]],
    "3": [[(-0.24, 0.34), (-0.08, 0.42), (0.16, 0.42), (0.26, 0.24), (0.14, 0.04), (-0.06, 0.04), (0.16, 0.0), (0.28, -0.22), (0.14, -0.42), (-0.14, -0.42), (-0.26, -0.32)]],
    "4": [[(0.16, -0.42), (0.16, 0.42), (-0.28, -0.06), (0.30, -0.06)]],
    "5": [[(0.24, 0.42), (-0.24, 0.42), (-0.24, 0.06), (0.14, 0.06), (0.26, -0.10), (0.26, -0.28), (0.12, -0.42), (-0.18, -0.42), (-0.26, -0.32)]],
    "6": [[(0.20, 0.36), (0.06, 0.42), (-0.16, 0.34), (-0.26, 0.06), (-0.26, -0.26), (-0.12, -0.42), (0.14, -0.42), (0.26, -0.26), (0.24, -0.04), (0.08, 0.06), (-0.24, 0.04)]],
}

# Candidate low-to-medium brightness white presets
WHITE_PRESET_SETS = {
    1: [
        ("1", (50, 50, 50), "Equal baseline (50, 50, 50)"),
        ("2", (55, 42, 100), "Boost Blue 2x (55, 42, 100)"),
        ("3", (60, 38, 145), "Boost Blue 3x, lower Green (60, 38, 145)"),
        ("4", (75, 38, 195), "Strong Blue + Red, low Green (75, 38, 195)"),
        ("5", (85, 40, 255), "Max Blue balance (85, 40, 255)"),
    ],
    2: [
        ("1", (60, 70, 120), "Balanced + G70 (60, 70, 120)"),
        ("2", (60, 100, 120), "More Green (60, 100, 120)"),
        ("3", (50, 120, 120), "Lower Red, strong G+B (50, 120, 120)"),
        ("4", (80, 120, 150), "Higher all channels (80, 120, 150)"),
        ("5", (70, 150, 180), "Strong G+B, moderate R (70, 150, 180)"),
    ],
}


def digit_strokes(ch: str, r: int, g: int, b: int, scale_xy: float = 0.75) -> list[Stroke]:
    strokes: list[Stroke] = []
    for poly in DIGITS.get(ch, []):
        strokes.append([(x * scale_xy, y * scale_xy, r, g, b) for x, y in poly])
    return strokes


def build_labeled_circle(label: str, r: int, g: int, b: int, scale: float, invert_x: bool, invert_y: bool):
    strokes = [circle_stroke(0.0, 0.0, 0.72, r, g, b, segments=56)]
    strokes.extend(digit_strokes(label, r, g, b, scale_xy=0.75))
    return compile_strokes(strokes, scale=scale, invert_x=invert_x, invert_y=invert_y, corner_dwell=5)


def play_frame(dac: HeliosDAC, frame, npts: int, pps: int, duration: float, stop_flag):
    t_end = time.monotonic() + duration
    while not stop_flag[0] and time.monotonic() < t_end:
        dac.write_frame_blocking(frame, npts, pps=pps, timeout=0.25)


def save_config(r: int, g: int, b: int, invert_x: bool, invert_y: bool):
    peak = float(max(r, g, b, 1))
    cfg = {
        "invert_x": invert_x,
        "invert_y": invert_y,
        "white_reference_rgb": [r, g, b],
        "channel_scale": {
            "r": round(r / peak, 4),
            "g": round(g / peak, 4),
            "b": round(b / peak, 4),
        },
        "default_pps": 20000,
        "default_scale": 0.45,
    }
    cfg_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "projector_config.json")
    with open(cfg_path, "w", encoding="utf-8") as f:
        json.dump(cfg, f, indent=2)
    print(f"Saved calibration to {cfg_path}:\n{json.dumps(cfg, indent=2)}")


def main():
    parser = argparse.ArgumentParser(description="Calibrate RGB white balance on Helios DAC.")
    parser.add_argument(
        "--mode",
        choices=["white", "blue", "custom"],
        default="white",
        help="white=cycle 5 numbered white presets, blue=step blue channel, custom=hold --rgb",
    )
    parser.add_argument("--set", type=int, choices=[1, 2], default=2, help="White preset set (default: 2)")
    parser.add_argument("--rgb", type=str, default="", help="Custom R,G,B (e.g. 60,38,160)")
    parser.add_argument("--save", action="store_true", help="Save --rgb as projector_config.json")
    parser.add_argument("--seconds", type=float, default=3.2, help="Seconds per preset (default: 3.2)")
    parser.add_argument("--pps", type=int, default=20000, help="Scan rate in pps (default: 20000)")
    parser.add_argument("--scale", type=float, default=0.45, help="Scan size (default: 0.45)")
    parser.add_argument("--no-invert-x", action="store_true", help="Disable invert_x (default is inverted)")
    parser.add_argument("--invert-y", action="store_true", help="Invert Y axis")
    args = parser.parse_args()

    invert_x = not args.no_invert_x

    if args.save:
        if not args.rgb:
            raise SystemExit("Pass --rgb R,G,B along with --save")
        r, g, b = [max(0, min(255, int(x.strip()))) for x in args.rgb.split(",")]
        save_config(r, g, b, invert_x=invert_x, invert_y=args.invert_y)
        if args.mode != "custom":
            return

    stop_flag = [False]

    def on_sig(_sig, _frm):
        stop_flag[0] = True

    signal.signal(signal.SIGINT, on_sig)
    signal.signal(signal.SIGTERM, on_sig)

    with HeliosDAC() as dac:
        if args.mode == "blue":
            levels = [("1", 30), ("2", 60), ("3", 100), ("4", 150), ("5", 200), ("6", 255)]
            print("BLUE CHANNEL RAMP (number inside circle matches step 1..6):", flush=True)
            for label, val in levels:
                if stop_flag[0]:
                    break
                frame, npts = build_labeled_circle(label, 0, 0, val, args.scale, invert_x, args.invert_y)
                print(f"  [{label}] Blue = {val}/255 ({npts} pts)", flush=True)
                play_frame(dac, frame, npts, args.pps, args.seconds, stop_flag)

        elif args.mode == "custom":
            if not args.rgb:
                raise SystemExit("Pass --rgb R,G,B with --mode custom")
            r, g, b = [max(0, min(255, int(x.strip()))) for x in args.rgb.split(",")]
            strokes = [
                circle_stroke(0.0, 0.0, 0.72, r, g, b, segments=60),
                line_stroke(-0.3, 0.0, 0.3, 0.0, r, g, b),
                line_stroke(0.0, -0.3, 0.0, 0.3, r, g, b),
            ]
            frame, npts = compile_strokes(strokes, scale=args.scale, invert_x=invert_x, invert_y=args.invert_y, corner_dwell=4)
            print(f"CUSTOM WHITE RGB=({r}, {g}, {b}) for {args.seconds:.1f}s ({npts} pts)", flush=True)
            play_frame(dac, frame, npts, args.pps, args.seconds, stop_flag)

        else:
            presets = WHITE_PRESET_SETS[args.set]
            print(f"WHITE BALANCE PRESETS [set {args.set}] (number drawn inside circle = preset 1..5):", flush=True)
            for label, (r, g, b), desc in presets:
                if stop_flag[0]:
                    break
                frame, npts = build_labeled_circle(label, r, g, b, args.scale, invert_x, args.invert_y)
                print(f"  [{label}] {desc} ({npts} pts)", flush=True)
                play_frame(dac, frame, npts, args.pps, args.seconds, stop_flag)

        print("Done. Blanking and closing DAC.", flush=True)


if __name__ == "__main__":
    main()
