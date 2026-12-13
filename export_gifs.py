#!/usr/bin/python3
"""Export all SGMK X-mas Umtrunk 2026 laser scenes as glowing neon animated GIFs."""

import argparse
import html
import math
import os
import time
from typing import Dict, List, Tuple

from PIL import Image, ImageChops, ImageDraw, ImageFilter

import scenes

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gifs")

# Per-scene (duration_sec, fps, start_t) tuned so each GIF captures the full story/episodes cleanly
SCENE_TIMING: Dict[str, Tuple[float, int, float]] = {
    "sgmk_mark": (4.0, 15, 0.0),
    "xmas_tree": (4.0, 15, 0.0),
    "mecha_bot": (4.0, 15, 0.0),
    "snowflake": (4.0, 15, 0.0),
    "gears": (4.0, 15, 0.0),
    "lissajous": (4.5, 15, 0.0),
    "tunnel": (4.0, 15, 0.0),
    "text": (5.0, 12, 0.0),
    "pony": (3.0, 16, 0.0),
    "hearts": (4.0, 15, 0.0),
    "unicorns": (4.6, 15, 0.0),
    "underworld": (21.0, 6, 0.0),        # 3 episodes x 7s
    "rudolph": (3.0, 18, 0.0),           # full 3-hurdle run
    "elephant_falls": (3.9, 16, 0.0),    # walk -> leap -> splash
    "hippo_unicorn": (4.0, 15, 0.0),
    "triceratops": (3.2, 16, 0.0),
    "moonset": (10.5, 8, 0.0),           # full moonset behind mountains
    "mario_dance": (3.2, 16, 0.0),
    "la_linea": (6.7, 12, 0.0),          # full Cavandoli skit
    "mosquito_strobe": (3.0, 18, 0.0),
    "mario_memorial": (24.0, 5, 0.0),    # 3 serene parts x 8s
    "concert_show": (25.0, 6, 0.0),      # 5 concert phases x 5s
    "water_waves": (4.6, 15, 0.0),
    "outrun": (3.6, 16, 0.0),
    "star_wars": (19.5, 7, 0.0),         # 3 Atari stages x 6.5s
    "chocolate": (3.6, 16, 0.0),
    "squirrel_sun": (4.0, 15, 0.0),
    "nonexistent_world": (5.0, 14, 0.0),
    "eternal_warp": (3.5, 16, 0.0),
    "eng_dead": (13.5, 7, 0.0),          # 3 roast slides x 4.5s
    "moose_candle_tree": (3.6, 14, 0.0),
    "kinetic_stripes": (16.0, 8, 0.0),   # 4 directions x 4s
    "snake_arcade": (10.0, 8, 0.0),
    "pink_panther": (5.9, 12, 0.0),      # prowl -> paint pink!
    "cube_6d": (5.5, 14, 0.0),
    "silly_doodle": (3.2, 16, 0.0),
    "clitoris_3d": (5.5, 14, 0.0),       # full 360 deg 3D turn
    "rocket_moon": (5.6, 12, 0.0),       # launch -> curve -> moon flag!
    "sleeping_rose": (4.8, 12, 0.0),
    "moire_grids": (8.0, 10, 0.0),
    "fox_bbq": (3.6, 15, 0.0),
    "graveyard_fireflies": (5.5, 12, 0.0),
    "pink_flamingo": (5.6, 14, 0.0),     # both legs + wobble!
    "machine_hall_rave": (4.0, 15, 0.0),
    "omega_attraktor": (4.0, 15, 0.0),
    "polytope_4d": (21.0, 6, 0.0),       # 3 regular 4D polytopes x 7s
}


def render_laser_frame(
    scene_id: str,
    t: float,
    size: int = 340,
    custom_text: str = "SGMK\nX-MAS",
    title_stamp: str = "",
) -> Image.Image:
    """Render one glowing CRT/laser frame onto an RGB PIL image."""
    strokes = scenes.render_scene(
        scene_id=scene_id,
        t=t,
        audio=0.18 * (0.5 + 0.5 * math.sin(t * 4.2)),
        brightness=0.95,
        r_trim=1.0,
        g_trim=1.0,
        b_trim=1.0,
        custom_text=custom_text,
    )

    bg = Image.new("RGB", (size, size), (4, 5, 8))
    glow_layer = Image.new("RGB", (size, size), (0, 0, 0))
    core_layer = Image.new("RGB", (size, size), (0, 0, 0))
    dg = ImageDraw.Draw(glow_layer)
    dc = ImageDraw.Draw(core_layer)

    cx = size * 0.5
    cy = size * 0.5
    rad = size * 0.44

    for st in strokes:
        if len(st) < 2:
            continue
        for i in range(len(st) - 1):
            x0, y0, r, g, b = st[i]
            x1, y1, _r1, _g1, _b1 = st[i + 1]
            p0 = (cx + x0 * rad, cy - y0 * rad)
            p1 = (cx + x1 * rad, cy - y1 * rad)
            # Vivid neon halo + bright crisp laser core
            dg.line((p0, p1), fill=(r, g, b), width=4)
            cr = min(255, int(r * 0.85 + 40))
            cg = min(255, int(g * 0.85 + 40))
            cb = min(255, int(b * 0.85 + 40))
            dc.line((p0, p1), fill=(cr, cg, cb), width=2)

    blurred = glow_layer.filter(ImageFilter.GaussianBlur(radius=3.2))
    out = ImageChops.add(bg, blurred)
    out = ImageChops.add(out, core_layer)

    if title_stamp:
        dt = ImageDraw.Draw(out)
        dt.text((8, size - 16), title_stamp, fill=(140, 165, 180))
    return out


def save_gif(frames: List[Image.Image], path: str, fps: int):
    duration_ms = max(20, int(round(1000.0 / fps)))
    # Quantize with adaptive palette for crisp neon colors and compact size
    pal_frames = [f.convert("P", palette=Image.ADAPTIVE, colors=96) for f in frames]
    pal_frames[0].save(
        path,
        save_all=True,
        append_images=pal_frames[1:],
        duration=duration_ms,
        loop=0,
        optimize=True,
    )


def write_gallery_html(scene_list, reel_frames_count: int):
    cards = []
    for idx, sc in enumerate(scene_list, start=1):
        fn = f"{idx:02d}_{sc['id']}.gif"
        fpath = os.path.join(OUT_DIR, fn)
        kb = (os.path.getsize(fpath) / 1024.0) if os.path.exists(fpath) else 0.0
        cards.append(
            f'<div class="card"><img src="{fn}" loading="lazy" />'
            f'<div class="meta"><b>{idx:02d}. {html.escape(sc["name"])}</b><span>{kb:.0f} KB</span></div>'
            f'<div class="desc">{html.escape(sc["desc"])}</div></div>'
        )
    total = len(scene_list)
    doc = (
        f'<!DOCTYPE html><html><head><meta charset="utf-8">'
        f'<title>SGMK X-MAS UMTRUNK 2026 — All {total} Laser Visuals</title>'
        f'<style>'
        f'body{{margin:0;background:#080a0e;color:#e6edf3;font-family:ui-monospace,Menlo,monospace;padding:20px;}}'
        f'h1{{font-size:20px;margin:0 0 6px;letter-spacing:.08em;}}'
        f'.sub{{color:#ffaa22;font-size:12px;margin-bottom:20px;}}'
        f'.reel{{background:#11151a;border:1px solid #26313c;padding:14px;display:inline-flex;align-items:center;gap:16px;margin-bottom:22px;}}'
        f'.reel img{{width:220px;height:220px;border:1px solid #26313c;}}'
        f'.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:14px;}}'
        f'.card{{background:#11151a;border:1px solid #26313c;padding:10px;}}'
        f'.card img{{width:100%;aspect-ratio:1/1;display:block;background:#040508;}}'
        f'.meta{{display:flex;justify-content:space-between;font-size:12px;margin-top:8px;color:#39ff14;}}'
        f'.meta span{{color:#7f8fa0;}}'
        f'.desc{{font-size:11px;color:#8fa0b0;margin-top:4px;}}'
        f'</style></head><body>'
        f'<h1>■ SGMK X-MAS UMTRUNK 2026 // PONYHOF34 — ALL {total} LASER VISUALS</h1>'
        f'<div class="sub">Offline laser-bloom GIF archive — generated live during the Umtrunk</div>'
        f'<div class="reel"><img src="00_SGMK_XMAS_2026_SHOWREEL.gif" /><div>'
        f'<div style="color:#39ff14;font-weight:700">00_SGMK_XMAS_2026_SHOWREEL.gif</div>'
        f'<div style="font-size:12px;color:#8fa0b0;margin-top:6px">Full {total}-scene compilation showreel ({reel_frames_count} frames)</div>'
        f'</div></div>'
        f'<div class="grid">{"".join(cards)}</div></body></html>'
    )
    gallery_path = os.path.join(OUT_DIR, "index.html")
    with open(gallery_path, "w", encoding="utf-8") as f:
        f.write(doc)
    return gallery_path


def main():
    parser = argparse.ArgumentParser(description="Export all SGMK laser visuals as neon GIFs + HTML gallery.")
    parser.add_argument("--skip-existing", action="store_true", help="Reuse existing individual scene GIFs, rebuild showreel & index.html")
    args = parser.parse_args()

    os.makedirs(OUT_DIR, exist_ok=True)
    t_start = time.monotonic()
    scene_list = scenes.SCENE_LIST
    print(f"Exporting {len(scene_list)} laser visuals to {OUT_DIR} ...")

    reel_frames: List[Image.Image] = []

    for idx, sc in enumerate(scene_list, start=1):
        sid = sc["id"]
        sname = sc["name"]
        dur, fps, t0 = SCENE_TIMING.get(sid, (4.0, 14, 0.0))
        n_frames = max(12, int(round(dur * fps)))
        out_path = os.path.join(OUT_DIR, f"{idx:02d}_{sid}.gif")

        if not (args.skip_existing and os.path.exists(out_path)):
            frames: List[Image.Image] = []
            for fi in range(n_frames):
                t = t0 + (fi / float(fps))
                txt = "SGMK\nX-MAS" if fi < n_frames // 2 else "PONYHOF\n34"
                frames.append(render_laser_frame(sid, t, size=340, custom_text=txt))
            save_gif(frames, out_path, fps=fps)
            kb = os.path.getsize(out_path) / 1024.0
            print(f"  [{idx:02d}/{len(scene_list)}] {os.path.basename(out_path):32s} {n_frames:3d} frames @ {fps:2d} fps ({kb:6.1f} KB)")
        else:
            kb = os.path.getsize(out_path) / 1024.0
            print(f"  [{idx:02d}/{len(scene_list)}] {os.path.basename(out_path):32s} (cached, {kb:6.1f} KB)")

        # Add a 10-frame highlight snippet of each scene into the full-night showreel!
        for k in range(10):
            sample_t = t0 + (dur * (k / 10.0))
            reel_frames.append(
                render_laser_frame(
                    sid,
                    sample_t,
                    size=260,
                    custom_text="SGMK\nX-MAS",
                    title_stamp=f"{idx:02d} {sname.upper()}",
                )
            )

    reel_path = os.path.join(OUT_DIR, "00_SGMK_XMAS_2026_SHOWREEL.gif")
    save_gif(reel_frames, reel_path, fps=8)
    reel_kb = os.path.getsize(reel_path) / 1024.0
    gallery_path = write_gallery_html(scene_list, len(reel_frames))
    elapsed = time.monotonic() - t_start
    print(f"\nShowreel saved: {reel_path} ({len(reel_frames)} frames, {reel_kb:.1f} KB)")
    print(f"Gallery saved:  {gallery_path} ({len(scene_list)} scenes)")
    print(f"Done in {elapsed:.1f}s!")


if __name__ == "__main__":
    main()
