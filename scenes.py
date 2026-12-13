#!/usr/bin/env python3
"""SGMK X-mas Umtrunk 2026 animated vector scenes and single-stroke ILDA font."""

import math
from typing import Dict, List, Sequence, Tuple

from helios_utils import Stroke, circle_stroke, line_stroke

# Normalized single-stroke vector font: x in [-0.45..0.45], y in [-0.5..0.5]
FONT: Dict[str, List[List[Tuple[float, float]]]] = {
    "A": [[(-0.4, -0.5), (0.0, 0.5), (0.4, -0.5)], [(-0.24, -0.1), (0.24, -0.1)]],
    "B": [[(-0.35, -0.5), (-0.35, 0.5), (0.15, 0.5), (0.35, 0.3), (0.35, 0.15), (0.15, 0.0), (-0.35, 0.0)],
          [(0.15, 0.0), (0.38, -0.15), (0.38, -0.35), (0.15, -0.5), (-0.35, -0.5)]],
    "C": [[(0.35, 0.32), (0.15, 0.5), (-0.15, 0.5), (-0.35, 0.25), (-0.35, -0.25), (-0.15, -0.5), (0.15, -0.5), (0.35, -0.32)]],
    "D": [[(-0.35, -0.5), (-0.35, 0.5), (0.1, 0.5), (0.35, 0.25), (0.35, -0.25), (0.1, -0.5), (-0.35, -0.5)]],
    "E": [[(0.35, 0.5), (-0.35, 0.5), (-0.35, -0.5), (0.35, -0.5)], [(-0.35, 0.0), (0.2, 0.0)]],
    "F": [[(0.35, 0.5), (-0.35, 0.5), (-0.35, -0.5)], [(-0.35, 0.02), (0.2, 0.02)]],
    "G": [[(0.35, 0.32), (0.15, 0.5), (-0.15, 0.5), (-0.35, 0.25), (-0.35, -0.25), (-0.15, -0.5), (0.2, -0.5), (0.35, -0.25), (0.35, 0.0), (0.05, 0.0)]],
    "H": [[(-0.35, -0.5), (-0.35, 0.5)], [(0.35, -0.5), (0.35, 0.5)], [(-0.35, 0.0), (0.35, 0.0)]],
    "I": [[(-0.22, 0.5), (0.22, 0.5)], [(0.0, 0.5), (0.0, -0.5)], [(-0.22, -0.5), (0.22, -0.5)]],
    "J": [[(-0.1, 0.5), (0.32, 0.5), (0.32, -0.25), (0.12, -0.5), (-0.15, -0.5), (-0.35, -0.28)]],
    "K": [[(-0.35, -0.5), (-0.35, 0.5)], [(0.35, 0.5), (-0.35, -0.05), (0.35, -0.5)]],
    "L": [[(-0.32, 0.5), (-0.32, -0.5), (0.35, -0.5)]],
    "M": [[(-0.4, -0.5), (-0.4, 0.5), (0.0, -0.05), (0.4, 0.5), (0.4, -0.5)]],
    "N": [[(-0.35, -0.5), (-0.35, 0.5), (0.35, -0.5), (0.35, 0.5)]],
    "O": [[(-0.15, 0.5), (0.15, 0.5), (0.35, 0.25), (0.35, -0.25), (0.15, -0.5), (-0.15, -0.5), (-0.35, -0.25), (-0.35, 0.25), (-0.15, 0.5)]],
    "P": [[(-0.35, -0.5), (-0.35, 0.5), (0.15, 0.5), (0.35, 0.3), (0.35, 0.12), (0.15, -0.05), (-0.35, -0.05)]],
    "Q": [[(-0.15, 0.5), (0.15, 0.5), (0.35, 0.25), (0.35, -0.25), (0.15, -0.5), (-0.15, -0.5), (-0.35, -0.25), (-0.35, 0.25), (-0.15, 0.5)],
          [(0.08, -0.22), (0.42, -0.52)]],
    "R": [[(-0.35, -0.5), (-0.35, 0.5), (0.15, 0.5), (0.35, 0.3), (0.35, 0.12), (0.15, -0.05), (-0.35, -0.05)],
          [(0.05, -0.05), (0.38, -0.5)]],
    "S": [[(0.32, 0.35), (0.12, 0.5), (-0.18, 0.5), (-0.35, 0.32), (-0.35, 0.14), (-0.12, 0.02), (0.18, -0.05), (0.35, -0.2), (0.35, -0.35), (0.15, -0.5), (-0.18, -0.5), (-0.35, -0.35)]],
    "T": [[(-0.38, 0.5), (0.38, 0.5)], [(0.0, 0.5), (0.0, -0.5)]],
    "U": [[(-0.35, 0.5), (-0.35, -0.25), (-0.15, -0.5), (0.15, -0.5), (0.35, -0.25), (0.35, 0.5)]],
    "V": [[(-0.38, 0.5), (0.0, -0.5), (0.38, 0.5)]],
    "W": [[(-0.42, 0.5), (-0.24, -0.5), (0.0, 0.08), (0.24, -0.5), (0.42, 0.5)]],
    "X": [[(-0.35, 0.5), (0.35, -0.5)], [(-0.35, -0.5), (0.35, 0.5)]],
    "Y": [[(-0.36, 0.5), (0.0, 0.0), (0.36, 0.5)], [(0.0, 0.0), (0.0, -0.5)]],
    "Z": [[(-0.35, 0.5), (0.35, 0.5), (-0.35, -0.5), (0.35, -0.5)]],
    "0": [[(-0.15, 0.5), (0.15, 0.5), (0.32, 0.25), (0.32, -0.25), (0.15, -0.5), (-0.15, -0.5), (-0.32, -0.25), (-0.32, 0.25), (-0.15, 0.5)],
          [(-0.22, -0.28), (0.22, 0.28)]],
    "1": [[(-0.18, 0.32), (0.04, 0.5), (0.04, -0.5)], [(-0.2, -0.5), (0.26, -0.5)]],
    "2": [[(-0.32, 0.3), (-0.12, 0.5), (0.16, 0.5), (0.32, 0.32), (0.32, 0.12), (-0.32, -0.5), (0.34, -0.5)]],
    "3": [[(-0.3, 0.36), (-0.1, 0.5), (0.18, 0.5), (0.32, 0.3), (0.16, 0.05), (-0.06, 0.05), (0.18, 0.0), (0.34, -0.22), (0.16, -0.5), (-0.16, -0.5), (-0.32, -0.35)]],
    "4": [[(0.18, -0.5), (0.18, 0.5), (-0.34, -0.08), (0.36, -0.08)]],
    "5": [[(0.3, 0.5), (-0.3, 0.5), (-0.3, 0.08), (0.14, 0.08), (0.32, -0.1), (0.32, -0.32), (0.14, -0.5), (-0.2, -0.5), (-0.32, -0.36)]],
    "6": [[(0.24, 0.42), (0.06, 0.5), (-0.2, 0.4), (-0.32, 0.08), (-0.32, -0.3), (-0.14, -0.5), (0.16, -0.5), (0.32, -0.3), (0.28, -0.05), (0.1, 0.08), (-0.3, 0.05)]],
    "7": [[(-0.32, 0.5), (0.32, 0.5), (-0.12, -0.5)]],
    "8": [[(0.0, 0.02), (-0.26, 0.16), (-0.26, 0.38), (-0.08, 0.5), (0.08, 0.5), (0.26, 0.38), (0.26, 0.16), (0.0, 0.02), (0.3, -0.16), (0.3, -0.36), (0.12, -0.5), (-0.12, -0.5), (-0.3, -0.36), (-0.3, -0.16), (0.0, 0.02)]],
    "9": [[(0.3, 0.08), (0.12, -0.04), (-0.16, -0.04), (-0.32, 0.12), (-0.32, 0.34), (-0.14, 0.5), (0.16, 0.5), (0.32, 0.3), (0.32, -0.22), (0.12, -0.5), (-0.2, -0.5)]],
    "-": [[(-0.24, 0.0), (0.24, 0.0)]],
    "+": [[(-0.26, 0.0), (0.26, 0.0)], [(0.0, -0.26), (0.0, 0.26)]],
    "!": [[(0.0, 0.5), (0.0, -0.15)], [(0.0, -0.38), (0.0, -0.48)]],
    ".": [[(-0.04, -0.42), (0.04, -0.42), (0.04, -0.5), (-0.04, -0.5), (-0.04, -0.42)]],
    ":": [[(0.0, 0.22), (0.0, 0.12)], [(0.0, -0.18), (0.0, -0.28)]],
    "/": [[(-0.28, -0.5), (0.28, 0.5)]],
    "@": [[(0.18, -0.16), (0.18, 0.16), (-0.05, 0.2), (-0.18, 0.05), (-0.15, -0.16), (0.06, -0.18), (0.26, -0.12), (0.36, 0.1), (0.25, 0.42), (-0.15, 0.46), (-0.38, 0.2), (-0.38, -0.24), (-0.14, -0.48), (0.24, -0.44)]],
    "*": [[(0.0, -0.32), (0.0, 0.32)], [(-0.28, -0.16), (0.28, 0.16)], [(-0.28, 0.16), (0.28, -0.16)]],
    "&": [[(0.34, -0.5), (-0.28, 0.2), (-0.24, 0.42), (-0.05, 0.5), (0.14, 0.4), (0.12, 0.18), (-0.32, -0.18), (-0.3, -0.4), (-0.08, -0.5), (0.16, -0.44), (0.34, -0.12)]],
}

SCENE_LIST = [
    {"id": "sgmk_mark", "key": "1", "name": "SGMK Mark", "desc": "Swiss Constructivist emblem + gear"},
    {"id": "xmas_tree", "key": "2", "name": "CRT X-Mas Tree", "desc": "Flyer oscilloscope tree + twinkling star"},
    {"id": "mecha_bot", "key": "3", "name": "Mecha-Bot", "desc": "Antler robot + LED eyes + synth mouth"},
    {"id": "snowflake", "key": "4", "name": "Snowflake", "desc": "Spinning calibrated white/cyan crystal"},
    {"id": "gears", "key": "5", "name": "Mecha Gears", "desc": "Interlocking counter-rotating cogwheels"},
    {"id": "lissajous", "key": "6", "name": "Synth Scope", "desc": "Evolving modular XY Lissajous waves"},
    {"id": "tunnel", "key": "7", "name": "Beam Tunnel", "desc": "Spinning rave vortex polygons"},
    {"id": "text", "key": "8", "name": "Live Text", "desc": "Custom banner / Ponyhof34 program cues"},
    {"id": "pony", "key": "9", "name": "Rainbow Pony", "desc": "Galloping Ponyhof34 rainbow pony"},
    {"id": "hearts", "key": "0", "name": "Flying Hearts", "desc": "Swarm of pulsing kawaii hearts"},
    {"id": "unicorns", "key": "u", "name": "Unicorn Rainbow", "desc": "Einhörner rennen über den Regenbogen"},
    {"id": "underworld", "key": "k", "name": "X-Mas Underworld", "desc": "Krampus, Höllenfeuer & Rauhnächte (3 Ep.)"},
    {"id": "rudolph", "key": "r", "name": "Rudolph 3x Jump", "desc": "Dreifacher Hindernissprung von Rudolph"},
    {"id": "elephant_falls", "key": "e", "name": "Elefant Wasserfall", "desc": "Wasserfall + abspringender Elefant!"},
    {"id": "hippo_unicorn", "key": "h", "name": "Flug-Nilpferd", "desc": "Fliegendes Nilpferd mit Einhorn & Flügeln"},
    {"id": "triceratops", "key": "t", "name": "Triceratops", "desc": "Knabbert Zuckerrohr & rennt aus der Prärie!"},
    {"id": "moonset", "key": "m", "name": "Monduntergang", "desc": "Viele funkelnde Sterne & Monduntergang"},
    {"id": "mario_dance", "key": "d", "name": "Super Mario Dance", "desc": "Super Mario am Tanzen + Münze & Stern!"},
    {"id": "la_linea", "key": "l", "name": "La Linea", "desc": "Laufende Linie mit Unterbruch am Boden"},
    {"id": "mosquito_strobe", "key": "z", "name": "Strobo-Stechmücke", "desc": "Stroboskop-Spirale mit Stechmücke"},
    {"id": "mario_memorial", "key": "p", "name": "Mario Memorial", "desc": "In memory of Mario Purkathofer (1974-2026)"},
    {"id": "concert_show", "key": "f", "name": "Concert Laser Show", "desc": "Festival-Beams: Liquid Sky, Fächer & Tunnel"},
    {"id": "water_waves", "key": "w", "name": "Wasser & Wellen", "desc": "Wassertropfen, Wellenringe & Ozeanwellen"},
    {"id": "outrun", "key": "o", "name": "Outrun 1986", "desc": "Synthwave Sunset, 3D Neon Grid & Mountains"},
    {"id": "star_wars", "key": "s", "name": "Star Wars Vector", "desc": "Atari XY Vector Arcade: TIEs & Trench Run!"},
    {"id": "chocolate", "key": "c", "name": "Schokolade", "desc": "Schweizer Schoggi-Tafel + abbrechendes Stückli"},
    {"id": "squirrel_sun", "key": "q", "name": "Eichhörnchen", "desc": "Eichhörnchen ruft der strahlenden Sonne zu"},
    {"id": "nonexistent_world", "key": "n", "name": "Unmögliche Welt", "desc": "Psychedelische Welt, die es nicht gibt"},
    {"id": "eternal_warp", "key": "i", "name": "Ewige Beschleunigung", "desc": "Shepard-Starfield: immer schneller, ohne schneller zu werden!"},
    {"id": "eng_dead", "key": "x", "name": "Engineering is Dead", "desc": "Programmer-Roast: RIP Coders & Just Prompt!"},
    {"id": "moose_candle_tree", "key": "e", "name": "Kerzenbaum & Elch", "desc": "Laubbaum voller Christkerzen + Elch!"},
    {"id": "kinetic_stripes", "key": "b", "name": "Kinetic Stripes", "desc": "Offene Stripes: horiz/vert, innen↔außen"},
    {"id": "snake_arcade", "key": "k", "name": "Arcade Snake", "desc": "Retro-Snake jagt & frisst glühende Snacks!"},
    {"id": "pink_panther", "key": "p", "name": "Rosaroter Panther", "desc": "Auf Zehenspitzen + Pinsel in Aktion!"},
    {"id": "cube_6d", "key": "6D", "name": "6D Hypercube", "desc": "Echter 6-dimensionaler Würfel (Hexerakt) in Bewegung!"},
    {"id": "silly_doodle", "key": "8=", "name": "Silly Doodle", "desc": "Cheeky childish notebook doodle"},
    {"id": "clitoris_3d", "key": "3D", "name": "3D Rainbow Clitoris", "desc": "Anatomische 3D-Klitoris rotierend in Regenbogenfarben"},
    {"id": "rocket_moon", "key": "rm", "name": "Mondrakete", "desc": "Rakete fliegt zum Mond + Landung!"},
    {"id": "sleeping_rose", "key": "sr", "name": "Schlafende Rose", "desc": "Sanft atmende schlafende Rose mit Zzz"},
    {"id": "moire_grids", "key": "mg", "name": "Moiré Grids", "desc": "Overlapping dense grids scaling slowly"},
    {"id": "fox_bbq", "key": "fx", "name": "Fuchs Grillt Huhn", "desc": "Fuchs im Wald am Lagerfeuer grillt ein Huhn!"},
    {"id": "graveyard_fireflies", "key": "gf", "name": "Glühwürmchen Friedhof", "desc": "Tanzende Glühwürmchen über dem Friedhof"},
    {"id": "pink_flamingo", "key": "fl", "name": "Pink Flamingo", "desc": "Lustiger rosa Flamingo tanzt auf einem Bein!"},
    {"id": "machine_hall_rave", "key": "mh", "name": "Machine Hall Rave", "desc": "Party people & animals dancing in a machine hall!"},
    {"id": "omega_attraktor", "key": "om", "name": "Omega Attraktor", "desc": "Live Synth Set + Strange Attractor & Psychedelic Visuals"},
    {"id": "polytope_4d", "key": "4D", "name": "4D Polytopes (W-Color)", "desc": "16-Cell, Tesseract & 5-Cell: 4th dimension encoded in color!"},
]

PROGRAM_CUES = [
    {"label": "SGMK X-MAS", "text": "SGMK\nX-MAS"},
    {"label": "PONYHOF34", "text": "PONYHOF\n34"},
    {"label": "BLINKESHIT", "text": "BLINKE\nSHIT!"},
    {"label": "RACLETTE", "text": "RACLETTE\n19:30"},
    {"label": "FOOBAR", "text": "FOOBAR\n20:30"},
    {"label": "LEAN DJ/VJ", "text": "LEAN\n22:00"},
    {"label": "STAHL LIVE", "text": "STAHL\n23:00"},
    {"label": "OMEGA", "text": "OMEGA\nATTRAKTOR"},
]


def calibrate_rgb(
    r: float,
    g: float,
    b: float,
    brightness: float,
    r_trim: float,
    g_trim: float,
    b_trim: float,
) -> Tuple[int, int, int]:
    """Apply master brightness and per-channel white-balance trim (0..255 output)."""
    br = max(0.0, min(1.0, brightness))
    cr = int(round(max(0.0, min(255.0, r * br * r_trim))))
    cg = int(round(max(0.0, min(255.0, g * br * g_trim))))
    cb = int(round(max(0.0, min(255.0, b * br * b_trim))))
    return cr, cg, cb


def _rot(x: float, y: float, angle: float) -> Tuple[float, float]:
    c, s = math.cos(angle), math.sin(angle)
    return x * c - y * s, x * s + y * c


def _poly_stroke(pts: Sequence[Tuple[float, float]], rgb: Tuple[int, int, int]) -> Stroke:
    r, g, b = rgb
    return [(x, y, r, g, b) for x, y in pts]


def _gear_pts(cx: float, cy: float, r_inner: float, r_outer: float, teeth: int, phase: float) -> List[Tuple[float, float]]:
    pts: List[Tuple[float, float]] = []
    step = (2.0 * math.pi) / teeth
    for i in range(teeth):
        a0 = phase + i * step
        a1 = a0 + step * 0.22
        a2 = a0 + step * 0.34
        a3 = a0 + step * 0.66
        a4 = a0 + step * 0.78
        pts.append((cx + r_inner * math.cos(a0), cy + r_inner * math.sin(a0)))
        pts.append((cx + r_inner * math.cos(a1), cy + r_inner * math.sin(a1)))
        pts.append((cx + r_outer * math.cos(a2), cy + r_outer * math.sin(a2)))
        pts.append((cx + r_outer * math.cos(a3), cy + r_outer * math.sin(a3)))
        pts.append((cx + r_inner * math.cos(a4), cy + r_inner * math.sin(a4)))
    pts.append(pts[0])
    return pts


def render_text_strokes(
    text: str,
    rgb: Tuple[int, int, int],
    cx: float = 0.0,
    cy: float = 0.0,
    max_width: float = 1.65,
    max_height: float = 0.65,
    scroll_x: float = 0.0,
) -> List[Stroke]:
    """Render single or multi-line uppercase vector text centered at (cx, cy)."""
    raw_lines = [ln.strip().upper() for ln in text.replace("\\n", "\n").splitlines() if ln.strip()]
    if not raw_lines:
        raw_lines = ["SGMK"]
    lines = raw_lines[:2]
    num_lines = len(lines)
    strokes: List[Stroke] = []

    line_h = max_height if num_lines == 1 else max_height * 0.72
    line_gap = line_h * 1.28

    for li, line in enumerate(lines):
        n = max(1, len(line))
        char_pitch = min(line_h * 0.95, max_width / max(1.0, n))
        char_w = char_pitch * 0.85
        char_h = min(line_h, char_pitch * 1.22)
        total_w = (n - 1) * char_pitch
        y_off = cy if num_lines == 1 else cy + (0.5 - li) * line_gap
        start_x = cx - total_w * 0.5 + scroll_x

        for ci, ch in enumerate(line):
            glyph = FONT.get(ch)
            if not glyph:
                continue
            gx = start_x + ci * char_pitch
            if gx < -1.1 or gx > 1.1:
                continue
            for poly in glyph:
                pts = [(gx + px * char_w, y_off + py * char_h) for px, py in poly]
                strokes.append(_poly_stroke(pts, rgb))
    return strokes


def render_scene(
    scene_id: str,
    t: float,
    audio: float,
    brightness: float,
    r_trim: float,
    g_trim: float,
    b_trim: float,
    custom_text: str = "SGMK\nX-MAS",
) -> List[Stroke]:
    """Generate normalized [-1, 1] colored strokes for the requested scene at time t."""

    def col(r: float, g: float, b: float) -> Tuple[int, int, int]:
        return calibrate_rgb(r, g, b, brightness, r_trim, g_trim, b_trim)

    white = col(255, 255, 255)
    red = col(255, 0, 0)
    green = col(0, 255, 0)
    blue = col(0, 0, 255)
    cyan = col(0, 255, 255)
    amber = col(255, 185, 0)
    magenta = col(255, 0, 255)

    pulse = 1.0 + 0.14 * audio

    if scene_id == "sgmk_mark":
        # Official SGMK Constructivist emblem: large square + bottom-left red square + SGMK letters + subtle gear
        s = 0.52 * (1.0 + 0.05 * math.sin(t * 2.2) + 0.1 * audio)
        bx0, by0 = -0.15, -0.25
        big_sq = [
            (bx0, by0),
            (bx0 + s * 1.55, by0),
            (bx0 + s * 1.55, by0 + s * 1.55),
            (bx0, by0 + s * 1.55),
            (bx0, by0),
        ]
        rs = s * 0.58 * (1.0 + 0.08 * math.sin(t * 4.4))
        rx1, ry1 = bx0 - 0.07, by0 - 0.07
        red_sq = [
            (rx1 - rs, ry1 - rs),
            (rx1, ry1 - rs),
            (rx1, ry1),
            (rx1 - rs, ry1),
            (rx1 - rs, ry1 - rs),
        ]
        strokes = [
            _poly_stroke(big_sq, white),
            _poly_stroke(red_sq, red),
        ]
        # Clean SGMK letters inside the big square
        cx_big = bx0 + s * 0.775
        cy_big = by0 + s * 0.775
        strokes.extend(render_text_strokes("SGMK", green, cx=cx_big, cy=cy_big, max_width=s * 1.25, max_height=s * 0.45))
        # Subtle rotating corner gear
        g_pts = _gear_pts(rx1 - rs * 0.5, by0 + s * 1.15, 0.10, 0.16, 6, t * 1.4)
        strokes.append(_poly_stroke(g_pts, amber))
        return strokes

    if scene_id == "xmas_tree":
        # Green CRT oscilloscope tree from the 2026 flyer + twinkling star & ornaments
        sway = 0.04 * math.sin(t * 2.0)
        tree_outline = [
            (0.0 + sway, 0.78),
            (0.24 + sway * 0.7, 0.34),
            (0.11 + sway * 0.6, 0.34),
            (0.42 + sway * 0.4, -0.08),
            (0.20 + sway * 0.3, -0.08),
            (0.62, -0.56),
            (0.14, -0.56),
            (0.14, -0.78),
            (-0.14, -0.78),
            (-0.14, -0.56),
            (-0.62, -0.56),
            (-0.20 + sway * 0.3, -0.08),
            (-0.42 + sway * 0.4, -0.08),
            (-0.11 + sway * 0.6, 0.34),
            (-0.24 + sway * 0.7, 0.34),
            (0.0 + sway, 0.78),
        ]
        strokes = [_poly_stroke(tree_outline, green)]

        # Rotating 5-point topper star
        star_r_out = 0.14 * pulse
        star_r_in = 0.06 * pulse
        star_pts = []
        for i in range(11):
            ang = math.pi / 2.0 + t * 1.5 + i * (math.pi / 5.0)
            rad = star_r_out if i % 2 == 0 else star_r_in
            star_pts.append((sway + rad * math.cos(ang), 0.86 + rad * math.sin(ang)))
        strokes.append(_poly_stroke(star_pts, amber if int(t * 4) % 2 == 0 else white))

        # Twinkling ornaments
        ornaments = [
            (-0.14, 0.16, red),
            (0.16, 0.04, cyan),
            (-0.28, -0.34, amber),
            (0.04, -0.26, magenta),
            (0.32, -0.40, red),
        ]
        for idx, (ox, oy, ocol) in enumerate(ornaments):
            if math.sin(t * 5.0 + idx * 1.3) > -0.35:
                rad = 0.055 * (1.0 + 0.2 * audio)
                strokes.append(circle_stroke(ox + sway * 0.3, oy, rad, ocol[0], ocol[1], ocol[2], segments=10))
        return strokes

    if scene_id == "mecha_bot":
        # Scrap-metal robot from the SGMK X-mas Umtrunk 2026 flyer: box head, antlers, blinking LED eyes, sawtooth mouth!
        bob = 0.04 * math.sin(t * 2.5)
        head = [
            (-0.52, -0.45 + bob),
            (0.52, -0.45 + bob),
            (0.52, 0.38 + bob),
            (-0.52, 0.38 + bob),
            (-0.52, -0.45 + bob),
        ]
        strokes = [_poly_stroke(head, white)]

        # Reindeer antlers (amber/red)
        left_antler = [(-0.28, 0.38 + bob), (-0.42, 0.72 + bob), (-0.64, 0.82 + bob)]
        left_twig = [(-0.36, 0.58 + bob), (-0.22, 0.78 + bob)]
        right_antler = [(0.28, 0.38 + bob), (0.42, 0.72 + bob), (0.64, 0.82 + bob)]
        right_twig = [(0.36, 0.58 + bob), (0.22, 0.78 + bob)]
        strokes.extend([
            _poly_stroke(left_antler, amber),
            _poly_stroke(left_twig, amber),
            _poly_stroke(right_antler, amber),
            _poly_stroke(right_twig, amber),
        ])

        # Blinking LED matrix eyes (red/magenta)
        blink = 0.04 if (t % 3.4) > 3.22 else 0.14 * (1.0 + 0.15 * audio)
        eye_col = red if int(t * 2) % 2 == 0 else magenta
        for ex in (-0.24, 0.24):
            eye = [
                (ex - 0.14, 0.10 + bob - blink),
                (ex + 0.14, 0.10 + bob - blink),
                (ex + 0.14, 0.10 + bob + blink),
                (ex - 0.14, 0.10 + bob + blink),
                (ex - 0.14, 0.10 + bob - blink),
            ]
            strokes.append(_poly_stroke(eye, eye_col))

        # Sawtooth oscilloscope mouth (green, animates with t + audio!)
        mouth_amp = 0.08 + 0.09 * abs(math.sin(t * 5.0)) + 0.12 * audio
        mouth_pts = []
        teeth = 8
        for i in range(teeth + 1):
            mx = -0.34 + (0.68 * i / teeth)
            my = -0.22 + bob + (mouth_amp if i % 2 == 0 else -mouth_amp)
            mouth_pts.append((mx, my))
        strokes.append(_poly_stroke(mouth_pts, green))
        return strokes

    if scene_id == "snowflake":
        # 6-fold spinning crystal snowflake in calibrated white & cyan
        ang_base = t * 0.55
        sc = 0.78 * (0.92 + 0.08 * math.sin(t * 1.8) + 0.14 * audio)
        strokes: List[Stroke] = []
        for arm in range(6):
            a = ang_base + arm * (math.pi / 3.0)
            c, s = math.cos(a), math.sin(a)
            # Main spoke
            strokes.append(line_stroke(0.0, 0.0, sc * c, sc * s, white[0], white[1], white[2]))
            # Two chevron branches per arm
            for frac, blen in ((0.48, 0.22), (0.76, 0.16)):
                bx, by = sc * frac * c, sc * frac * s
                for side in (-1.0, 1.0):
                    ba = a + side * 0.95
                    ex = bx + sc * blen * math.cos(ba)
                    ey = by + sc * blen * math.sin(ba)
                    strokes.append(line_stroke(bx, by, ex, ey, cyan[0], cyan[1], cyan[2]))
        return strokes

    if scene_id == "gears":
        # Two interlocking mechatronic cogwheels + inner hub
        g1 = _gear_pts(-0.34, -0.05, 0.34, 0.46, 8, t * 0.9)
        g2 = _gear_pts(0.42, 0.18, 0.24, 0.35, 6, -t * (0.9 * 8.0 / 6.0) + 0.32)
        strokes = [
            _poly_stroke(g1, amber),
            circle_stroke(-0.34, -0.05, 0.14 * pulse, red[0], red[1], red[2], segments=16),
            _poly_stroke(g2, cyan),
            circle_stroke(0.42, 0.18, 0.10 * pulse, white[0], white[1], white[2], segments=14),
        ]
        return strokes

    if scene_id == "lissajous":
        # Evolving XY oscilloscope knot (modular synth vibes!)
        fx = 3.0
        fy = 2.0 + (1.0 if int(t / 8.0) % 2 == 1 else 0.0)
        if fy == fx:
            fy = 4.0
        phase = t * 1.15
        amp = 0.78 * (0.9 + 0.12 * audio)
        segs = 110
        pts: Stroke = []
        # Smooth RGB rainbow cycle along the curve
        hue = (t * 0.18) % 1.0
        for i in range(segs + 1):
            u = (2.0 * math.pi * i) / segs
            x = amp * math.sin(fx * u + phase)
            y = amp * math.sin(fy * u + 0.5 * math.sin(t * 0.7))
            h = (hue + i / float(segs)) % 1.0
            r_raw = max(0.0, min(1.0, abs(h * 6.0 - 3.0) - 1.0)) * 255.0
            g_raw = max(0.0, min(1.0, 2.0 - abs(h * 6.0 - 2.0))) * 255.0
            b_raw = max(0.0, min(1.0, 2.0 - abs(h * 6.0 - 4.0))) * 255.0
            cr, cg, cb = col(r_raw, g_raw, b_raw)
            pts.append((x, y, cr, cg, cb))
        return [pts]

    if scene_id == "tunnel":
        # Spinning nested polygons zooming outward — classic club/rave atmospheric beam effect
        strokes = []
        palette = [green, cyan, magenta, amber, white]
        sides = 5 + (int(t / 6.0) % 3)  # cycles pentagon -> hexagon -> heptagon
        for ring in range(3):
            z = ((t * 0.75 + ring / 3.0) % 1.0)
            rad = 0.14 + z * 0.76 * (1.0 + 0.12 * audio)
            rot = t * (0.8 if ring % 2 == 0 else -0.6) + ring * 0.5
            c = palette[(ring + int(t * 0.5)) % len(palette)]
            poly = [(rad * math.cos(rot + 2.0 * math.pi * k / sides),
                     rad * math.sin(rot + 2.0 * math.pi * k / sides)) for k in range(sides + 1)]
            strokes.append(_poly_stroke(poly, c))
        return strokes

    if scene_id == "pony":
        # Kawaii Pastel Rainbow Galloping Pony (sakura pink, pearl white, cotton-candy lavender & baby cyan!)
        p = t * 5.2
        bob = 0.065 * math.sin(p) + 0.04 * audio
        pitch = 0.075 * math.cos(p)

        # Dreamy kawaii pastel palette stops (interpolated smoothly)
        KAWAII_PALETTE = [
            (255, 165, 220),  # sakura pink
            (255, 235, 248),  # pearl rosy-white
            (255, 115, 195),  # cotton-candy hot pastel pink
            (215, 165, 255),  # dreamy lavender
            (175, 240, 255),  # baby sky cyan
            (255, 245, 252),  # sparkle white
            (255, 190, 215),  # peach-blossom pink
            (240, 145, 235),  # pastel lilac-magenta
        ]

        def kawaii_at(x: float, y: float, shift: float = 0.0) -> Tuple[int, int, int]:
            pos = ((t * 0.55 - x * 0.65 + y * 0.18 + shift) % 1.0) * len(KAWAII_PALETTE)
            i0 = int(pos) % len(KAWAII_PALETTE)
            i1 = (i0 + 1) % len(KAWAII_PALETTE)
            f = pos - int(pos)
            c0, c1 = KAWAII_PALETTE[i0], KAWAII_PALETTE[i1]
            r_raw = c0[0] + (c1[0] - c0[0]) * f
            g_raw = c0[1] + (c1[1] - c0[1]) * f
            b_raw = c0[2] + (c1[2] - c0[2]) * f
            return col(r_raw, g_raw, b_raw)

        def xform(x: float, y: float) -> Tuple[float, float]:
            rx, ry = _rot(x, y, pitch)
            return rx, ry + bob

        def rb_stroke(pts: Sequence[Tuple[float, float]], shift: float = 0.0) -> Stroke:
            out: Stroke = []
            for px, py in pts:
                tx, ty = xform(px, py)
                cr, cg, cb = kawaii_at(tx, ty, shift)
                out.append((tx, ty, cr, cg, cb))
            return out

        # Main equine silhouette: chest -> neck -> muzzle -> forehead -> ear -> back -> rump -> belly -> chest
        head_nod = 0.03 * math.sin(p - 0.5)
        body = [
            (0.28, 0.02),
            (0.38, 0.24),
            (0.50, 0.34 + head_nod),
            (0.73, 0.24 + head_nod),
            (0.77, 0.32 + head_nod),
            (0.60, 0.48 + head_nod),
            (0.53, 0.53 + head_nod),
            (0.49, 0.67 + head_nod),
            (0.44, 0.52 + head_nod),
            (0.32, 0.39),
            (0.22, 0.25),
            (0.02, 0.20),
            (-0.22, 0.23),
            (-0.38, 0.20),
            (-0.46, 0.07),
            (-0.41, -0.06),
            (-0.22, -0.09),
            (0.14, -0.07),
            (0.28, 0.02),
        ]
        strokes: List[Stroke] = [rb_stroke(body)]

        # Articulated 4-beat galloping legs (front + hind)
        for idx, ph_off in enumerate((0.0, 0.75)):
            ph = p + ph_off
            sh_x, sh_y = (0.24 - idx * 0.04, -0.02)
            ang1 = -math.pi / 2.0 + 0.12 + 0.68 * math.sin(ph)
            kn_x = sh_x + 0.25 * math.cos(ang1)
            kn_y = sh_y + 0.25 * math.sin(ang1)
            bend = -0.15 - 0.78 * max(0.0, math.sin(ph + 0.55))
            ang2 = ang1 + bend
            hf_x = kn_x + 0.26 * math.cos(ang2)
            hf_y = kn_y + 0.26 * math.sin(ang2)
            strokes.append(rb_stroke([(sh_x, sh_y), (kn_x, kn_y), (hf_x, hf_y)], shift=0.10 * idx))

        for idx, ph_off in enumerate((math.pi, math.pi + 0.72)):
            ph = p + ph_off
            hp_x, hp_y = (-0.36 + idx * 0.04, 0.02)
            ang1 = -math.pi / 2.0 - 0.30 + 0.58 * math.sin(ph)
            hk_x = hp_x + 0.27 * math.cos(ang1)
            hk_y = hp_y + 0.27 * math.sin(ang1)
            bend = 0.18 + 0.52 * max(0.0, math.sin(ph + 0.4))
            ang2 = ang1 + bend
            hf_x = hk_x + 0.28 * math.cos(ang2)
            hf_y = hk_y + 0.28 * math.sin(ang2)
            strokes.append(rb_stroke([(hp_x, hp_y), (hk_x, hk_y), (hf_x, hf_y)], shift=0.22 + 0.10 * idx))

        # Flowing wavy cotton-candy mane crest (extra pink/white shimmer)
        mane = []
        for k in range(8):
            u = k / 7.0
            mx = 0.44 - u * 0.26 - 0.07 * math.sin(u * math.pi)
            my = 0.53 - u * 0.25 + 0.05 * math.sin(p * 1.5 - u * 5.0)
            mane.append((mx, my))
        strokes.append(rb_stroke(mane, shift=0.05))

        # Streaming pastel tail (2 lively sakura-pink & pearl-white ribbons)
        for strand, y_off in ((0, 0.0), (1, -0.08)):
            tail = []
            for k in range(8):
                u = k / 7.0
                tx = -0.45 - u * 0.40
                ty = (0.14 + y_off * u) + 0.09 * math.sin(p * 1.3 - u * 3.8 + strand * 0.9) - 0.14 * (u * u)
                tail.append((tx, ty))
            strokes.append(rb_stroke(tail, shift=0.15 + strand * 0.30))

        # 2 tiny twinkling kawaii sparkle stars trailing behind the pony!
        for sp_idx in range(2):
            phase_sp = (t * 1.2 + sp_idx * 0.5) % 1.0
            sx = -0.58 - phase_sp * 0.34
            sy = 0.32 - sp_idx * 0.48 + 0.08 * math.sin(t * 4.0 + sp_idx * 2.1)
            sr = 0.055 * math.sin(phase_sp * math.pi)
            if sr > 0.015:
                scol = col(255, 235, 250) if sp_idx == 0 else col(255, 150, 215)
                strokes.append(line_stroke(sx - sr, sy, sx + sr, sy, scol[0], scol[1], scol[2]))
                strokes.append(line_stroke(sx, sy - sr, sx, sy + sr, scol[0], scol[1], scol[2]))

        return strokes

    if scene_id == "hearts":
        # Swarm of 6 pulsing kawaii hearts flying & bobbing across the scan field!
        def heart_pts(cx: float, cy: float, size: float, tilt: float, segs: int = 20) -> List[Tuple[float, float]]:
            pts: List[Tuple[float, float]] = []
            for i in range(segs + 1):
                u = (2.0 * math.pi * i) / segs
                # Classic smooth heart parametric equation (normalized ~[-1..1])
                hx = (16.0 * (math.sin(u) ** 3)) / 17.0
                hy = (13.0 * math.cos(u) - 5.0 * math.cos(2.0 * u) - 2.0 * math.cos(3.0 * u) - math.cos(4.0 * u)) / 17.0
                rx, ry = _rot(hx * size, hy * size, tilt)
                pts.append((cx + rx, cy + ry))
            return pts

        heart_colors = [
            col(255, 45, 110),   # bright candy red-pink
            col(255, 145, 215),  # sakura pastel pink
            col(255, 225, 245),  # pearl rosy-white
            col(255, 70, 185),   # hot kawaii magenta
            col(255, 110, 140),  # warm coral-rose
            col(225, 155, 255),  # dreamy pastel lavender
        ]

        # 6 flying hearts with distinct speeds, drift paths, phases & sizes
        specs = [
            # (x_base, x_amp, x_freq, y_speed, y_phase, base_size, tilt_amp)
            (-0.55, 0.22, 0.9, 0.36, 0.00, 0.22, 0.35),
            (0.00,  0.26, 0.7, 0.28, 0.20, 0.30, 0.22),
            (0.54,  0.20, 1.1, 0.42, 0.42, 0.19, 0.40),
            (-0.28, 0.30, 0.8, 0.48, 0.65, 0.17, 0.45),
            (0.32,  0.28, 1.0, 0.33, 0.82, 0.24, 0.30),
            (-0.62, 0.18, 1.3, 0.52, 0.55, 0.15, 0.50),
        ]

        strokes: List[Stroke] = []
        for idx, (xb, xa, xf, ys, yp, sz, ta) in enumerate(specs):
            # Seamless vertical upward wrap from -1.05 -> +1.05
            prog = (t * ys + yp) % 1.0
            cy = -0.92 + prog * 1.84
            cx = xb + xa * math.sin(t * xf + idx * 1.7)
            # Soft pop-in/pop-out near top & bottom edges + lively heartbeat pulse
            edge_fade = min(1.0, prog * 5.0, (1.0 - prog) * 5.0)
            beat = 1.0 + 0.14 * max(0.0, math.sin(t * 4.5 + idx * 1.1)) + 0.22 * audio
            cur_sz = sz * edge_fade * beat
            if cur_sz < 0.03:
                continue
            tilt = ta * math.sin(t * 1.6 + idx * 2.1)
            c = heart_colors[(idx + int(t * 0.35)) % len(heart_colors)]
            pts = heart_pts(cx, cy, cur_sz, tilt, segs=18)
            # Clip cleanly to safe scan bounds
            pts = [(max(-0.92, min(0.92, x)), max(-0.92, min(0.92, y))) for x, y in pts]
            strokes.append(_poly_stroke(pts, c))
        return strokes

    if scene_id == "unicorns":
        # Two kawaii unicorns galloping across a glowing rainbow arch!
        def arc_y(x: float) -> float:
            return -0.58 + 0.44 * (1.0 - (x / 0.90) ** 2)

        def arc_slope(x: float) -> float:
            # Derivative dy/dx of arc_y(x)
            dydx = -0.88 * x / (0.90 * 0.90)
            return math.atan(dydx)

        strokes: List[Stroke] = []

        # 3-band glowing pastel rainbow arch across the bottom/center
        bands = [
            (0.08,  col(255, 115, 200)),  # sakura pink-red
            (0.00,  col(255, 225, 130)),  # pastel gold-peach
            (-0.08, col(145, 235, 255)),  # baby sky cyan
        ]
        segs = 16
        for y_off, bcol in bands:
            pts = []
            for i in range(segs + 1):
                x = -0.84 + (1.68 * i / segs)
                y = arc_y(x) + y_off + 0.015 * math.sin(t * 2.5 + x * 4.0)
                pts.append((x, y))
            strokes.append(_poly_stroke(pts, bcol))

        def draw_unicorn(cx: float, cy: float, sc: float, slope: float, phase: float, body_col, horn_col, tail_col):
            bob = 0.03 * math.sin(phase) + 0.025 * audio
            pitch = slope + 0.07 * math.cos(phase)

            def xf(px: float, py: float) -> Tuple[float, float]:
                rx, ry = _rot(px * sc, py * sc, pitch)
                return max(-0.94, min(0.94, cx + rx)), max(-0.94, min(0.94, cy + ry + bob))

            # Clean equine silhouette (compact vertices for high FPS)
            nod = 0.03 * math.sin(phase - 0.4)
            body = [
                (0.28, 0.04),
                (0.38, 0.26),
                (0.50, 0.36 + nod),
                (0.72, 0.28 + nod),
                (0.76, 0.36 + nod),
                (0.58, 0.50 + nod),
                (0.50, 0.68 + nod),
                (0.44, 0.52 + nod),
                (0.22, 0.26),
                (-0.26, 0.24),
                (-0.44, 0.08),
                (-0.36, -0.08),
                (0.16, -0.06),
                (0.28, 0.04),
            ]
            strokes.append(_poly_stroke([xf(x, y) for x, y in body], body_col))

            # Proud glowing unicorn horn sticking out from forehead!
            horn = [(0.59, 0.49 + nod), (0.86, 0.72 + nod)]
            strokes.append(_poly_stroke([xf(x, y) for x, y in horn], horn_col))

            # 2 front galloping legs (lead + trail)
            for idx, ph_off in enumerate((0.0, 0.85)):
                ph = phase + ph_off
                sx, sy = 0.22 - idx * 0.05, -0.02
                a1 = -math.pi / 2.0 + 0.15 + 0.65 * math.sin(ph)
                kx, ky = sx + 0.25 * math.cos(a1), sy + 0.25 * math.sin(a1)
                a2 = a1 - 0.15 - 0.72 * max(0.0, math.sin(ph + 0.5))
                hx, hy = kx + 0.25 * math.cos(a2), ky + 0.25 * math.sin(a2)
                strokes.append(_poly_stroke([xf(sx, sy), xf(kx, ky), xf(hx, hy)], body_col))

            # 2 hind galloping legs
            for idx, ph_off in enumerate((math.pi, math.pi + 0.85)):
                ph = phase + ph_off
                sx, sy = -0.34 + idx * 0.05, 0.02
                a1 = -math.pi / 2.0 - 0.28 + 0.58 * math.sin(ph)
                kx, ky = sx + 0.26 * math.cos(a1), sy + 0.26 * math.sin(a1)
                a2 = a1 + 0.18 + 0.50 * max(0.0, math.sin(ph + 0.4))
                hx, hy = kx + 0.26 * math.cos(a2), ky + 0.26 * math.sin(a2)
                strokes.append(_poly_stroke([xf(sx, sy), xf(kx, ky), xf(hx, hy)], body_col))

            # Flowing wavy kawaii tail
            tail = []
            for k in range(6):
                u = k / 5.0
                tx = -0.44 - u * 0.36
                ty = 0.14 + 0.09 * math.sin(phase * 1.3 - u * 3.8) - 0.12 * u * u
                tail.append(xf(tx, ty))
            strokes.append(_poly_stroke(tail, tail_col))

        # Two unicorns chasing each other smoothly over the rainbow arch!
        unicorn_specs = [
            (0.00, 0.48, col(255, 240, 252), col(255, 220, 90),  col(255, 120, 215)),  # pearl-white, gold horn, sakura tail
            (0.50, 0.38, col(255, 175, 235), col(165, 245, 255), col(220, 160, 255)),  # pastel pink, cyan horn, lavender tail
        ]
        for u_off, base_sc, bcol, hcol, tcol in unicorn_specs:
            prog = (t * 0.22 + u_off) % 1.0
            fade = min(1.0, prog * 7.0, (1.0 - prog) * 7.0)
            if fade < 0.15:
                continue
            ux = -0.78 + prog * 1.56
            uy = arc_y(ux) + 0.26 + 0.12 * base_sc
            sl = arc_slope(ux) * 0.72
            draw_unicorn(ux, uy, base_sc * fade, sl, t * 5.6 + u_off * 6.0, bcol, hcol, tcol)

        return strokes

    if scene_id == "underworld":
        # 3 animated episodes of Christmas Underworld folklore (cycles every ~7s):
        # Ep 0: Krampus (horned Alpine Christmas demon wearing a crooked Santa hat)
        # Ep 1: Höllenfeuer-Baum (Flaming Underworld X-Mas Tree + Pentagram Star)
        # Ep 2: Rauhnächte Portal (Spinning Perchten ritual sigil + drifting underworld spirits)
        blood = col(255, 15, 25)
        lava = col(255, 115, 0)
        sulfur = col(255, 210, 40)
        violet = col(185, 35, 255)
        bone = col(235, 235, 245)
        toxic = col(60, 255, 80)

        ep = int(t / 7.0) % 3
        et = t % 7.0
        strokes: List[Stroke] = []

        if ep == 0:
            # --- EPISODE 1: KRAMPUS WITH CROOKED SANTA HAT ---
            bob = 0.035 * math.sin(t * 3.0) + 0.04 * audio
            # Angular demonic Krampus face contour
            face = [
                (-0.36, 0.24 + bob),
                (-0.42, -0.04 + bob),
                (-0.28, -0.34 + bob),
                (0.00, -0.50 + bob),
                (0.28, -0.34 + bob),
                (0.42, -0.04 + bob),
                (0.36, 0.24 + bob),
                (0.18, 0.34 + bob),
                (-0.18, 0.34 + bob),
                (-0.36, 0.24 + bob),
            ]
            strokes.append(_poly_stroke(face, blood))

            # Sweeping twisted Alpine Krampus horns (left & right)
            h_sway = 0.03 * math.sin(t * 4.0)
            l_horn = [
                (-0.26, 0.30 + bob),
                (-0.48, 0.48 + bob),
                (-0.68, 0.42 + bob + h_sway),
                (-0.78, 0.66 + bob + h_sway),
                (-0.64, 0.80 + bob + h_sway),
            ]
            r_horn = [
                (0.26, 0.30 + bob),
                (0.48, 0.48 + bob),
                (0.68, 0.42 + bob - h_sway),
                (0.78, 0.66 + bob - h_sway),
                (0.64, 0.80 + bob - h_sway),
            ]
            strokes.append(_poly_stroke(l_horn, lava))
            strokes.append(_poly_stroke(r_horn, lava))

            # Crooked Santa hat perched between the horns (white brim + red cone + dangling pom-pom)
            hat_brim = [(-0.26, 0.34 + bob), (0.26, 0.34 + bob)]
            hat_cone = [(-0.22, 0.36 + bob), (0.04, 0.76 + bob), (0.28, 0.60 + bob), (0.22, 0.36 + bob)]
            strokes.append(_poly_stroke(hat_brim, bone))
            strokes.append(_poly_stroke(hat_cone, blood))
            strokes.append(circle_stroke(0.32, 0.56 + bob + 0.03 * math.sin(t * 5.0), 0.06, bone[0], bone[1], bone[2], segments=8))

            # Glowing fierce diagonal eyes (sulfur/lava)
            eye_c = sulfur if int(t * 6) % 2 == 0 else lava
            strokes.append(_poly_stroke([(-0.28, 0.14 + bob), (-0.08, 0.04 + bob), (-0.22, 0.00 + bob), (-0.28, 0.14 + bob)], eye_c))
            strokes.append(_poly_stroke([(0.28, 0.14 + bob), (0.08, 0.04 + bob), (0.22, 0.00 + bob), (0.28, 0.14 + bob)], eye_c))

            # Jagged fanged grin + long flicking forked Krampus tongue!
            grin = [
                (-0.26, -0.18 + bob), (-0.16, -0.26 + bob), (-0.08, -0.18 + bob),
                (0.00, -0.27 + bob), (0.08, -0.18 + bob), (0.16, -0.26 + bob), (0.26, -0.18 + bob),
            ]
            strokes.append(_poly_stroke(grin, bone))
            flick = 0.10 * math.sin(t * 9.0)
            tongue = [
                (0.00, -0.26 + bob),
                (flick * 0.6, -0.52 + bob),
                (flick, -0.70 + bob),
                (flick - 0.08, -0.82 + bob),
            ]
            tongue_tip = [(flick, -0.70 + bob), (flick + 0.08, -0.82 + bob)]
            strokes.append(_poly_stroke(tongue, col(255, 30, 140)))
            strokes.append(_poly_stroke(tongue_tip, col(255, 30, 140)))
            return strokes

        if ep == 1:
            # --- EPISODE 2: HÖLLENFEUER-TANNENBAUM + PENTAGRAM STAR ---
            # Dark crimson & violet spiky underworld tree
            sway = 0.035 * math.sin(t * 3.5)
            tree = [
                (0.0 + sway, 0.64),
                (0.24 + sway * 0.6, 0.24),
                (0.11 + sway * 0.5, 0.26),
                (0.44 + sway * 0.3, -0.14),
                (0.22 + sway * 0.2, -0.12),
                (0.64, -0.52),
                (-0.64, -0.52),
                (-0.22 + sway * 0.2, -0.12),
                (-0.44 + sway * 0.3, -0.14),
                (-0.11 + sway * 0.5, 0.26),
                (-0.24 + sway * 0.6, 0.24),
                (0.0 + sway, 0.64),
            ]
            strokes.append(_poly_stroke(tree, blood))

            # Spinning inverted underworld pentagram star on top
            p_rad = 0.19 * (1.0 + 0.15 * audio)
            p_rot = -math.pi / 2.0 + 0.25 * math.sin(t * 2.2)
            # 5-point continuous star order: 0 -> 2 -> 4 -> 1 -> 3 -> 0
            order = [0, 2, 4, 1, 3, 0]
            p_pts = [
                (sway + p_rad * math.cos(p_rot + 2.0 * math.pi * k / 5.0),
                 0.74 + p_rad * math.sin(p_rot + 2.0 * math.pi * k / 5.0))
                for k in order
            ]
            strokes.append(_poly_stroke(p_pts, sulfur if int(t * 5) % 2 == 0 else lava))

            # Animated roaring hellfire flames along the base (2 layered wave ribbons)
            for layer, (y0, amp, fcol) in enumerate(((-0.82, 0.26, lava), (-0.86, 0.17, sulfur))):
                flame = []
                peaks = 10
                for i in range(peaks + 1):
                    fx = -0.82 + (1.64 * i / peaks)
                    if i % 2 == 1:
                        fy = y0 + amp * (0.65 + 0.45 * math.sin(t * 8.5 + i * 1.9 + layer)) + 0.12 * audio
                    else:
                        fy = y0 + 0.04 * math.sin(t * 6.0 + i)
                    flame.append((fx, fy))
                strokes.append(_poly_stroke(flame, fcol))

            # 3 glowing ghostly ember sparks rising from the flames
            for k in range(3):
                prog = (t * 0.55 + k * 0.33) % 1.0
                ex = -0.52 + k * 0.52 + 0.12 * math.sin(t * 4.0 + k * 2.3)
                ey = -0.60 + prog * 1.35
                strokes.append(line_stroke(ex, ey - 0.04, ex, ey + 0.04, violet[0], violet[1], violet[2]))
            return strokes

        # --- EPISODE 3: RAUHNÄCHTE / PERCHTEN PORTAL & GEISTER ---
        # Counter-rotating eerie runic triangles (Hexagram portal) + pulsing vortex
        rad1 = 0.72 * (0.92 + 0.08 * math.sin(t * 2.5) + 0.12 * audio)
        rot1 = t * 0.65
        tri1 = [(rad1 * math.cos(rot1 + 2.0 * math.pi * k / 3.0),
                 rad1 * math.sin(rot1 + 2.0 * math.pi * k / 3.0)) for k in range(4)]
        tri2 = [(rad1 * math.cos(-rot1 + math.pi + 2.0 * math.pi * k / 3.0),
                 rad1 * math.sin(-rot1 + math.pi + 2.0 * math.pi * k / 3.0)) for k in range(4)]
        strokes.append(_poly_stroke(tri1, violet))
        strokes.append(_poly_stroke(tri2, blood))

        # Floating ghostly Rauhnächte skull/spirit in the center of the portal
        gbob = 0.07 * math.sin(t * 3.4)
        ghost = [
            (-0.24, -0.22 + gbob),
            (-0.24, 0.12 + gbob),
            (-0.14, 0.28 + gbob),
            (0.14, 0.28 + gbob),
            (0.24, 0.12 + gbob),
            (0.24, -0.22 + gbob),
            (0.12, -0.14 + gbob),
            (0.00, -0.24 + gbob),
            (-0.12, -0.14 + gbob),
            (-0.24, -0.22 + gbob),
        ]
        strokes.append(_poly_stroke(ghost, bone))
        # Hollow glowing ghost eyes & wailing mouth
        strokes.append(circle_stroke(-0.09, 0.10 + gbob, 0.045, toxic[0], toxic[1], toxic[2], segments=8))
        strokes.append(circle_stroke(0.09, 0.10 + gbob, 0.045, toxic[0], toxic[1], toxic[2], segments=8))
        mouth_r = 0.05 + 0.03 * abs(math.sin(t * 5.0)) + 0.05 * audio
        strokes.append(circle_stroke(0.0, -0.04 + gbob, mouth_r, blood[0], blood[1], blood[2], segments=8))

        # Orbiting spectral ember wisps
        for w in range(2):
            wa = -t * 1.8 + w * math.pi
            wx, wy = 0.56 * math.cos(wa), 0.56 * math.sin(wa)
            strokes.append(circle_stroke(wx, wy, 0.06, toxic[0], toxic[1], toxic[2], segments=8))
        return strokes

    if scene_id == "rudolph":
        # Triple hurdle jump by Rudolph the Red-Nosed Reindeer!
        ground_y = -0.68
        snow_col = col(185, 240, 255)
        deer_col = col(255, 195, 110)   # warm reindeer golden-tan
        antler_col = col(245, 240, 230) # crisp ivory antlers
        nose_col = col(255, 10, 15)     # bright Rudolph glowing red nose!
        hurdle_red = col(255, 35, 55)
        hurdle_grn = col(40, 255, 90)
        hurdle_wht = col(240, 245, 255)

        strokes: List[Stroke] = []

        # Snowy ground track
        strokes.append(line_stroke(-0.88, ground_y, 0.88, ground_y, snow_col[0], snow_col[1], snow_col[2]))

        # 3 escalating Christmas obstacles (Gift box, Candy hurdle, Big Pine-gate hurdle)
        # Obstacle 1 (left, x=-0.50): Festive gift box
        o1x, o1w, o1h = -0.50, 0.11, 0.24
        strokes.append(_poly_stroke([
            (o1x - o1w, ground_y), (o1x - o1w, ground_y + o1h),
            (o1x + o1w, ground_y + o1h), (o1x + o1w, ground_y),
        ], hurdle_grn))
        strokes.append(_poly_stroke([
            (o1x - 0.05, ground_y + o1h + 0.05), (o1x, ground_y + o1h), (o1x + 0.05, ground_y + o1h + 0.05),
        ], hurdle_red))

        # Obstacle 2 (center, x=0.00): Taller striped hurdle gate
        o2x, o2w, o2h = 0.00, 0.09, 0.33
        strokes.append(_poly_stroke([
            (o2x - o2w, ground_y), (o2x - o2w, ground_y + o2h),
            (o2x + o2w, ground_y + o2h), (o2x + o2w, ground_y),
        ], hurdle_wht))
        strokes.append(line_stroke(o2x - o2w, ground_y + o2h * 0.62, o2x + o2w, ground_y + o2h * 0.62, hurdle_red[0], hurdle_red[1], hurdle_red[2]))

        # Obstacle 3 (right, x=+0.50): Tallest finale Christmas tree hurdle
        o3x, o3w, o3h = 0.50, 0.14, 0.42
        strokes.append(_poly_stroke([
            (o3x - o3w, ground_y), (o3x, ground_y + o3h), (o3x + o3w, ground_y),
        ], hurdle_grn))

        # Rudolph's triple parabolic jump trajectory across 3 hops (each jump slightly higher!)
        cycle = (t * 0.34) % 1.0  # full 3-jump run takes ~2.9s
        rx = -0.86 + cycle * 1.72
        hop_idx = min(2, int(cycle * 3.0))
        local_u = (cycle * 3.0) - hop_idx  # 0..1 within current hop

        # Parabolic arc: 4 * u * (1 - u) peaks at 1.0 when u = 0.5
        hop_heights = (0.52, 0.64, 0.78)
        arc = 4.0 * local_u * (1.0 - local_u)
        ry = ground_y + 0.25 + hop_heights[hop_idx] * arc + 0.06 * audio

        # Takeoff pitches nose UP, apex levels out, landing pitches nose DOWN!
        pitch = 0.52 * (1.0 - 2.0 * local_u)

        sc = 0.36
        def xf(px: float, py: float) -> Tuple[float, float]:
            tx, ty = _rot(px * sc, py * sc, pitch)
            return max(-0.94, min(0.94, rx + tx)), max(-0.94, min(0.94, ry + ty))

        # Reindeer body + proud neck + snout
        body = [
            (0.28, 0.04), (0.38, 0.26), (0.50, 0.36),
            (0.75, 0.30), (0.76, 0.38), (0.56, 0.49),
            (0.42, 0.48), (0.24, 0.24), (-0.28, 0.22),
            (-0.44, 0.08), (-0.36, -0.08), (0.16, -0.06), (0.28, 0.04),
        ]
        strokes.append(_poly_stroke([xf(x, y) for x, y in body], deer_col))

        # Branching reindeer antlers
        ant1 = [(0.48, 0.49), (0.36, 0.76), (0.22, 0.86)]
        ant2 = [(0.42, 0.64), (0.54, 0.80)]
        strokes.append(_poly_stroke([xf(x, y) for x, y in ant1], antler_col))
        strokes.append(_poly_stroke([xf(x, y) for x, y in ant2], antler_col))

        # GLOWING RED NOSE (pulses brightest at the apex of each hurdle jump!)
        nx, ny = xf(0.79, 0.35)
        nose_r = 0.032 + 0.022 * arc + 0.015 * abs(math.sin(t * 14.0))
        strokes.append(circle_stroke(nx, ny, nose_r, nose_col[0], nose_col[1], nose_col[2], segments=8))

        # Jumping legs: tuck cleanly over the hurdle at apex, reach forward on landing, kick back on takeoff!
        # Front legs
        f_ang = -math.pi / 2.0 + 0.95 * arc + 0.35 * (2.0 * local_u - 1.0)
        f_bend = -1.25 * arc - 0.15
        for dx in (0.0, -0.06):
            sx, sy = 0.24 + dx, -0.02
            kx, ky = sx + 0.24 * math.cos(f_ang), sy + 0.24 * math.sin(f_ang)
            hx, hy = kx + 0.24 * math.cos(f_ang + f_bend), ky + 0.24 * math.sin(f_ang + f_bend)
            strokes.append(_poly_stroke([xf(sx, sy), xf(kx, ky), xf(hx, hy)], deer_col))

        # Hind legs (kick straight back dramatically during each jump!)
        h_ang = -math.pi / 2.0 - 0.95 * arc - 0.25 * (1.0 - 2.0 * local_u)
        h_bend = 0.35 * (1.0 - arc)
        for dx in (0.0, 0.06):
            sx, sy = -0.34 + dx, 0.00
            kx, ky = sx + 0.25 * math.cos(h_ang), sy + 0.25 * math.sin(h_ang)
            hx, hy = kx + 0.25 * math.cos(h_ang + h_bend), ky + 0.25 * math.sin(h_ang + h_bend)
            strokes.append(_poly_stroke([xf(sx, sy), xf(kx, ky), xf(hx, hy)], deer_col))

        # Cute bobbing white reindeer tail
        strokes.append(_poly_stroke([xf(-0.44, 0.12), xf(-0.56, 0.20)], antler_col))
        return strokes

    if scene_id == "elephant_falls":
        # Cascading waterfall with an elephant walking to the cliff, leaping off, and making a HUGE splash!
        cliff_y = 0.22
        pool_y = -0.74
        rock_col = col(230, 165, 95)
        water_cyan = col(60, 235, 255)
        water_blue = col(70, 135, 255)
        foam_wht = col(235, 250, 255)
        ele_col = col(215, 200, 245)   # cute lavender-grey elephant
        ear_col = col(255, 165, 220)   # kawaii pink ear accent
        tusk_col = col(255, 250, 225)

        strokes: List[Stroke] = []

        # Rocky cliff on the left
        cliff = [(-0.90, cliff_y), (-0.28, cliff_y), (-0.24, 0.10), (-0.30, pool_y)]
        strokes.append(_poly_stroke(cliff, rock_col))

        # 3 animated cascading waterfall streams curving down from cliff edge to pool
        for s_idx, (x_edge, curve, wcol) in enumerate((
            (-0.26, 0.18, water_blue),
            (-0.18, 0.24, water_cyan),
            (-0.10, 0.30, foam_wht),
        )):
            pts = []
            segs = 10
            for i in range(segs + 1):
                u = i / float(segs)
                # Animated wavy shimmer as water pours down
                wx = x_edge + curve * (u ** 0.72) + 0.022 * math.sin(t * 9.0 - u * 8.0 + s_idx * 1.4)
                wy = cliff_y - u * (cliff_y - pool_y)
                pts.append((wx, wy))
            strokes.append(_poly_stroke(pts, wcol))

        # Shimmering pool surface at the bottom
        pool_pts = []
        for i in range(13):
            px = -0.32 + (1.22 * i / 12.0)
            py = pool_y + 0.025 * math.sin(t * 6.5 + i * 1.1)
            pool_pts.append((px, py))
        strokes.append(_poly_stroke(pool_pts, water_cyan))

        # Foaming waterfall mist arcs at base of falls
        mist_r = 0.09 + 0.04 * abs(math.sin(t * 7.0))
        strokes.append(_poly_stroke([
            (-0.14 - mist_r, pool_y + 0.02),
            (-0.04, pool_y + 0.10 + 0.04 * abs(math.sin(t * 8.5))),
            (0.08 + mist_r, pool_y + 0.02),
        ], foam_wht))

        # Elephant animation cycle (~3.8s loop)
        # 0.00..0.34: walk to cliff edge
        # 0.34..0.74: heroic leap & dive off waterfall!
        # 0.74..1.00: HUGE splash + snorkel trunk popping out!
        cyc = (t * 0.26) % 1.0
        splash_x = 0.50

        if cyc < 0.74:
            if cyc < 0.34:
                # Walking up the cliff ledge
                wu = cyc / 0.34
                ex = -0.82 + wu * 0.54
                stomp = abs(math.sin(wu * math.pi * 6.0))
                ey = cliff_y + 0.19 + 0.025 * stomp
                pitch = 0.06 * math.sin(wu * math.pi * 6.0)
                trunk_up = 0.15 + 0.15 * math.sin(t * 4.0)
                leg_swing = 0.32 * math.sin(wu * math.pi * 6.0)
            else:
                # Airborne leap off the waterfall!
                du = (cyc - 0.34) / 0.40  # 0..1
                ex = -0.28 + du * (splash_x + 0.28)
                # Parabolic jump: rises high then dives into pool
                ey = (cliff_y + 0.19) * (1.0 - du) + (pool_y + 0.05) * du + 0.52 * 4.0 * du * (1.0 - du) * 0.68 + 0.05 * audio
                # Takeoff nose up -> joyful mid-air flip/tilt -> splashdown nose down
                pitch = 0.55 - 1.35 * du
                trunk_up = 0.85 * math.sin(du * math.pi)
                leg_swing = 0.65 * math.sin(du * math.pi * 2.5)

            sc = 0.32
            def xf(px: float, py: float) -> Tuple[float, float]:
                tx, ty = _rot(px * sc, py * sc, pitch)
                return max(-0.94, min(0.94, ex + tx)), max(-0.94, min(0.94, ey + ty))

            # Round elephant body + big domed head + stubby legs + curling trunk
            trunk_y = 0.15 + 0.50 * trunk_up
            trunk_x = 0.76 - 0.12 * trunk_up
            ele_body = [
                (-0.46, -0.05), (-0.42, 0.24), (-0.18, 0.42), (0.14, 0.40),
                (0.36, 0.46), (0.56, 0.38), (0.64, 0.14),
                (trunk_x, trunk_y), (trunk_x + 0.07, trunk_y + 0.12),  # raised curling trunk!
            ]
            ele_belly_legs = [
                (0.56, 0.04), (0.42, -0.10),
                (0.42 + 0.20 * leg_swing, -0.44), (0.22 + 0.20 * leg_swing, -0.44), (0.22, -0.14),
                (-0.16, -0.14),
                (-0.18 - 0.20 * leg_swing, -0.44), (-0.38 - 0.20 * leg_swing, -0.44), (-0.46, -0.05),
            ]
            # Big flapping elephant ear!
            ear_flap = 0.08 * math.sin(t * 10.0)
            ele_ear = [
                (0.28, 0.34), (0.04 - ear_flap, 0.30 + ear_flap),
                (0.02 - ear_flap, 0.04), (0.26, 0.08),
            ]
            # Small ivory tusk + tiny tail
            tusk = [(0.56, 0.10), (0.76, 0.02)]
            tail = [(-0.46, 0.14), (-0.58, 0.02)]

            strokes.append(_poly_stroke([xf(x, y) for x, y in ele_body], ele_col))
            strokes.append(_poly_stroke([xf(x, y) for x, y in ele_belly_legs], ele_col))
            strokes.append(_poly_stroke([xf(x, y) for x, y in ele_ear], ear_col))
            strokes.append(_poly_stroke([xf(x, y) for x, y in tusk], tusk_col))
            strokes.append(_poly_stroke([xf(x, y) for x, y in tail], ele_col))
        else:
            # Phase 3: MASSIVE COMIC SPLASH + SNORKEL TRUNK POKING OUT!
            su = (cyc - 0.74) / 0.26  # 0..1
            burst = math.sin(su * math.pi)
            # 4 dramatic splash fountain rays exploding left & right from splash_x
            for side in (-1.0, 1.0):
                for tier, (dx, dy, scol) in enumerate((
                    (0.34, 0.56, foam_wht),
                    (0.50, 0.36, water_cyan),
                )):
                    p0 = (splash_x, pool_y + 0.02)
                    p1 = (splash_x + side * dx * 0.55 * su, pool_y + dy * burst * 1.1)
                    p2 = (splash_x + side * dx * su, pool_y + dy * 0.45 * burst)
                    strokes.append(_poly_stroke([p0, p1, p2], scol))

            # Cute elephant snorkel trunk poking up out of the pool spraying a mini fountain!
            tr_h = 0.26 * math.sin(min(1.0, su * 1.4) * math.pi * 0.5)
            strokes.append(_poly_stroke([
                (splash_x, pool_y),
                (splash_x + 0.03, pool_y + tr_h),
                (splash_x + 0.11, pool_y + tr_h + 0.05),
            ], ele_col))

        return strokes

    if scene_id == "hippo_unicorn":
        # A chubby flying hippopotamus (with flapping wings & unicorn horn!) soaring together with a flying unicorn!
        hippo_col = col(215, 155, 255)   # kawaii lavender-purple hippo
        wing_col = col(255, 165, 225)    # cotton-candy pink wings
        horn_gold = col(255, 225, 95)    # glowing golden horn
        uni_col = col(255, 240, 252)     # pearl rosy-white unicorn
        cyan_spark = col(150, 240, 255)  # baby sky-cyan horn/sparkles

        strokes: List[Stroke] = []

        # --- 1. CHUBBY FLYING HIPPO (left/center, soaring & flapping!) ---
        hx = -0.26 + 0.12 * math.sin(t * 1.1)
        hy = 0.04 + 0.22 * math.sin(t * 1.8) + 0.05 * audio
        hpitch = 0.12 * math.cos(t * 1.8)
        hsc = 0.46

        def hxf(px: float, py: float) -> Tuple[float, float]:
            tx, ty = _rot(px * hsc, py * hsc, hpitch)
            return max(-0.94, min(0.94, hx + tx)), max(-0.94, min(0.94, hy + ty))

        # Big plump hippo silhouette with iconic giant bulbous square-round hippo snout!
        hippo_body = [
            (-0.56, 0.04), (-0.52, 0.26), (-0.28, 0.38), (0.14, 0.36),
            (0.32, 0.42), (0.44, 0.36),  # round forehead
            (0.56, 0.24), (0.78, 0.22), (0.86, 0.08), (0.84, -0.10), (0.70, -0.18), (0.48, -0.16),  # giant hippo snout!
            (0.36, -0.24), (-0.42, -0.24), (-0.56, -0.10), (-0.56, 0.04),
        ]
        strokes.append(_poly_stroke([hxf(x, y) for x, y in hippo_body], hippo_col))

        # Cute tiny hippo ear + happy nostril & eye
        strokes.append(_poly_stroke([hxf(0.30, 0.40), hxf(0.28, 0.52), hxf(0.38, 0.42)], hippo_col))
        strokes.append(_poly_stroke([hxf(0.72, 0.12), hxf(0.76, 0.12)], wing_col))
        strokes.append(_poly_stroke([hxf(0.46, 0.24), hxf(0.50, 0.24)], cyan_spark))

        # Glowing golden unicorn horn right on the hippo's forehead!
        strokes.append(_poly_stroke([hxf(0.42, 0.37), hxf(0.68, 0.68)], horn_gold))

        # Stubby dangling hippo legs paddling happily in mid-air
        kick = 0.09 * math.sin(t * 7.0)
        for lx, sgn in ((0.24, 1.0), (-0.34, -1.0)):
            strokes.append(_poly_stroke([
                hxf(lx, -0.22),
                hxf(lx + kick * sgn, -0.40),
                hxf(lx - 0.12 + kick * sgn, -0.40),
                hxf(lx - 0.12, -0.22),
            ], hippo_col))

        # Flapping fairy/angel wings on the hippo's back!
        flap = math.sin(t * 10.5)
        w_tip_y = 0.36 + 0.42 * flap
        w_mid_y = 0.34 + 0.24 * flap
        strokes.append(_poly_stroke([
            hxf(-0.08, 0.32), hxf(-0.28, w_tip_y), hxf(-0.44, w_mid_y), hxf(-0.22, 0.26),
        ], wing_col))

        # --- 2. FLYING COMPANION UNICORN (soaring gracefully on the right!) ---
        ux = 0.48 + 0.10 * math.cos(t * 1.3)
        uy = 0.14 + 0.24 * math.sin(t * 1.8 + 1.1) + 0.05 * audio
        upitch = 0.16 * math.cos(t * 1.8 + 1.1)
        usc = 0.34

        def uxf(px: float, py: float) -> Tuple[float, float]:
            tx, ty = _rot(px * usc, py * usc, upitch)
            return max(-0.94, min(0.94, ux + tx)), max(-0.94, min(0.94, uy + ty))

        u_phase = t * 6.0
        u_body = [
            (0.28, 0.04), (0.38, 0.26), (0.50, 0.36), (0.74, 0.28), (0.76, 0.36),
            (0.56, 0.50), (0.48, 0.66), (0.42, 0.50), (0.20, 0.24),
            (-0.28, 0.22), (-0.44, 0.08), (-0.36, -0.08), (0.16, -0.06), (0.28, 0.04),
        ]
        strokes.append(_poly_stroke([uxf(x, y) for x, y in u_body], uni_col))
        # Unicorn glowing cyan horn
        strokes.append(_poly_stroke([uxf(0.58, 0.49), uxf(0.88, 0.74)], cyan_spark))
        # Unicorn flapping wing
        uflap = math.sin(t * 9.0 + 0.8)
        strokes.append(_poly_stroke([
            uxf(0.02, 0.22), uxf(-0.26, 0.34 + 0.45 * uflap), uxf(-0.36, 0.24 + 0.20 * uflap), uxf(-0.14, 0.18),
        ], wing_col))
        # Unicorn flying legs + streaming pink tail
        l1 = 0.35 * math.sin(u_phase)
        strokes.append(_poly_stroke([uxf(0.22, -0.04), uxf(0.36 + l1 * 0.2, -0.34)], uni_col))
        strokes.append(_poly_stroke([uxf(-0.32, -0.04), uxf(-0.54 - l1 * 0.2, -0.28)], uni_col))
        utail = [uxf(-0.44 - k * 0.10, 0.14 + 0.08 * math.sin(u_phase - k * 0.9)) for k in range(5)]
        strokes.append(_poly_stroke(utail, wing_col))

        # --- 3. SPEEDING STARDUST SPARKLES (scrolling right -> left to show flight!) ---
        for k in range(3):
            sx = 0.90 - ((t * 0.65 + k * 0.33) % 1.0) * 1.80
            sy = -0.58 + k * 0.58 + 0.08 * math.sin(t * 3.0 + k * 2.1)
            sr = 0.045
            sc_c = horn_gold if k % 2 == 0 else cyan_spark
            strokes.append(line_stroke(sx - sr, sy, sx + sr, sy, sc_c[0], sc_c[1], sc_c[2]))
            strokes.append(line_stroke(sx, sy - sr, sx, sy + sr, sc_c[0], sc_c[1], sc_c[2]))

        return strokes

    if scene_id == "triceratops":
        # A Triceratops nibbling on a sugarcane stalk while sprinting away from the scrolling prairie!
        dino_grn = col(55, 255, 110)     # bright dino green
        frill_teal = col(40, 235, 195)   # scalloped Triceratops neck frill
        horn_wht = col(255, 250, 235)    # 3 sharp ivory horns
        cane_wht = col(255, 230, 170)    # sweet sugarcane stalk
        cane_red = col(255, 70, 115)     # festive sugar-stripe glint
        prairie_gold = col(255, 185, 45) # warm prairie grass & cacti
        sun_col = col(255, 120, 30)

        ground_y = -0.66
        strokes: List[Stroke] = []

        # Prairie sun sinking behind him on the far left as he flees the prairie!
        strokes.append(circle_stroke(-0.74, 0.56, 0.11, sun_col[0], sun_col[1], sun_col[2], segments=10))

        # Prairie ground line
        strokes.append(line_stroke(-0.90, ground_y, 0.90, ground_y, prairie_gold[0], prairie_gold[1], prairie_gold[2]))

        # Scrolling prairie grass tufts & a prairie cactus zooming right -> left!
        for k in range(3):
            gx = 0.88 - ((t * 0.72 + k * 0.34) % 1.0) * 1.76
            if k == 0:
                # Classic prairie saguaro cactus zooming past
                strokes.append(_poly_stroke([
                    (gx, ground_y), (gx, ground_y + 0.32),
                ], prairie_gold))
                strokes.append(_poly_stroke([
                    (gx - 0.08, ground_y + 0.22), (gx - 0.08, ground_y + 0.14),
                    (gx + 0.08, ground_y + 0.18), (gx + 0.08, ground_y + 0.26),
                ], prairie_gold))
            else:
                # Prairie grass tuft
                strokes.append(_poly_stroke([
                    (gx - 0.06, ground_y + 0.10), (gx, ground_y), (gx + 0.06, ground_y + 0.12),
                ], prairie_gold))

        # Running Triceratops (center-right, stomping energetically with bounce & pitch!)
        p = t * 6.8
        bob = 0.055 * abs(math.sin(p)) + 0.04 * audio
        pitch = 0.07 * math.sin(p)
        tx_c = 0.06 + 0.07 * math.sin(t * 1.4)
        ty_c = ground_y + 0.42 + bob
        sc = 0.52

        def xf(px: float, py: float) -> Tuple[float, float]:
            rx, ry = _rot(px * sc, py * sc, pitch)
            return max(-0.94, min(0.94, tx_c + rx)), max(-0.94, min(0.94, ty_c + ry))

        # Chunky Triceratops back, long balancing tail, belly & upper snout beak
        tail_wag = 0.08 * math.sin(p - 0.8)
        dino_body = [
            (0.42, 0.22),   # crown top
            (0.18, 0.30),   # high shoulders
            (-0.18, 0.28),  # arched back
            (-0.46, 0.12),  # rump
            (-0.84, 0.06 + tail_wag),  # swishing tail tip!
            (-0.48, -0.06),
            (-0.36, -0.18),
            (0.28, -0.16),
            (0.46, -0.04),  # neck base
            (0.78, 0.04),   # upper parrot beak
            (0.68, 0.18),   # nose bridge
            (0.42, 0.22),
        ]
        strokes.append(_poly_stroke([xf(x, y) for x, y in dino_body], dino_grn))

        # Iconic scalloped bony Triceratops FRILL behind the head!
        frill = [
            (0.44, 0.22), (0.34, 0.44), (0.24, 0.36), (0.18, 0.46),
            (0.14, 0.30), (0.24, 0.18), (0.38, 0.06),
        ]
        strokes.append(_poly_stroke([xf(x, y) for x, y in frill], frill_teal))

        # THREE SHARP IVORY HORNS (2 long curved brow horns + 1 nose horn!)
        strokes.append(_poly_stroke([xf(0.44, 0.24), xf(0.76, 0.44)], horn_wht))  # upper brow horn
        strokes.append(_poly_stroke([xf(0.48, 0.20), xf(0.80, 0.34)], horn_wht))  # second brow horn
        strokes.append(_poly_stroke([xf(0.69, 0.16), xf(0.84, 0.26)], horn_wht))  # nose horn!

        # Chomping lower jaw (knabbern!)
        chomp = 0.08 * abs(math.sin(t * 14.0))
        jaw = [(0.48, -0.04), (0.72, -0.05 - chomp), (0.76, 0.01 - chomp * 0.5)]
        strokes.append(_poly_stroke([xf(x, y) for x, y in jaw], dino_grn))

        # ZUCKERROHR (Sugarcane stalk with sweet leaf blades sticking out of his chomping mouth!)
        cane_bob = 0.05 * math.sin(t * 14.0)
        cane = [
            (0.66, 0.00 - chomp * 0.4),
            (0.98, 0.14 + cane_bob),
            (1.18, 0.26 + cane_bob * 1.4),
        ]
        strokes.append(_poly_stroke([xf(x, y) for x, y in cane], cane_wht))
        # Sweet red sugar stripe / cane node & leafy sugarcane top blades
        strokes.append(_poly_stroke([xf(0.82, 0.07 + cane_bob * 0.5), xf(0.94, 0.12 + cane_bob)], cane_red))
        strokes.append(_poly_stroke([xf(1.12, 0.22 + cane_bob), xf(1.24, 0.38 + cane_bob)], dino_grn))
        strokes.append(_poly_stroke([xf(1.12, 0.22 + cane_bob), xf(1.28, 0.16 + cane_bob)], dino_grn))

        # 4 Stompy running Triceratops legs (front pair + hind pair)
        for idx, (lx, ph_off) in enumerate(((0.24, 0.0), (0.14, math.pi), (-0.28, math.pi * 0.5), (-0.38, math.pi * 1.5))):
            ph = p + ph_off
            sw = 0.18 * math.sin(ph)
            lift = 0.11 * max(0.0, math.cos(ph))
            strokes.append(_poly_stroke([
                xf(lx, -0.15),
                xf(lx + sw * 0.6, -0.34 + lift * 0.5),
                xf(lx + sw, -0.52 + lift),
            ], dino_grn))

        return strokes

    if scene_id == "moonset":
        # Serene night sky filled with twinkling stars, shooting star, and a slow crescent moonset behind mountains!
        strokes: List[Stroke] = []

        # Alpine mountain horizon ridge across the bottom
        horizon = [
            (-0.92, -0.62), (-0.66, -0.46), (-0.42, -0.58),
            (-0.14, -0.42), (0.14, -0.56), (0.44, -0.44),
            (0.72, -0.58), (0.92, -0.50),
        ]
        strokes.append(_poly_stroke(horizon, col(65, 115, 225)))

        def horizon_y(x: float) -> float:
            for i in range(len(horizon) - 1):
                x0, y0 = horizon[i]
                x1, y1 = horizon[i + 1]
                if x0 <= x <= x1:
                    u = (x - x0) / max(1e-6, (x1 - x0))
                    return y0 + (y1 - y0) * u
            return -0.58

        # Slow majestic crescent moonset (~11s cycle)
        prog = (t * 0.09) % 1.0  # 0 = high left-center, 1 = fully set behind horizon
        mx = -0.32 + prog * 0.56
        my = 0.54 - prog * 1.28  # glides steadily down behind the ridge
        m_rad = 0.23

        # Color shifts smoothly: pearl-silver -> warm moon-gold -> deep twilight rose-amber as it sets
        if prog < 0.5:
            f = prog / 0.5
            mcol = col(245 + 10 * f, 242 - 30 * f, 255 - 115 * f)
        else:
            f = (prog - 0.5) / 0.5
            mcol = col(255, 212 - 115 * f, 140 - 70 * f)

        # Clean crisp crescent moon: outer arc on the right, concave inner arc meeting cleanly at both tips!
        outer_arc = []
        for i in range(15):
            a = -0.68 * math.pi + (1.36 * math.pi * i / 14.0)
            outer_arc.append((mx + m_rad * math.cos(a), my + m_rad * math.sin(a)))
        p_top = outer_arc[-1]
        p_bot = outer_arc[0]
        inner_arc = []
        for i in range(1, 10):
            u = i / 10.0  # 0 (top tip) -> 1 (bottom tip)
            ang = 0.5 * math.pi - u * math.pi
            # Smooth inward curve joining p_top and p_bot cleanly
            ix = p_top[0] * (1.0 - u) + p_bot[0] * u + (m_rad * 0.62) * math.cos(ang)
            iy = p_top[1] * (1.0 - u) + p_bot[1] * u
            inner_arc.append((ix, iy))
        moon_poly = outer_arc + inner_arc + [outer_arc[0]]

        # Clip moon segments below the mountain ridge so it genuinely sinks behind the hills!
        cur_seg: List[Tuple[float, float]] = []
        for px, py in moon_poly:
            if py >= horizon_y(px):
                cur_seg.append((max(-0.92, min(0.92, px)), max(-0.92, min(0.92, py))))
            else:
                if len(cur_seg) >= 2:
                    strokes.append(_poly_stroke(cur_seg, mcol))
                cur_seg = []
        if len(cur_seg) >= 2:
            strokes.append(_poly_stroke(cur_seg, mcol))

        # 11 beautiful twinkling stars across the sky (4-point sparkles, 5-point stars & delicate glints)
        star_palette = [
            col(255, 250, 235),  # warm starlight white
            col(255, 225, 130),  # golden star
            col(175, 235, 255),  # ice-blue star
            col(255, 195, 240),  # soft rose-starlight
        ]
        # (x, y, base_size, kind: 0=4-pt diamond sparkle, 1=5-pt star, 2=mini cross, freq, phase)
        stars = [
            (-0.76,  0.64, 0.11, 0, 2.2, 0.0),
            (-0.48,  0.76, 0.07, 2, 3.1, 1.2),
            (-0.12,  0.72, 0.10, 1, 1.9, 2.4),
            ( 0.26,  0.68, 0.12, 0, 2.5, 0.7),
            ( 0.64,  0.74, 0.09, 1, 2.8, 3.5),
            ( 0.80,  0.40, 0.10, 0, 2.1, 1.9),
            (-0.78,  0.18, 0.08, 2, 3.4, 4.1),
            (-0.46,  0.26, 0.06, 2, 2.9, 2.7),
            ( 0.48,  0.34, 0.07, 2, 3.6, 0.4),
            ( 0.74,  0.04, 0.08, 0, 2.4, 5.0),
            (-0.62, -0.14, 0.06, 2, 3.2, 1.5),
        ]
        for idx, (sx, sy, ssz, kind, freq, ph) in enumerate(stars):
            twinkle = 0.55 + 0.45 * math.sin(t * freq + ph) + 0.18 * audio
            r = ssz * twinkle
            scol = star_palette[idx % len(star_palette)]
            if kind == 0:
                # Elegant 4-point sparkle star (diamond flare)
                ir = r * 0.24
                pts = [
                    (sx, sy + r), (sx + ir, sy + ir), (sx + r, sy),
                    (sx + ir, sy - ir), (sx, sy - r), (sx - ir, sy - ir),
                    (sx - r, sy), (sx - ir, sy + ir), (sx, sy + r),
                ]
                strokes.append(_poly_stroke(pts, scol))
            elif kind == 1:
                # Classic continuous 5-point star
                order = [0, 2, 4, 1, 3, 0]
                rot = math.pi / 2.0 + 0.12 * math.sin(t * 0.8 + ph)
                pts = [(sx + r * math.cos(rot + 2.0 * math.pi * k / 5.0),
                        sy + r * math.sin(rot + 2.0 * math.pi * k / 5.0)) for k in order]
                strokes.append(_poly_stroke(pts, scol))
            else:
                # Crisp twinkling cross star
                strokes.append(line_stroke(sx - r, sy, sx + r, sy, scol[0], scol[1], scol[2]))
                strokes.append(line_stroke(sx, sy - r, sx, sy + r, scol[0], scol[1], scol[2]))

        # Occasional graceful shooting star (Sternschnuppe) streaking across the upper sky!
        shoot_cyc = (t * 0.28) % 1.0
        if shoot_cyc < 0.24:
            su = shoot_cyc / 0.24
            head_x = 0.78 - su * 1.15
            head_y = 0.82 - su * 0.44
            tail_x = head_x + 0.22 * (1.0 - 0.3 * su)
            tail_y = head_y + 0.085 * (1.0 - 0.3 * su)
            sh_c = col(255, 250, 235)
            strokes.append(line_stroke(tail_x, tail_y, head_x, head_y, sh_c[0], sh_c[1], sh_c[2]))

        return strokes

    if scene_id == "mario_dance":
        # Super Mario grooving & jumping with red cap, iconic mustache, blue overalls, spinning coin & star!
        m_red = col(255, 20, 28)       # iconic Mario red cap & shirt
        m_blue = col(35, 130, 255)     # classic blue overalls
        m_skin = col(255, 200, 150)    # warm peach face & nose
        m_stache = col(255, 130, 35)   # bold visible amber-brown mustache
        m_gold = col(255, 225, 45)     # overall buttons, spinning coin & star
        m_white = col(250, 250, 255)   # gloves & hat badge
        m_green = col(50, 245, 95)     # warp pipe rim / dance floor

        strokes: List[Stroke] = []

        # Dance beat rhythm (alternates disco groove & classic Mario fist-pump jump!)
        beat = t * 5.8
        hop = abs(math.sin(beat))
        hip_sway = 0.08 * math.sin(beat)
        torso_tilt = 0.13 * math.sin(beat)
        cy = -0.06 + 0.12 * hop + 0.08 * audio
        cx = 0.06 * math.sin(beat * 0.5)
        sc = 0.68

        def xf(px: float, py: float) -> Tuple[float, float]:
            rx, ry = _rot(px * sc, py * sc, torso_tilt)
            return max(-0.92, min(0.92, cx + rx)), max(-0.92, min(0.92, cy + ry))

        # Iconic RED CAP with brim sticking right
        cap = [
            (-0.26, 0.56), (-0.22, 0.78), (0.04, 0.84), (0.24, 0.74),
            (0.28, 0.58), (0.44, 0.56), (0.28, 0.52), (-0.26, 0.56),
        ]
        strokes.append(_poly_stroke([xf(x, y) for x, y in cap], m_red))
        # Little white 'M' emblem on cap
        strokes.append(_poly_stroke([
            xf(-0.08, 0.64), xf(-0.08, 0.75), xf(0.00, 0.68), xf(0.08, 0.75), xf(0.08, 0.64),
        ], m_white))

        # Round face + big iconic Mario nose!
        face = [
            (-0.22, 0.54), (-0.24, 0.34), (-0.12, 0.22), (0.14, 0.22),
            (0.26, 0.32), (0.36, 0.38), (0.26, 0.46), (0.24, 0.54),
        ]
        strokes.append(_poly_stroke([xf(x, y) for x, y in face], m_skin))

        # Classic thick wavy Mario MUSTACHE (Schnauz!)
        stache = [
            (-0.06, 0.30), (0.04, 0.34), (0.14, 0.30), (0.24, 0.34), (0.34, 0.29),
            (0.22, 0.26), (0.08, 0.26), (-0.06, 0.30),
        ]
        strokes.append(_poly_stroke([xf(x, y) for x, y in stache], m_stache))

        # Blue overalls torso (wiggles with hip_sway!)
        torso = [
            (-0.24, 0.20), (-0.28 + hip_sway, -0.24),
            (0.28 + hip_sway, -0.24), (0.24, 0.20), (-0.24, 0.20),
        ]
        strokes.append(_poly_stroke([xf(x, y) for x, y in torso], m_blue))
        # Two golden overall buttons!
        strokes.append(circle_stroke(*xf(-0.11, 0.06), 0.032, m_gold[0], m_gold[1], m_gold[2], segments=6))
        strokes.append(circle_stroke(*xf(0.11, 0.06), 0.032, m_gold[0], m_gold[1], m_gold[2], segments=6))

        # Groovy dancing arms (alternating classic fist-pump high & disco groove!)
        arm_wave = math.sin(beat)
        # Left arm (red sleeve + white glove)
        la_elbow = (-0.42, 0.14 - 0.14 * arm_wave)
        la_hand = (-0.52, 0.42 - 0.44 * arm_wave)
        strokes.append(_poly_stroke([xf(-0.24, 0.16), xf(*la_elbow), xf(*la_hand)], m_red))
        strokes.append(circle_stroke(*xf(*la_hand), 0.052, m_white[0], m_white[1], m_white[2], segments=7))

        # Right arm (punches skyward on opposite beat — classic Super Mario jump!)
        ra_elbow = (0.42, 0.14 + 0.16 * arm_wave)
        ra_hand = (0.52, 0.44 + 0.42 * arm_wave)
        strokes.append(_poly_stroke([xf(0.24, 0.16), xf(*ra_elbow), xf(*ra_hand)], m_red))
        strokes.append(circle_stroke(*xf(*ra_hand), 0.052, m_white[0], m_white[1], m_white[2], segments=7))

        # Kicking dancing legs & boots!
        lk = max(0.0, math.sin(beat))
        rk = max(0.0, -math.sin(beat))
        # Left leg
        strokes.append(_poly_stroke([
            xf(-0.16 + hip_sway, -0.24),
            xf(-0.24 - 0.18 * lk, -0.46 + 0.14 * lk),
            xf(-0.36 - 0.22 * lk, -0.64 + 0.24 * lk),
        ], m_blue))
        # Right leg
        strokes.append(_poly_stroke([
            xf(0.16 + hip_sway, -0.24),
            xf(0.24 + 0.18 * rk, -0.46 + 0.14 * rk),
            xf(0.36 + 0.22 * rk, -0.64 + 0.24 * rk),
        ], m_blue))

        # Spinning Mario Gold Coin on the upper left!
        coin_w = 0.095 * max(0.18, abs(math.cos(t * 4.5)))
        coin_y = 0.58 + 0.07 * math.sin(t * 5.0)
        coin = [( -0.68 + coin_w * math.cos(2.0 * math.pi * i / 12.0),
                  coin_y + 0.12 * math.sin(2.0 * math.pi * i / 12.0)) for i in range(13)]
        strokes.append(_poly_stroke(coin, m_gold))

        # Bouncing Super Star on the upper right!
        st_y = 0.56 + 0.08 * math.cos(t * 4.8)
        st_r = 0.13 * (0.9 + 0.12 * abs(math.sin(t * 6.0)))
        st_rot = math.pi / 2.0 + 0.25 * math.sin(t * 3.0)
        order = [0, 2, 4, 1, 3, 0]
        star_pts = [(0.68 + st_r * math.cos(st_rot + 2.0 * math.pi * k / 5.0),
                     st_y + st_r * math.sin(st_rot + 2.0 * math.pi * k / 5.0)) for k in order]
        strokes.append(_poly_stroke(star_pts, m_gold if int(t * 8) % 2 == 0 else m_white))

        # Green warp-pipe dance floor bar at the bottom
        strokes.append(_poly_stroke([(-0.52, -0.74), (0.52, -0.74), (0.52, -0.64), (-0.52, -0.64), (-0.52, -0.74)], m_green))
        return strokes

    if scene_id == "la_linea":
        # Authentic Osvaldo Cavandoli "La Linea" — iconic continuous silhouette, hooked nose, expressive eye/brow,
        # whistling music note, pot-belly, bent gesturing arm, and comic scolding at the ground gap!
        gy = -0.34
        gap_l, gap_r = 0.04, 0.36
        line_wht = col(250, 252, 255)
        angry_red = col(255, 55, 55)
        note_cyan = col(120, 230, 255)
        yell_yel = col(255, 225, 70)

        cyc = (t * 0.15) % 1.0  # ~6.6s full Cavandoli comic episode
        strokes: List[Stroke] = []

        def draw_linea(
            cx: float,
            base_y: float,
            stride: float,
            arm_angle: float,
            mouth_open: float,
            lean: float,
            angry: bool,
            connected_left: bool,
            connected_right: bool,
            main_col,
        ):
            sc = 0.50

            def pt(px: float, py: float) -> Tuple[float, float]:
                lx = px + py * lean
                return max(-0.94, min(0.94, cx + lx * sc)), max(-0.92, min(0.92, base_y + py * sc))

            # Expressive bent arm reaching cleanly forward with pointing hand/finger!
            sh_x, sh_y = 0.20, 0.56
            el_x = sh_x + 0.19 * math.cos(arm_angle - 0.35)
            el_y = sh_y + 0.19 * math.sin(arm_angle - 0.35)
            hd_x = el_x + 0.20 * math.cos(arm_angle + 0.20)
            hd_y = el_y + 0.20 * math.sin(arm_angle + 0.20)
            f1_x, f1_y = hd_x + 0.08 * math.cos(arm_angle + 0.35), hd_y + 0.08 * math.sin(arm_angle + 0.35)
            f2_x, f2_y = hd_x + 0.06 * math.cos(arm_angle - 0.30), hd_y + 0.06 * math.sin(arm_angle - 0.30)

            # Iconic Cavandoli continuous outline:
            # Back heel -> back calf -> rounded rear & back -> curved neck -> smooth domed head ->
            # BIG curved drooping La Linea nose -> upper lip -> expressive open mouth -> rounded chin ->
            # shoulder -> bent gesturing arm -> rounded pot-belly -> front thigh -> front toe!
            m_drop = 0.13 * mouth_open
            m_in = 0.11 * mouth_open
            back_foot_x = -0.20 - stride
            front_foot_x = 0.22 + stride
            back_knee_x = -0.15 - stride * 0.4
            front_knee_x = 0.16 + stride * 0.5

            body_pts = [
                pt(back_foot_x - 0.08, 0.0),
                pt(back_foot_x, 0.05),
                pt(back_knee_x, 0.22),
                pt(-0.18, 0.44),       # rounded lower back
                pt(-0.16, 0.68),       # upper back / neck
                pt(-0.22, 0.84),       # back of cranium
                pt(-0.18, 1.04),       # upper back head curve
                pt(-0.04, 1.15),       # domed top of head
                pt(0.12, 1.12),        # forehead top
                pt(0.20, 1.01),        # brow ridge
                pt(0.36, 0.99),        # bridge of iconic big nose
                pt(0.47, 0.91),        # bulbous curved nose tip!
                pt(0.41, 0.83),        # underside of big nose
                pt(0.24, 0.85),        # upper lip corner
                pt(0.26 - m_in, 0.79 - m_drop * 0.4),   # inside shouting mouth!
                pt(0.25, 0.72 - m_drop),                # lower lip
                pt(0.18, 0.67 - m_drop * 0.5),          # chin
                pt(sh_x, sh_y),                         # front shoulder
                pt(el_x, el_y),                         # bent elbow
                pt(hd_x, hd_y),                         # hand
                pt(f1_x, f1_y),                         # pointing finger
                pt(hd_x, hd_y),
                pt(f2_x, f2_y),                         # lower finger
                pt(el_x - 0.02, el_y - 0.05),           # underside of arm
                pt(0.16, 0.50),                         # armpit
                pt(0.24, 0.36),                         # cute Cavandoli pot-belly!
                pt(0.20, 0.24),                         # hip
                pt(front_knee_x, 0.18),                 # front knee
                pt(front_foot_x, 0.04),                 # front ankle
                pt(front_foot_x + 0.09, 0.0),           # front toe
            ]

            # Connect continuously into the ground line just like the original animated line!
            full_line: List[Tuple[float, float]] = []
            if connected_left:
                full_line.append((-0.92, gy))
                full_line.extend(body_pts)
                full_line.append((gap_l, gy))
                strokes.append(_poly_stroke(full_line, main_col))
                strokes.append(_poly_stroke([(gap_r, gy), (0.92, gy)], line_wht))
            elif connected_right:
                strokes.append(_poly_stroke([(-0.92, gy), (gap_l, gy)], line_wht))
                full_line.append((gap_r, gy))
                full_line.extend(body_pts)
                full_line.append((0.92, gy))
                strokes.append(_poly_stroke(full_line, main_col))
            else:
                strokes.append(_poly_stroke([(-0.92, gy), (gap_l, gy)], line_wht))
                strokes.append(_poly_stroke(body_pts, main_col))
                strokes.append(_poly_stroke([(gap_r, gy), (0.92, gy)], line_wht))

            # Expressive floating Cavandoli eye + animated eyebrow!
            eye_x, eye_y = pt(0.11, 0.96)
            strokes.append(circle_stroke(eye_x, eye_y, 0.024, main_col[0], main_col[1], main_col[2], segments=6))
            if angry:
                # Furrowed angry eyebrow slanted down toward the nose!
                strokes.append(_poly_stroke([pt(0.03, 1.07), pt(0.18, 1.01)], angry_red))
            else:
                # Happy raised curved eyebrow
                strokes.append(_poly_stroke([pt(0.04, 1.04), pt(0.11, 1.07), pt(0.17, 1.04)], main_col))

        if cyc < 0.34:
            # Phase 1: Carefree jaunty walk whistling a tune (♪) along the left line!
            u = cyc / 0.34
            cx = -0.74 + u * 0.62
            stride = 0.16 * math.sin(t * 9.5)
            arm_ang = -0.35 + 0.35 * math.cos(t * 9.5)
            bob = 0.02 * abs(math.sin(t * 9.5))
            draw_linea(cx, gy + bob, stride, arm_ang, mouth_open=0.18, lean=0.06, angry=False,
                       connected_left=True, connected_right=False, main_col=line_wht)
            # Little whistling music note ♪ drifting up in front of his nose!
            nx = cx + 0.28 + 0.04 * math.sin(t * 5.0)
            ny = gy + 0.62 + 0.08 * ((t * 1.4) % 1.0)
            strokes.append(_poly_stroke([(nx, ny), (nx, ny + 0.11), (nx + 0.06, ny + 0.08)], note_cyan))
            strokes.append(circle_stroke(nx - 0.025, ny, 0.024, note_cyan[0], note_cyan[1], note_cyan[2], segments=6))

        elif cyc < 0.60:
            # Phase 2: SUDDEN HALT AT THE GAP! Points down into the gap & scolds the animator ("Ba-du-ba-da!")
            u = (cyc - 0.34) / 0.26
            cx = gap_l - 0.16
            if u < 0.45:
                # Leaning way forward peering & pointing straight down into the gap!
                arm_ang = -0.70 + 0.18 * math.sin(t * 12.0)
                lean = 0.20
            else:
                # Shaking pointing finger forward/upward at the animator!
                arm_ang = 0.35 + 0.38 * math.sin(t * 18.0)
                lean = -0.04 + 0.08 * math.sin(t * 12.0)
            mouth = 0.35 + 0.65 * abs(math.sin(t * 20.0))
            c_now = yell_yel if int(t * 10) % 2 == 0 else line_wht
            draw_linea(cx, gy, stride=0.0, arm_angle=arm_ang, mouth_open=mouth, lean=lean, angry=True,
                       connected_left=True, connected_right=False, main_col=c_now)
            # Classic comic '!' / shouting bursts above his head
            strokes.append(line_stroke(cx + 0.06, gy + 0.68, cx + 0.06, gy + 0.84, angry_red[0], angry_red[1], angry_red[2]))
            strokes.append(line_stroke(cx + 0.06, gy + 0.60, cx + 0.06, gy + 0.63, angry_red[0], angry_red[1], angry_red[2]))

        elif cyc < 0.76:
            # Phase 3: HEROIC STRETCHY LEAP across the gap!
            u = (cyc - 0.60) / 0.16
            cx = (gap_l - 0.16) + u * ((gap_r + 0.18) - (gap_l - 0.16))
            arc = 4.0 * u * (1.0 - u)
            by = gy + 0.36 * arc + 0.05 * audio
            draw_linea(cx, by, stride=0.26 * arc, arm_angle=0.85 * arc, mouth_open=0.5 * arc,
                       lean=0.22 * (1.0 - 2.0 * u), angry=False,
                       connected_left=False, connected_right=False, main_col=line_wht)

        else:
            # Phase 4: Triumphant whistling strut off to the right!
            u = (cyc - 0.76) / 0.24
            cx = (gap_r + 0.18) + u * 0.30
            stride = 0.16 * math.sin(t * 9.5)
            arm_ang = 0.15 + 0.35 * math.cos(t * 9.5)
            bob = 0.02 * abs(math.sin(t * 9.5))
            draw_linea(cx, gy + bob, stride, arm_ang, mouth_open=0.15, lean=0.04, angry=False,
                       connected_left=False, connected_right=True, main_col=line_wht)

        # Crisp short vertical cliff edges marking the Unterbruch am Boden
        strokes.append(line_stroke(gap_l, gy, gap_l, gy - 0.13, angry_red[0], angry_red[1], angry_red[2]))
        strokes.append(line_stroke(gap_r, gy, gap_r, gy - 0.13, angry_red[0], angry_red[1], angry_red[2]))
        return strokes

    if scene_id == "mosquito_strobe":
        # Hypnotic fast-spinning strobe spiral + buzzing erratic Stechmücke (mosquito)!
        strokes: List[Stroke] = []

        # --- 1. STROBOSCOPIC VORTEX SPIRAL ---
        # Punchy strobe duty cycle (~11 Hz): flashes bright white/cyan/magenta/green, brief dark beat
        strobe_step = int(t * 11.0)
        strobe_on = (strobe_step % 3) != 2  # 2 beats ON, 1 crisp beat OFF for true strobe punch!
        if strobe_on:
            strobe_palette = [
                col(255, 255, 255),  # harsh strobe white
                col(0, 255, 255),    # electric cyan
                col(255, 20, 220),   # rave magenta
                col(70, 255, 60),    # acid green
            ]
            sp_col = strobe_palette[(strobe_step // 2) % len(strobe_palette)]
            sp_pts: List[Tuple[float, float]] = []
            turns = 2.65
            segs = 44
            spin = t * 5.2
            max_r = 0.86 * (0.94 + 0.08 * audio)
            for i in range(segs + 1):
                u = i / float(segs)
                ang = u * turns * 2.0 * math.pi - spin
                rad = 0.06 + u * max_r
                sp_pts.append((rad * math.cos(ang), rad * math.sin(ang)))
            strokes.append(_poly_stroke(sp_pts, sp_col))

        # --- 2. BUZZING STECHMÜCKE (MOSQUITO) ---
        # Erratic mosquito flight: sudden dart + buzz-hover jitter!
        mx = 0.24 * math.sin(t * 2.3) + 0.12 * math.cos(t * 5.7)
        my = 0.20 * math.cos(t * 1.9) + 0.10 * math.sin(t * 6.3) + 0.05 * audio
        # Tiny nervous buzz vibration
        mx += 0.018 * math.sin(t * 37.0)
        my += 0.018 * math.cos(t * 41.0)
        # Flip facing direction subtly with horizontal velocity, gentle pitch tilt
        vx = 0.24 * 2.3 * math.cos(t * 2.3) - 0.12 * 5.7 * math.sin(t * 5.7)
        face_dir = 1.0 if vx >= -0.05 else -1.0
        tilt = 0.16 * math.sin(t * 4.5) * face_dir
        sc = 0.44

        def mxf(px: float, py: float) -> Tuple[float, float]:
            rx, ry = _rot(px * face_dir * sc, py * sc, tilt)
            return max(-0.94, min(0.94, mx + rx)), max(-0.94, min(0.94, my + ry))

        body_col = col(255, 220, 60)   # vivid yellow-amber mosquito body (pops against strobe!)
        blood_col = col(255, 20, 35)   # glowing blood-red Stechrüssel & blood-filled belly tip!
        wing_col = col(215, 245, 255)  # shimmering translucent buzz wings
        leg_col = col(255, 130, 50)

        # Slender humped mosquito thorax + curved segmented abdomen + round head
        head_thorax = [
            (0.46, 0.08), (0.34, 0.16), (0.24, 0.12),   # head
            (0.16, 0.22), (-0.04, 0.20), (-0.16, 0.06), # humped thorax
            (0.24, 0.02), (0.36, 0.00), (0.46, 0.08),
        ]
        abdomen = [
            (-0.14, 0.10), (-0.38, 0.02), (-0.64, -0.14),
            (-0.74, -0.24), (-0.58, -0.24), (-0.32, -0.10), (-0.12, 0.02),
        ]
        strokes.append(_poly_stroke([mxf(x, y) for x, y in head_thorax], body_col))
        strokes.append(_poly_stroke([mxf(x, y) for x, y in abdomen], blood_col))

        # Iconic long needle-sharp STECHRÜSSEL (proboscis) + tiny antennae!
        strokes.append(_poly_stroke([mxf(0.46, 0.05), mxf(0.96, -0.14)], blood_col))
        strokes.append(_poly_stroke([mxf(0.42, 0.14), mxf(0.58, 0.28)], body_col))

        # Ultra-fast vibrating buzz wings!
        buzz = math.sin(t * 48.0)
        w1_y = 0.44 + 0.26 * buzz
        w2_y = 0.40 - 0.24 * buzz
        strokes.append(_poly_stroke([
            mxf(0.06, 0.20), mxf(-0.16, w1_y), mxf(-0.46, w1_y - 0.06), mxf(-0.08, 0.16),
        ], wing_col))
        strokes.append(_poly_stroke([
            mxf(0.02, 0.18), mxf(-0.22, w2_y), mxf(-0.48, w2_y - 0.08), mxf(-0.10, 0.14),
        ], wing_col))

        # 3 long spindly dangling mosquito legs (classic bent Stechmücke silhouette!)
        twitch = 0.06 * math.sin(t * 14.0)
        for lx, knee_dx, foot_dx, foot_y in (
            (0.18, 0.16, 0.34, -0.34),   # front leg reaching forward
            (0.02, -0.02, 0.04, -0.46),  # middle leg hanging down
            (-0.14, -0.22, -0.46, -0.42),# long rear leg trailing back!
        ):
            strokes.append(_poly_stroke([
                mxf(lx, 0.02),
                mxf(lx + knee_dx, -0.20 + twitch),
                mxf(lx + foot_dx, foot_y - twitch),
            ], leg_col))

        return strokes

    if scene_id == "mario_memorial":
        # Respectful, calm 3-part memorial tribute for Mario Purkathofer (1974-2026) — Dock18 & SGMK friend.
        pearl = col(245, 246, 255)      # serene luminous white
        candle_gold = col(255, 195, 75) # warm candlelight amber-gold
        soft_rose = col(255, 130, 175)  # gentle warm rose heart
        sky_blue = col(130, 210, 255)   # peaceful starlight blue

        phase = int(t / 8.0) % 3
        strokes: List[Stroke] = []
        breathe = 0.025 * math.sin(t * 1.1)

        def small_sparkle(sx: float, sy: float, r: float, scol):
            strokes.append(line_stroke(sx - r, sy, sx + r, sy, scol[0], scol[1], scol[2]))
            strokes.append(line_stroke(sx, sy - r, sx, sy + r, scol[0], scol[1], scol[2]))

        def soft_heart(hx: float, hy: float, hsz: float, hcol):
            pts = []
            for i in range(17):
                u = (2.0 * math.pi * i) / 16.0
                px = (16.0 * (math.sin(u) ** 3)) / 17.0
                py = (13.0 * math.cos(u) - 5.0 * math.cos(2.0 * u) - 2.0 * math.cos(3.0 * u) - math.cos(4.0 * u)) / 17.0
                pts.append((hx + px * hsz, hy + py * hsz))
            strokes.append(_poly_stroke(pts, hcol))

        if phase == 0:
            # Part 1: MARIO / 1974-2026 + gentle heart & stars
            strokes.extend(render_text_strokes("MARIO", pearl, cx=0.0, cy=0.34 + breathe, max_width=1.28, max_height=0.38))
            strokes.extend(render_text_strokes("1974-2026", candle_gold, cx=0.0, cy=-0.12 + breathe, max_width=1.26, max_height=0.22))
            soft_heart(0.0, -0.52, 0.14 * (1.0 + 0.08 * math.sin(t * 1.6)), soft_rose)
            r1 = 0.06 + 0.025 * math.sin(t * 1.8)
            r2 = 0.06 + 0.025 * math.cos(t * 1.8)
            small_sparkle(-0.68, 0.56, r1, sky_blue)
            small_sparkle(0.68, 0.56, r2, candle_gold)
            return strokes

        if phase == 1:
            # Part 2: Serene flickering memorial candle + rising golden embers & quiet stars
            # Candle body (pearl-white)
            candle = [(-0.12, -0.72), (-0.12, -0.06), (0.12, -0.06), (0.12, -0.72), (-0.12, -0.72)]
            strokes.append(_poly_stroke(candle, pearl))
            # Soft glowing flame gently swaying
            sway = 0.035 * math.sin(t * 3.1) + 0.015 * math.sin(t * 6.7)
            flame_h = 0.36 + 0.04 * math.sin(t * 4.2)
            flame = [
                (0.0, -0.02),
                (0.11 + sway * 0.4, 0.10),
                (0.07 + sway * 0.7, 0.24),
                (sway, flame_h),
                (-0.07 + sway * 0.7, 0.24),
                (-0.11 + sway * 0.4, 0.10),
                (0.0, -0.02),
            ]
            strokes.append(_poly_stroke(flame, candle_gold))
            # Warm halo arc around flame
            halo_r = 0.34 + 0.03 * math.sin(t * 1.4)
            halo = [(halo_r * math.cos(a), 0.16 + halo_r * math.sin(a))
                    for a in [2.0 * math.pi * i / 24.0 for i in range(25)]]
            strokes.append(_poly_stroke(halo, col(255, 155, 65)))

            # Quiet stars & gentle rising light spark
            for idx, (sx, sy, ph) in enumerate(((-0.62, 0.52, 0.0), (0.62, 0.52, 1.5), (-0.48, -0.20, 3.0), (0.48, -0.20, 4.2))):
                sr = 0.05 + 0.025 * math.sin(t * 1.7 + ph)
                small_sparkle(sx, sy, sr, sky_blue if idx % 2 == 0 else pearl)
            up_u = (t * 0.22) % 1.0
            small_sparkle(0.04 * math.sin(t * 2.0), 0.38 + up_u * 0.44, 0.04 * math.sin(up_u * math.pi), candle_gold)
            return strokes

        # Part 3: FOR MARIO + peaceful breathing infinity / light wave (Dock18 & SGMK)
        strokes.extend(render_text_strokes("FOR MARIO", pearl, cx=0.0, cy=0.40 + breathe, max_width=1.42, max_height=0.28))
        # Graceful lemniscate (infinity symbol ∞) gently breathing in gold & sky blue
        inf_pts: Stroke = []
        segs = 36
        inf_sc = 0.56 * (0.96 + 0.04 * math.sin(t * 1.2))
        for i in range(segs + 1):
            u = (2.0 * math.pi * i) / segs + t * 0.25
            denom = 1.0 + math.sin(u) ** 2
            ix = inf_sc * math.cos(u) / denom
            iy = -0.18 + inf_sc * math.sin(u) * math.cos(u) / denom * 1.15
            mix = 0.5 + 0.5 * math.sin(u - t * 0.6)
            cr = int(candle_gold[0] * mix + sky_blue[0] * (1.0 - mix))
            cg = int(candle_gold[1] * mix + sky_blue[1] * (1.0 - mix))
            cb = int(candle_gold[2] * mix + sky_blue[2] * (1.0 - mix))
            inf_pts.append((ix, iy, cr, cg, cb))
        strokes.append(inf_pts)
        soft_heart(0.0, -0.62, 0.12 * (1.0 + 0.07 * math.sin(t * 1.5)), soft_rose)
        return strokes

    if scene_id == "concert_show":
        # Big Festival / Arena Concert Laser Show — 5 classic aerial beam effects cycling every ~5s!
        # 0: Liquid Sky Wave Sheet   1: Stadium Beam Fan (Fächer)   2: Hyperspace Cone Tunnel
        # 3: Double Helix Curtain    4: Arena Drop Starburst & X-Beams
        c_grn = col(20, 255, 70)
        c_cyn = col(0, 245, 255)
        c_mag = col(255, 15, 235)
        c_red = col(255, 18, 28)
        c_blu = col(40, 110, 255)
        c_wht = col(255, 255, 255)
        c_amb = col(255, 190, 20)
        palette = [c_cyn, c_grn, c_mag, c_wht, c_red, c_blu, c_amb]

        phase = int(t / 5.0) % 5
        beat = 1.0 + 0.25 * audio + 0.08 * math.sin(t * 8.0)
        strokes: List[Stroke] = []

        if phase == 0:
            # --- 1. LIQUID SKY (Undulating glowing ceiling beam sheets) ---
            tilt = 0.22 * math.sin(t * 0.9)
            segs = 28
            for layer, (y_base, freq, spd, amp, lcol) in enumerate((
                (0.18, 3.2, 4.5, 0.16, c_cyn),
                (-0.18, 2.4, -3.8, 0.14, c_grn if int(t * 0.8) % 2 == 0 else c_mag),
            )):
                pts = []
                for i in range(segs + 1):
                    x = -0.92 + (1.84 * i / segs)
                    y = y_base + amp * beat * math.sin(x * freq + t * spd + layer * 1.5)
                    rx, ry = _rot(x, y, tilt)
                    pts.append((max(-0.94, min(0.94, rx)), max(-0.94, min(0.94, ry))))
                strokes.append(_poly_stroke(pts, lcol))
            return strokes

        if phase == 1:
            # --- 2. STADIUM BEAM FAN (Classic festival sweeping dotted-beam Fächer!) ---
            # 9 crisp concentrated aerial beam spots sweeping like a seesaw + opening/closing!
            num_beams = 9
            spread = 0.45 + 0.45 * abs(math.sin(t * 1.1))
            tilt = 0.42 * math.sin(t * 1.6)
            y_sweep = 0.35 * math.cos(t * 1.2)
            base_c = palette[int(t * 1.4) % len(palette)]
            alt_c = palette[(int(t * 1.4) + 2) % len(palette)]
            for i in range(num_beams):
                u = (i / float(num_beams - 1)) * 2.0 - 1.0  # -1..+1
                bx = u * spread * 0.92
                by = y_sweep + 0.10 * math.sin(t * 5.0 + i * 0.8)
                rx, ry = _rot(bx, by, tilt)
                rx, ry = max(-0.92, min(0.92, rx)), max(-0.92, min(0.92, ry))
                bc = base_c if i % 2 == 0 else alt_c
                # Short crisp concentrated beam bar (creates intense individual laser shafts in air!)
                strokes.append(line_stroke(rx - 0.025, ry, rx + 0.025, ry, bc[0], bc[1], bc[2]))
            return strokes

        if phase == 2:
            # --- 3. HYPERSPACE CONE TUNNEL (3D expanding circular & diamond beam cones) ---
            for ring in range(3):
                z = (t * 0.95 + ring / 3.0) % 1.0
                rad = 0.10 + (z ** 1.15) * 0.80 * min(1.15, beat)
                rc = palette[(ring * 2 + int(t * 1.2)) % len(palette)]
                if ring % 2 == 0:
                    # Smooth circular beam cone
                    strokes.append(circle_stroke(0.0, 0.0, min(0.90, rad), rc[0], rc[1], rc[2], segments=24))
                else:
                    # Counter-rotating diamond/square cone
                    rot = t * 1.6 * (1 if ring == 1 else -1)
                    sq = [(min(0.90, rad) * math.cos(rot + k * math.pi / 2.0),
                           min(0.90, rad) * math.sin(rot + k * math.pi / 2.0)) for k in range(5)]
                    strokes.append(_poly_stroke(sq, rc))
            return strokes

        if phase == 3:
            # --- 4. DOUBLE HELIX / WAVE CURTAIN (Intertwined high-energy festival ribbons) ---
            segs = 32
            for strand, (ph_off, scol) in enumerate(((0.0, c_mag), (math.pi, c_cyn))):
                pts = []
                for i in range(segs + 1):
                    x = -0.92 + (1.84 * i / segs)
                    env = math.cos(x * 1.1)
                    y = 0.52 * beat * env * math.sin(x * 3.8 - t * 5.2 + ph_off)
                    pts.append((x, max(-0.90, min(0.90, y))))
                strokes.append(_poly_stroke(pts, scol))
            # Center slicing white horizon beam
            strokes.append(line_stroke(-0.90, 0.0, 0.90, 0.0, c_wht[0], c_wht[1], c_wht[2]))
            return strokes

        # --- 5. ARENA DROP STARBURST & X-BEAMS (High-energy rave climax!) ---
        rot = t * 2.2
        c1 = c_wht if int(t * 10) % 4 == 0 else palette[int(t * 2.5) % len(palette)]
        c2 = palette[(int(t * 2.5) + 3) % len(palette)]
        # Spinning X-cross full-arena slicing beams
        for k in range(2):
            a = rot + k * (math.pi / 2.0)
            r_len = 0.88 * min(1.05, beat)
            strokes.append(line_stroke(
                -r_len * math.cos(a), -r_len * math.sin(a),
                r_len * math.cos(a), r_len * math.sin(a),
                c1[0], c1[1], c1[2],
            ))
        # Pulsing counter-rotating octagonal strobe ring
        oct_r = (0.42 + 0.34 * abs(math.sin(t * 4.2))) * min(1.1, beat)
        oct_pts = [(oct_r * math.cos(-rot * 0.8 + 2.0 * math.pi * i / 8.0),
                    oct_r * math.sin(-rot * 0.8 + 2.0 * math.pi * i / 8.0)) for i in range(9)]
        strokes.append(_poly_stroke(oct_pts, c2))
        return strokes

    if scene_id == "water_waves":
        # Mesmerizing liquid water scene: falling teardrops -> expanding perspective ripple rings + rolling ocean waves!
        deep_blue = col(30, 105, 255)
        aqua = col(0, 225, 255)
        seafoam = col(195, 252, 255)
        pearl = col(245, 252, 255)

        strokes: List[Stroke] = []

        # 1. Three layered rolling ocean wave ribbons (deep blue -> bright aqua -> seafoam crest)
        segs = 22
        for layer, (y_base, amp, freq, spd, wcol) in enumerate((
            (-0.68, 0.08, 3.6, 2.2, deep_blue),
            (-0.46, 0.10, 2.8, -1.8, aqua),
            (-0.24, 0.07, 4.2, 2.6, seafoam),
        )):
            pts = []
            for i in range(segs + 1):
                x = -0.92 + (1.84 * i / segs)
                y = y_base + (amp + 0.06 * audio) * math.sin(x * freq + t * spd + layer * 1.3)
                pts.append((x, y))
            strokes.append(_poly_stroke(pts, wcol))

        # 2. Two staggered falling water teardrops -> expanding concentric oval ripple rings!
        drop_spots = [(-0.34, 0.0), (0.36, 0.5)]
        surface_y = -0.18
        for dx, ph_off in drop_spots:
            cyc = (t * 0.42 + ph_off) % 1.0
            if cyc < 0.38:
                # Falling glistening teardrop accelerating down to water surface
                u = cyc / 0.38
                dy = 0.84 - (u * u) * (0.84 - surface_y)
                dr = 0.065
                drop = [
                    (dx, dy + dr * 1.55),
                    (dx + dr * 0.72, dy + dr * 0.15),
                    (dx + dr * 0.52, dy - dr * 0.55),
                    (dx, dy - dr * 0.78),
                    (dx - dr * 0.52, dy - dr * 0.55),
                    (dx - dr * 0.72, dy + dr * 0.15),
                    (dx, dy + dr * 1.55),
                ]
                strokes.append(_poly_stroke(drop, pearl))
            else:
                # Splash crown pop right at impact + 2 expanding 3D-perspective ripple ovals!
                ru = (cyc - 0.38) / 0.62  # 0..1
                if ru < 0.25:
                    # Delicate upward water crown droplet splash
                    cu = ru / 0.25
                    ch = 0.16 * math.sin(cu * math.pi)
                    strokes.append(_poly_stroke([
                        (dx - 0.10 * cu, surface_y + ch * 0.7),
                        (dx - 0.04 * cu, surface_y + 0.01),
                        (dx, surface_y + ch * 1.15),
                        (dx + 0.04 * cu, surface_y + 0.01),
                        (dx + 0.10 * cu, surface_y + ch * 0.7),
                    ], pearl))
                for ring_i, (delay, rcol) in enumerate(((0.0, seafoam), (0.22, aqua))):
                    lu = ru - delay
                    if 0.02 < lu < 0.95:
                        rx = 0.06 + lu * 0.42
                        ry = rx * 0.34  # flat oval perspective on water surface
                        oval = [
                            (max(-0.92, min(0.92, dx + rx * math.cos(2.0 * math.pi * k / 16.0))),
                             surface_y + ry * math.sin(2.0 * math.pi * k / 16.0))
                            for k in range(17)
                        ]
                        strokes.append(_poly_stroke(oval, rcol))

        # 3. Graceful leaping dolphin arcing playfully out of the waves every few seconds!
        d_cyc = (t * 0.22) % 1.0
        if d_cyc < 0.55:
            du = d_cyc / 0.55  # 0..1 across graceful arc
            arc = 4.0 * du * (1.0 - du)
            px = -0.58 + du * 1.16
            py = surface_y - 0.04 + 0.54 * arc
            ang = 0.78 * (1.0 - 2.0 * du)
            dsc = 0.26

            def dxf(x: float, y: float) -> Tuple[float, float]:
                rx, ry = _rot(x * dsc, y * dsc, ang)
                return max(-0.92, min(0.92, px + rx)), max(-0.92, min(0.92, py + ry))

            dolphin = [
                (-0.70, 0.10), (-0.52, 0.00), (-0.70, -0.14),  # fluke tail
                (-0.44, -0.04), (-0.10, -0.10), (0.34, -0.06),
                (0.68, -0.02), (0.52, 0.06), (0.34, 0.16),     # snout & curved forehead
                (0.08, 0.22), (0.00, 0.38), (-0.12, 0.20),     # iconic dorsal fin!
                (-0.44, 0.06), (-0.70, 0.10),
            ]
            # Clip cleanly above water surface so dolphin dives gracefully in & out!
            seg: List[Tuple[float, float]] = []
            for x, y in dolphin:
                wx, wy = dxf(x, y)
                if wy >= surface_y - 0.06:
                    seg.append((wx, wy))
                else:
                    if len(seg) >= 2:
                        strokes.append(_poly_stroke(seg, col(125, 225, 255)))
                    seg = []
            if len(seg) >= 2:
                strokes.append(_poly_stroke(seg, col(125, 225, 255)))

        return strokes

    if scene_id == "outrun":
        # Classic 1980s Outrun / Synthwave: sliced sunset sun, rushing 3D neon perspective grid & wireframe peaks!
        sun_top = col(255, 225, 40)    # hot retro yellow-gold
        sun_mid = col(255, 110, 30)    # neon sunset orange
        sun_bot = col(255, 20, 175)    # electric hot magenta
        grid_mag = col(255, 25, 220)   # synthwave magenta perspective grid
        grid_cyn = col(0, 240, 255)    # electric cyan horizon & wireframe peaks
        peak_purp = col(175, 45, 255)  # twilight violet mountain ridge

        hy = -0.02  # crisp horizon line
        strokes: List[Stroke] = []

        # 1. Giant Retro Sliced Outrun Sun sitting on the horizon!
        sun_r = 0.44 * (1.0 + 0.06 * audio)
        sun_cy = hy + 0.24
        # Upper sun dome (smooth half-circle arc fading gold -> orange -> magenta)
        dome: Stroke = []
        segs = 20
        for i in range(segs + 1):
            a = math.pi * (i / float(segs))  # 0 (right) -> pi (left)
            sx = sun_r * math.cos(a)
            sy = sun_cy + sun_r * math.sin(a)
            # Vertical gradient along dome
            frac = max(0.0, min(1.0, (sy - sun_cy) / max(1e-5, sun_r)))
            cr = int(sun_mid[0] + (sun_top[0] - sun_mid[0]) * frac)
            cg = int(sun_mid[1] + (sun_top[1] - sun_mid[1]) * frac)
            cb = int(sun_mid[2] + (sun_top[2] - sun_mid[2]) * frac)
            dome.append((sx, sy, cr, cg, cb))
        strokes.append(dome)

        # Classic Outrun horizontal scanline slices across the lower half of the sun!
        for k, (dy_frac, scol) in enumerate((
            (0.00, sun_mid),
            (-0.18, col(255, 65, 90)),
            (-0.36, sun_bot),
            (-0.52, sun_bot),
        )):
            ly = sun_cy + dy_frac * sun_r
            if ly < hy:
                continue
            rem = max(0.0, sun_r * sun_r - (ly - sun_cy) ** 2)
            half_w = math.sqrt(rem)
            if half_w > 0.04:
                strokes.append(line_stroke(-half_w, ly, half_w, ly, scol[0], scol[1], scol[2]))

        # 2. Low-poly Wireframe Synthwave Mountain Silhouettes flanking the sun!
        mtn_l = [(-0.92, hy), (-0.72, hy + 0.26), (-0.56, hy + 0.14), (-0.42, hy + 0.30), (-0.28, hy)]
        mtn_r = [(0.28, hy), (0.46, hy + 0.28), (0.62, hy + 0.12), (0.76, hy + 0.24), (0.92, hy)]
        strokes.append(_poly_stroke(mtn_l, grid_cyn))
        strokes.append(_poly_stroke(mtn_r, grid_cyn))
        # Glowing horizon baseline
        strokes.append(line_stroke(-0.92, hy, 0.92, hy, peak_purp[0], peak_purp[1], peak_purp[2]))

        # 3. Rushing 3D Perspective Outrun Grid (vanishing point at (0, hy))!
        # Subtle steering bank sway as if cruising down the midnight highway
        steer = 0.08 * math.sin(t * 0.75)
        vp_x = steer
        bottom_y = -0.88

        # 7 perspective longitudinal rails fanning out from horizon to bottom
        for x_bot in (-0.90, -0.60, -0.30, 0.00, 0.30, 0.60, 0.90):
            x_top = vp_x + (x_bot - vp_x) * 0.18
            rc = grid_cyn if abs(x_bot) < 0.05 else grid_mag
            strokes.append(line_stroke(x_top, hy, x_bot, bottom_y, rc[0], rc[1], rc[2]))

        # 5 accelerating horizontal grid lines zooming smoothly toward the viewer (true 1/z perspective!)
        num_h = 5
        for i in range(num_h):
            # Exponential perspective spacing: bunches tightly near horizon, speeds up as it approaches bottom
            u = (t * 0.85 + i / float(num_h)) % 1.0
            depth = u ** 2.15
            gy = hy - depth * (hy - bottom_y)
            # Match width to outer rails
            half_w = 0.18 * 0.90 + (0.90 - 0.18 * 0.90) * depth
            xc = vp_x * (1.0 - depth)
            strokes.append(line_stroke(
                max(-0.92, xc - half_w), gy,
                min(0.92, xc + half_w), gy,
                grid_mag[0], grid_mag[1], grid_mag[2],
            ))

        return strokes

    if scene_id == "star_wars":
        # Homage to Atari's 1983 Star Wars Color XY Vector Arcade Cabinet (MAME classic!):
        # Stage 0: 3D Wireframe TIE Fighter Dogfight + Quad X-Wing Lasers + Vector Explosion
        # Stage 1: Iconic 3D Perspective Death Star Trench Run + Catwalk Barriers
        # Stage 2: Wireframe Death Star + Proton Torpedo + Expanding Vector Shockwave!
        sw_grn = col(40, 255, 70)      # X-Wing targeting HUD green
        sw_cyn = col(30, 235, 255)     # TIE Fighter & Death Star wireframe cyan
        sw_yel = col(255, 225, 35)     # Death Star trench classic Atari yellow
        sw_red = col(255, 25, 35)      # X-Wing quad laser bolts & alerts
        sw_wht = col(250, 252, 255)    # bright vector sparks & starfield

        stage = int(t / 6.5) % 3
        st = t % 6.5
        strokes: List[Stroke] = []

        def proj(x: float, y: float, z: float) -> Tuple[float, float]:
            zz = max(0.35, z)
            return max(-0.94, min(0.94, x / zz)), max(-0.94, min(0.94, y / zz))

        if stage == 0:
            # --- STAGE 1: 3D WIREFRAME TIE FIGHTER DOGFIGHT ---
            # 1. Classic X-Wing cockpit targeting reticle tracking the TIE Fighter
            u = st / 6.5  # 0..1
            hit = u > 0.78
            tx = 0.42 * math.sin(st * 1.45)
            ty = 0.24 * math.cos(st * 1.9)
            tz = max(0.95, 2.8 - u * 1.85)

            # Target crosshair smoothly tracks TIE position
            cx, cy = proj(tx, ty, tz)
            cr = 0.14
            hud_c = sw_red if (0.58 < u < 0.78) else sw_grn
            strokes.append(_poly_stroke([
                (cx - cr, cy - cr * 0.4), (cx - cr, cy - cr), (cx - cr * 0.4, cy - cr),
            ], hud_c))
            strokes.append(_poly_stroke([
                (cx + cr * 0.4, cy + cr), (cx + cr, cy + cr), (cx + cr, cy + cr * 0.4),
            ], hud_c))
            strokes.append(line_stroke(cx - 0.05, cy, cx + 0.05, cy, hud_c[0], hud_c[1], hud_c[2]))
            strokes.append(line_stroke(cx, cy - 0.05, cx, cy + 0.05, hud_c[0], hud_c[1], hud_c[2]))

            if not hit:
                # True 3D wireframe TIE Fighter (twin hexagonal wings + central cockpit + strut!)
                yaw = 0.45 * math.sin(st * 1.8)
                roll = 0.28 * math.cos(st * 1.3)
                cyaw, syaw = math.cos(yaw), math.sin(yaw)
                croll, sroll = math.cos(roll), math.sin(roll)

                def tie_pt(lx: float, ly: float, lz: float) -> Tuple[float, float]:
                    # Roll then yaw, then translate to (tx, ty, tz) and perspective-project!
                    x1 = lx * croll - ly * sroll
                    y1 = lx * sroll + ly * croll
                    x2 = x1 * cyaw + lz * syaw
                    z2 = -x1 * syaw + lz * cyaw
                    return proj(tx + x2, ty + y1, tz + z2)

                # Twin hexagonal TIE solar panels (left & right at x = ±0.46)
                for side in (-0.46, 0.46):
                    wing = [
                        tie_pt(side,  0.34,  0.22),
                        tie_pt(side,  0.00,  0.38),
                        tie_pt(side, -0.34,  0.22),
                        tie_pt(side, -0.34, -0.22),
                        tie_pt(side,  0.00, -0.38),
                        tie_pt(side,  0.34, -0.22),
                        tie_pt(side,  0.34,  0.22),
                    ]
                    strokes.append(_poly_stroke(wing, sw_cyn))
                # Wing connecting strut + octagonal cockpit pod
                strokes.append(_poly_stroke([tie_pt(-0.46, 0.0, 0.0), tie_pt(0.46, 0.0, 0.0)], sw_wht))
                pod = [tie_pt(0.14 * math.cos(a), 0.14 * math.sin(a), 0.0)
                       for a in [2.0 * math.pi * k / 8.0 for k in range(9)]]
                strokes.append(_poly_stroke(pod, sw_wht))

                # Quad X-Wing laser bolts converging from all 4 cockpit corners on firing beats!
                fire_cyc = (st * 2.4) % 1.0
                if fire_cyc < 0.45 and u > 0.25:
                    fu = fire_cyc / 0.45
                    for ox, oy in ((-0.90, -0.78), (0.90, -0.78), (-0.90, 0.72), (0.90, 0.72)):
                        p0x = ox + (cx - ox) * (fu * 0.72)
                        p0y = oy + (cy - oy) * (fu * 0.72)
                        p1x = ox + (cx - ox) * min(1.0, fu * 0.72 + 0.24)
                        p1y = oy + (cy - oy) * min(1.0, fu * 0.72 + 0.24)
                        strokes.append(line_stroke(p0x, p0y, p1x, p1y, sw_red[0], sw_red[1], sw_red[2]))
            else:
                # Classic Atari vector explosion starburst!
                eu = (u - 0.78) / 0.22
                for k in range(8):
                    a = k * (math.pi / 4.0) + 0.2
                    r0 = 0.06 + eu * 0.28
                    r1 = r0 + 0.18 * (1.0 - eu * 0.5)
                    ec = sw_yel if k % 2 == 0 else sw_red
                    strokes.append(line_stroke(
                        cx + r0 * math.cos(a), cy + r0 * math.sin(a),
                        cx + r1 * math.cos(a), cy + r1 * math.sin(a),
                        ec[0], ec[1], ec[2],
                    ))
            return strokes

        if stage == 1:
            # --- STAGE 2: ICONIC DEATH STAR TRENCH RUN (3D PERSPECTIVE WIREFRAME!) ---
            # Gentle X-Wing weaving inside the trench
            bank_x = 0.22 * math.sin(st * 1.3)
            bank_y = -0.06 + 0.14 * math.cos(st * 1.1)
            vp_x, vp_y = -bank_x * 0.35, 0.08 - bank_y * 0.35

            # 4 long perspective trench corner rails (top-left, top-right, bottom-left, bottom-right)
            trench_corners = [(-0.88, 0.72), (0.88, 0.72), (0.88, -0.82), (-0.88, -0.82)]
            for bx, by in trench_corners:
                tx0 = vp_x + (bx - vp_x) * 0.14
                ty0 = vp_y + (by - vp_y) * 0.14
                strokes.append(line_stroke(tx0, ty0, bx, by, sw_yel[0], sw_yel[1], sw_yel[2]))

            # 3 rushing U-shaped trench wall ribs zooming rapidly toward the viewer!
            for i in range(3):
                u = (st * 0.95 + i / 3.0) % 1.0
                d = 0.14 + (u ** 2.2) * 0.86
                pts = [(vp_x + (bx - vp_x) * d, vp_y + (by - vp_y) * d) for bx, by in trench_corners]
                # Draw left wall -> floor -> right wall (open top sky of the Death Star trench!)
                strokes.append(_poly_stroke([pts[0], pts[3], pts[2], pts[1]], sw_yel))
                # Overhead laser catwalk barrier zooming across the trench on every 2nd rib!
                if i == 0:
                    bar_y = pts[0][1] * 0.55 + pts[3][1] * 0.45
                    strokes.append(line_stroke(pts[0][0], bar_y, pts[1][0], bar_y, sw_red[0], sw_red[1], sw_red[2]))

            # Glowing Exhaust Port target square straight ahead at vanishing point!
            er = 0.065 * (1.0 + 0.2 * abs(math.sin(st * 9.0)))
            strokes.append(_poly_stroke([
                (vp_x - er, vp_y - er), (vp_x + er, vp_y - er),
                (vp_x + er, vp_y + er), (vp_x - er, vp_y + er), (vp_x - er, vp_y - er),
            ], sw_grn))

            # Quad X-Wing laser blasts firing down the trench!
            f = (st * 2.8) % 1.0
            if f < 0.5:
                fu = f / 0.5
                for ox, oy in ((-0.86, -0.78), (0.86, -0.78)):
                    strokes.append(line_stroke(
                        ox + (vp_x - ox) * (fu * 0.65), oy + (vp_y - oy) * (fu * 0.65),
                        ox + (vp_x - ox) * min(1.0, fu * 0.65 + 0.26), oy + (vp_y - oy) * min(1.0, fu * 0.65 + 0.26),
                        sw_red[0], sw_red[1], sw_red[2],
                    ))
            return strokes

        # --- STAGE 3: WIREFRAME DEATH STAR -> PROTON TORPEDO -> VECTOR EXPLOSION! ---
        u = st / 6.5
        if u < 0.65:
            # Iconic rotating wireframe Death Star (outer sphere + equatorial trench + superlaser dish!)
            rad = 0.54 * (1.0 + 0.05 * audio)
            strokes.append(circle_stroke(0.0, 0.0, rad, sw_cyn[0], sw_cyn[1], sw_cyn[2], segments=24))
            # Equatorial trench double line
            strokes.append(line_stroke(-rad, 0.03, rad, 0.03, sw_yel[0], sw_yel[1], sw_yel[2]))
            strokes.append(line_stroke(-rad, -0.03, rad, -0.03, sw_yel[0], sw_yel[1], sw_yel[2]))
            # Rotating meridian latitude arc
            mer_w = rad * math.sin(st * 1.1)
            mer = [(mer_w * math.cos(a), rad * math.sin(a))
                   for a in [-math.pi / 2.0 + math.pi * k / 12.0 for k in range(13)]]
            strokes.append(_poly_stroke(mer, sw_cyn))
            # Iconic concave superlaser dish in upper-right quadrant!
            dx = 0.22 * math.cos(st * 0.6) + 0.08
            dy = 0.24
            strokes.append(circle_stroke(dx, dy, 0.14, sw_grn[0], sw_grn[1], sw_grn[2], segments=12))
            strokes.append(line_stroke(dx - 0.08, dy, dx + 0.08, dy, sw_grn[0], sw_grn[1], sw_grn[2]))
            # Incoming proton torpedo streak curving into the center!
            if u > 0.35:
                tu = (u - 0.35) / 0.30
                px = -0.85 * (1.0 - tu)
                py = -0.55 * (1.0 - tu) ** 1.4
                strokes.append(circle_stroke(px, py, 0.045, sw_red[0], sw_red[1], sw_red[2], segments=6))
        else:
            # MASSIVE ATARI VECTOR DEATH STAR EXPLOSION + EXPANDING SHOCKWAVE RING!
            eu = (u - 0.65) / 0.35
            # Tilted expanding shockwave ring (classic Praxis / Death Star ring!)
            ring_r = 0.12 + eu * 0.82
            ring = [(ring_r * math.cos(a), ring_r * 0.36 * math.sin(a))
                    for a in [2.0 * math.pi * k / 20.0 for k in range(21)]]
            strokes.append(_poly_stroke(ring, sw_wht if eu < 0.35 else sw_yel))
            # 10 flying wireframe shrapnel streaks exploding outward!
            for k in range(10):
                a = k * (2.0 * math.pi / 10.0) + eu * 0.2
                r0 = 0.05 + eu * 0.45
                r1 = min(0.92, r0 + 0.22)
                sc = sw_red if k % 2 == 0 else sw_cyn
                strokes.append(line_stroke(
                    r0 * math.cos(a), r0 * math.sin(a),
                    r1 * math.cos(a), r1 * math.sin(a),
                    sc[0], sc[1], sc[2],
                ))
        return strokes

    if scene_id == "chocolate":
        # Swiss Chocolate Bar in red wrapper with Swiss cross, unwrapped cocoa squares, and a snapping/floating piece!
        cocoa = col(235, 125, 35)      # rich warm chocolate amber-brown
        gold_foil = col(255, 220, 75)  # shiny crinkled gold foil peek
        wrap_red = col(255, 20, 30)    # iconic Swiss red chocolate wrapper
        swiss_wht = col(250, 250, 255) # crisp Swiss cross + sparkle
        sweet_pnk = col(255, 135, 205) # happy love-heart for chocolate!

        strokes: List[Stroke] = []
        tilt = 0.16 * math.sin(t * 1.6)
        bob = 0.04 * math.sin(t * 2.4) + 0.04 * audio
        sc = 0.72

        def xf(px: float, py: float) -> Tuple[float, float]:
            rx, ry = _rot(px * sc, py * sc, tilt)
            return max(-0.92, min(0.92, rx)), max(-0.92, min(0.92, ry + bob))

        # Cycle: 0..0.45 whole bar -> 0.45..0.85 top-right chocolate piece snaps off & floats away! -> 0.85..1.0 resets
        cyc = (t * 0.28) % 1.0
        snapped = cyc >= 0.42
        snap_u = max(0.0, min(1.0, (cyc - 0.42) / 0.46))

        # 1. Red Swiss wrapper covering the lower half (y = -0.78 .. -0.02)
        wrapper = [(-0.46, -0.78), (0.46, -0.78), (0.46, -0.02), (-0.46, -0.02), (-0.46, -0.78)]
        strokes.append(_poly_stroke([xf(x, y) for x, y in wrapper], wrap_red))

        # Crisp Swiss Cross '+' centered on the red wrapper!
        cx_c, cy_c, cs, cw = 0.0, -0.40, 0.16, 0.055
        cross = [
            (cx_c - cw, cy_c + cs), (cx_c + cw, cy_c + cs), (cx_c + cw, cy_c + cw),
            (cx_c + cs, cy_c + cw), (cx_c + cs, cy_c - cw), (cx_c + cw, cy_c - cw),
            (cx_c + cw, cy_c - cs), (cx_c - cw, cy_c - cs), (cx_c - cw, cy_c - cw),
            (cx_c - cs, cy_c - cw), (cx_c - cs, cy_c + cw), (cx_c - cw, cy_c + cw),
            (cx_c - cw, cy_c + cs),
        ]
        strokes.append(_poly_stroke([xf(x, y) for x, y in cross], swiss_wht))

        # Zig-zag shiny gold inner foil tear edge peeking out of wrapper!
        foil = [(-0.46, -0.02), (-0.30, 0.07), (-0.12, -0.01), (0.08, 0.08), (0.28, -0.01), (0.46, 0.06)]
        strokes.append(_poly_stroke([xf(x, y) for x, y in foil], gold_foil))

        # 2. Unwrapped Chocolate Squares (3 columns x 2 rows: y = 0.06..0.72, x = -0.42..+0.42)
        cols_x = [(-0.42, -0.14), (-0.14, 0.14), (0.14, 0.42)]
        rows_y = [(0.06, 0.39), (0.39, 0.72)]

        # Main bar outline (skips top-right square when snapped off!)
        if not snapped:
            bar_top = [(-0.42, 0.06), (-0.42, 0.72), (0.42, 0.72), (0.42, 0.06)]
        else:
            bar_top = [(-0.42, 0.06), (-0.42, 0.72), (0.14, 0.72), (0.14, 0.39), (0.42, 0.39), (0.42, 0.06)]
        strokes.append(_poly_stroke([xf(x, y) for x, y in bar_top], cocoa))

        # Chocolate grid divider lines (vertical & horizontal grooves)
        strokes.append(_poly_stroke([xf(-0.14, 0.06), xf(-0.14, 0.72)], cocoa))
        strokes.append(_poly_stroke([xf(0.14, 0.06), xf(0.14, 0.39 if snapped else 0.72)], cocoa))
        strokes.append(_poly_stroke([xf(-0.42, 0.39), xf(0.42, 0.39)], cocoa))

        # 3. Snapping / Floating Top-Right Chocolate Piece + Crumbs & Yummy Heart!
        if snapped:
            # Piece lifts up-right, tilts playfully, and gets a happy little sparkle!
            dx = 0.34 * snap_u
            dy = 0.28 * math.sin(snap_u * math.pi * 0.85) + 0.06 * snap_u
            p_rot = 0.55 * snap_u
            pcx, pcy = 0.28, 0.555
            piece_local = [(-0.14, -0.165), (0.14, -0.165), (0.14, 0.165), (-0.14, 0.165), (-0.14, -0.165)]
            piece_pts = []
            for lx, ly in piece_local:
                rx, ry = _rot(lx, ly, p_rot)
                piece_pts.append(xf(pcx + dx + rx, pcy + dy + ry))
            strokes.append(_poly_stroke(piece_pts, gold_foil if int(t * 6) % 2 == 0 else cocoa))

            # Cute floating heart next to the snapped chocolate piece!
            hx, hy = xf(-0.72, 0.52 + 0.08 * math.sin(t * 4.0))
            hsz = 0.12 * (0.85 + 0.15 * math.sin(t * 5.0))
            h_pts = []
            for i in range(13):
                u = (2.0 * math.pi * i) / 12.0
                px = (16.0 * (math.sin(u) ** 3)) / 17.0
                py = (13.0 * math.cos(u) - 5.0 * math.cos(2.0 * u) - 2.0 * math.cos(3.0 * u) - math.cos(4.0 * u)) / 17.0
                h_pts.append((hx + px * hsz, hy + py * hsz))
            strokes.append(_poly_stroke(h_pts, sweet_pnk))
        else:
            # Shimmering glint sparkles on the chocolate bar before snap!
            sx, sy = xf(0.58, 0.62)
            sr = 0.06 * (0.6 + 0.4 * abs(math.sin(t * 5.0)))
            strokes.append(line_stroke(sx - sr, sy, sx + sr, sy, swiss_wht[0], swiss_wht[1], swiss_wht[2]))
            strokes.append(line_stroke(sx, sy - sr, sx, sy + sr, swiss_wht[0], swiss_wht[1], swiss_wht[2]))

        return strokes

    if scene_id == "squirrel_sun":
        # Cute squirrel sitting on a branch with a big fluffy curved tail, calling out with sound waves to the sun!
        sq_orange = col(255, 115, 25)   # classic red-brown autumn squirrel
        sq_tail = col(255, 155, 55)     # fluffy lighter orange tail highlight
        branch_grn = col(50, 235, 95)   # mossy forest branch
        sun_gold = col(255, 225, 35)    # radiant golden sun
        sun_ray = col(255, 165, 25)     # warm glowing sunbeams
        wave_cyn = col(145, 245, 255)   # cheerful calling sound-wave arcs!

        strokes: List[Stroke] = []

        # Forest branch on bottom-left
        strokes.append(_poly_stroke([(-0.92, -0.62), (-0.15, -0.58), (0.12, -0.64)], branch_grn))
        # Cute little leaf on the branch tip
        strokes.append(_poly_stroke([(0.04, -0.62), (0.14, -0.54), (0.20, -0.62), (0.04, -0.62)], branch_grn))

        # --- 1. CUTE SQUIRREL SITTING UPRIGHT LOOKING UP AT THE SUN ---
        call_cyc = (t * 0.65) % 1.0
        calling = call_cyc < 0.55
        bob = 0.025 * math.sin(t * 4.0) + 0.03 * audio
        sx, sy = -0.44, -0.58 + bob
        sc = 0.54

        def xf(px: float, py: float) -> Tuple[float, float]:
            return max(-0.94, min(0.94, sx + px * sc)), max(-0.94, min(0.94, sy + py * sc))

        # Iconic HUGE fluffy S-curved squirrel tail arching high behind its back!
        tail_wag = 0.06 * math.sin(t * 4.5)
        tail = [
            (-0.14, 0.14), (-0.42, 0.24), (-0.58, 0.52),
            (-0.52 + tail_wag, 0.86), (-0.28 + tail_wag, 0.98),
            (-0.14 + tail_wag, 0.82), (-0.30, 0.66), (-0.26, 0.42), (-0.12, 0.28),
        ]
        strokes.append(_poly_stroke([xf(x, y) for x, y in tail], sq_tail))

        # Plump sitting squirrel body, back, head tilted UP-RIGHT toward the sun + tufted ear!
        mouth_open = 0.09 * abs(math.sin(t * 9.0)) if calling else 0.01
        body = [
            (-0.14, 0.00), (-0.16, 0.28), (-0.08, 0.56),
            (-0.16, 0.72), (-0.06, 0.86), (0.02, 0.72),     # perked tufted ear!
            (0.18, 0.76), (0.34, 0.70),                     # nose tilted up toward sun!
            (0.24, 0.60), (0.32, 0.56 - mouth_open),        # calling open mouth!
            (0.18, 0.50), (0.20, 0.34),
            (0.22, 0.12), (0.18, 0.00), (-0.14, 0.00),
        ]
        strokes.append(_poly_stroke([xf(x, y) for x, y in body], sq_orange))

        # Cute raised front paws reaching / cupping toward the sun!
        paw_lift = 0.08 * abs(math.sin(t * 6.0)) if calling else 0.0
        strokes.append(_poly_stroke([xf(0.14, 0.38), xf(0.34, 0.46 + paw_lift), xf(0.40, 0.54 + paw_lift)], sq_orange))

        # --- 2. EXPANDING SOUND-WAVE CALL ARCS TRAVELING FROM SQUIRREL TO SUN! ---
        for w_idx in range(3):
            wu = (t * 0.75 + w_idx / 3.0) % 1.0
            # Travel along the diagonal from squirrel's snout (-0.26, -0.22) toward sun (0.48, 0.46)
            wx = -0.22 + wu * 0.52
            wy = -0.18 + wu * 0.46
            wr = 0.07 + wu * 0.14
            # Curved sound-wave arc facing upper-right (+40 deg)
            arc_pts = [
                (wx + wr * math.cos(a), wy + wr * math.sin(a))
                for a in [0.10 + (1.35 * k / 6.0) for k in range(7)]
            ]
            strokes.append(_poly_stroke(arc_pts, wave_cyn))

        # --- 3. RADIANT SMILING SUN IN UPPER RIGHT (pulses brightly when called!) ---
        sun_x, sun_y = 0.52, 0.48
        sun_r = 0.20 * (1.0 + 0.08 * math.sin(t * 3.5) + 0.12 * audio)
        strokes.append(circle_stroke(sun_x, sun_y, sun_r, sun_gold[0], sun_gold[1], sun_gold[2], segments=16))
        # Cute little happy sun smile!
        smile = [(sun_x + 0.09 * math.cos(a), sun_y - 0.02 + 0.09 * math.sin(a))
                 for a in [-2.6 + (2.0 * k / 6.0) for k in range(7)]]
        strokes.append(_poly_stroke(smile, sun_ray))

        # 8 rotating pulsing sunbeams!
        for k in range(8):
            a = t * 0.55 + k * (math.pi / 4.0)
            r0 = sun_r + 0.05
            r1 = sun_r + (0.18 if k % 2 == 0 else 0.12) + 0.04 * math.sin(t * 5.0 + k)
            strokes.append(line_stroke(
                max(-0.92, min(0.92, sun_x + r0 * math.cos(a))),
                max(-0.92, min(0.92, sun_y + r0 * math.sin(a))),
                max(-0.92, min(0.92, sun_x + r1 * math.cos(a))),
                max(-0.92, min(0.92, sun_y + r1 * math.sin(a))),
                sun_ray[0], sun_ray[1], sun_ray[2],
            ))

        return strokes

    if scene_id == "nonexistent_world":
        # Psychedelic visualization of a non-existent, impossible dreamworld:
        # Morphing 4D sacred-geometry hyper-portal + inverted floating gravity-defying horizons + cosmic orbs!
        def psych_col(hue_val: float) -> Tuple[int, int, int]:
            h = hue_val % 1.0
            r_raw = max(0.0, min(1.0, abs(h * 6.0 - 3.0) - 1.0)) * 255.0
            g_raw = max(0.0, min(1.0, 2.0 - abs(h * 6.0 - 2.0))) * 255.0
            b_raw = max(0.0, min(1.0, 2.0 - abs(h * 6.0 - 4.0))) * 255.0
            return col(r_raw, g_raw, b_raw)

        strokes: List[Stroke] = []
        pulse = 1.0 + 0.16 * audio

        # 1. Morphing 4D Hyper-Portal / Impossible Spirograph Mandala in the center
        # Smoothly morphs petal symmetry & phase so geometry feels non-Euclidean!
        k_sym = 3.0 + 2.0 * (0.5 + 0.5 * math.sin(t * 0.28))  # smoothly warps between 3, 4, 5-fold symmetry!
        segs = 54
        portal: Stroke = []
        base_r = 0.44 * pulse
        for i in range(segs + 1):
            u = (2.0 * math.pi * i) / segs
            r = base_r * (0.62 + 0.38 * math.sin(k_sym * u + t * 1.4) * math.cos(2.0 * u - t * 0.8))
            # Gentle 3D-like twist projection
            ang = u + t * 0.45 + 0.22 * math.sin(3.0 * u - t * 1.1)
            px = max(-0.92, min(0.92, r * math.cos(ang)))
            py = max(-0.92, min(0.92, r * math.sin(ang)))
            cr, cg, cb = psych_col(t * 0.22 + i / float(segs) * 1.4)
            portal.append((px, py, cr, cg, cb))
        strokes.append(portal)

        # Inner counter-rotating impossible eye / hyper-diamond core
        inner_r = 0.17 * (0.85 + 0.25 * math.sin(t * 2.6)) * pulse
        inner: Stroke = []
        for i in range(13):
            u = (2.0 * math.pi * i) / 12.0 - t * 1.3
            rad = inner_r * (1.0 + 0.35 * math.sin(3.0 * u + t * 2.0))
            cr, cg, cb = psych_col(t * 0.35 + 0.5 + i / 12.0)
            inner.append((rad * math.cos(u), rad * math.sin(u), cr, cg, cb))
        strokes.append(inner)

        # 2. Impossible Non-Euclidean Mirrored Horizons (bottom crystal terrain + upside-down sky-world!)
        h_segs = 18
        for side in (-1.0, 1.0):
            ridge: Stroke = []
            for i in range(h_segs + 1):
                x = -0.92 + (1.84 * i / h_segs)
                # Warped crystalline alien peaks breathing & drifting in opposite directions!
                w = (
                    0.11 * math.sin(x * 4.5 + side * t * 1.1)
                    + 0.08 * math.cos(x * 8.2 - side * t * 1.9)
                    + 0.05 * audio * math.sin(x * 12.0 + t * 5.0)
                )
                y = side * (0.74 - abs(w))
                cr, cg, cb = psych_col(t * 0.16 + (0.0 if side < 0 else 0.45) + i / float(h_segs) * 0.6)
                ridge.append((x, max(-0.92, min(0.92, y)), cr, cg, cb))
            strokes.append(ridge)

        # 3. Two Orbiting Impossible Moons / Glowing Alien Jellyfish-Orbs drifting between the worlds
        for m_idx in range(2):
            ma = t * (0.9 if m_idx == 0 else -0.75) + m_idx * math.pi
            mx = 0.68 * math.cos(ma)
            my = 0.34 * math.sin(ma * 2.0)  # figure-8 lemniscate orbit around the portal!
            mr = 0.085 * (0.85 + 0.25 * math.sin(t * 3.2 + m_idx * 2.0))
            mc = psych_col(t * 0.30 + m_idx * 0.5)
            strokes.append(circle_stroke(mx, my, mr, mc[0], mc[1], mc[2], segments=10))
            # Trailing ethereal tentacle/comet tail
            tail = [
                (max(-0.92, min(0.92, mx - k * 0.05 * math.cos(ma))),
                 max(-0.92, min(0.92, my - k * 0.04 + 0.03 * math.sin(t * 7.0 - k))),
                 mc[0], mc[1], mc[2])
                for k in range(5)
            ]
            strokes.append(tail)

        return strokes

    if scene_id == "eternal_warp":
        # Immersive 1st-person POV Shepard-Risset Eternal Acceleration Starfield & Impossible Wormhole!
        # Overlapping exponential 2^u depth octaves continuously accelerate & seamlessly hand off to the next octave
        # so your brain feels endless acceleration ("immer schneller!") that never resets and never maxes out!
        strokes: List[Stroke] = []

        # Gentle floating inside-the-cosmos camera drift & twist
        vp_x = 0.09 * math.sin(t * 0.7)
        vp_y = 0.07 * math.cos(t * 0.55)
        cam_roll = t * 0.35 + 0.15 * math.sin(t * 1.3)

        def warp_col(u: float, shift: float = 0.0) -> Tuple[int, int, int]:
            # Shepard bell envelope in brightness: smoothly fades in at center (u=0) and fades out at periphery (u=1)
            env = math.sin(max(0.0, min(1.0, u)) * math.pi) ** 0.75
            h = (0.52 + 0.42 * u + shift + t * 0.08) % 1.0  # cyan -> electric blue -> violet -> magenta -> white
            r_raw = max(0.0, min(1.0, abs(h * 6.0 - 3.0) - 1.0)) * 255.0
            g_raw = max(0.0, min(1.0, 2.0 - abs(h * 6.0 - 2.0))) * 255.0
            b_raw = max(0.0, min(1.0, 2.0 - abs(h * 6.0 - 4.0))) * 255.0
            # Pull bright core toward luminous hyperspace white at peak velocity
            w_mix = 0.38 * env
            r = (r_raw * (1.0 - w_mix) + 255.0 * w_mix) * max(0.25, env)
            g = (g_raw * (1.0 - w_mix) + 255.0 * w_mix) * max(0.25, env)
            b = (b_raw * (1.0 - w_mix) + 255.0 * w_mix) * max(0.25, env)
            return col(r, g, b)

        # 1. SHEPARD-RISSET ACCELERATING IMPOSSIBLE WORMHOLE RINGS (4 octave-spaced logarithmic rings!)
        # Because radius = r_min * (r_max / r_min)^u, equal steps in u feel like exponential acceleration outward,
        # while the seamless wrap u in [0..1) + brightness envelope makes acceleration feel infinite!
        num_rings = 4
        r_min, r_max = 0.045, 1.05
        ratio = r_max / r_min
        base_rate = 0.58 * (1.0 + 0.25 * audio)
        for ri in range(num_rings):
            u = (t * base_rate + ri / float(num_rings)) % 1.0
            rad = r_min * (ratio ** u)
            if rad > 0.94:
                continue
            # Impossible Escher-like twist: ring twists faster as it approaches you!
            twist = cam_roll + (u ** 1.6) * 2.1 * (1.0 if ri % 2 == 0 else -1.0)
            sides = 6  # crisp hexagonal wormhole gate
            rc = warp_col(u, shift=ri * 0.12)
            pts = []
            for k in range(sides + 1):
                a = twist + (2.0 * math.pi * k) / sides
                px = max(-0.94, min(0.94, vp_x + rad * math.cos(a)))
                py = max(-0.94, min(0.94, vp_y + rad * math.sin(a)))
                pts.append((px, py))
            strokes.append(_poly_stroke(pts, rc))

        # 2. IMMERSIVE 360° HYPERSPACE STARFIELD (14 accelerating radial warp-streaks flying past you!)
        # Stars start as tiny dots near center, stretch into screaming warp lines as they rush past the edges!
        num_stars = 14
        for si in range(num_stars):
            # Golden-angle distribution so stars fill all 360° organically without clumping
            ang = si * 2.399963 + cam_roll * 0.35
            # Two interleaved Shepard-Risset speed octaves (1x & 1.5x) for relentless rushing sensation!
            spd = (0.72 if si % 2 == 0 else 1.12) * (1.0 + 0.22 * audio)
            su = (t * spd + si * 0.173) % 1.0
            # Exponential radial zoom -> head accelerates faster than tail, stretching into a hyperspace streak!
            r_tail = 0.03 * (32.0 ** su)
            r_head = min(0.95, 0.03 * (32.0 ** min(1.0, su + 0.09 + 0.06 * su)))
            if r_tail >= 0.93:
                continue
            x0 = max(-0.94, min(0.94, vp_x + r_tail * math.cos(ang)))
            y0 = max(-0.94, min(0.94, vp_y + r_tail * math.sin(ang)))
            x1 = max(-0.94, min(0.94, vp_x + r_head * math.cos(ang)))
            y1 = max(-0.94, min(0.94, vp_y + r_head * math.sin(ang)))
            sc = warp_col(su, shift=0.25 * (si % 3))
            strokes.append(line_stroke(x0, y0, x1, y1, sc[0], sc[1], sc[2]))

        return strokes

    if scene_id == "eng_dead":
        # Cheeky hackerspace roast for programmers: "ENGINEERING IS DEAD" (3 cycling slides, ~4.5s each!)
        err_red = col(255, 20, 35)      # fatal error crimson
        warn_amb = col(255, 195, 25)    # warning amber
        term_grn = col(45, 255, 85)     # sarcastic terminal green
        glitch_mag = col(255, 30, 220)  # AI overlord neon magenta
        bone_wht = col(245, 248, 255)   # tombstone white

        slide = int(t / 4.5) % 3
        st = t % 4.5
        glitch = 0.03 * math.sin(t * 28.0) if (st > 3.9 or int(t * 5) % 7 == 0) else 0.0
        strokes: List[Stroke] = []

        if slide == 0:
            # Slide 1: "ENGINEERING / IS DEAD" + Tombstone with X_X dead eyes!
            strokes.extend(render_text_strokes("ENGINEERING", err_red, cx=glitch, cy=0.56, max_width=1.62, max_height=0.22))
            strokes.extend(render_text_strokes("IS DEAD", bone_wht, cx=-glitch, cy=0.24, max_width=1.22, max_height=0.24))

            # Classic arched tombstone at the bottom with 'X  X' dead eyes & flatline mouth!
            tomb = [
                (-0.34, -0.78), (-0.34, -0.26), (-0.24, -0.10), (0.00, -0.04),
                (0.24, -0.10), (0.34, -0.26), (0.34, -0.78), (-0.42, -0.78), (0.42, -0.78),
            ]
            strokes.append(_poly_stroke(tomb, bone_wht))
            # X_X eyes on tombstone
            for ex in (-0.13, 0.13):
                ey = -0.34
                strokes.append(line_stroke(ex - 0.06, ey - 0.06, ex + 0.06, ey + 0.06, err_red[0], err_red[1], err_red[2]))
                strokes.append(line_stroke(ex - 0.06, ey + 0.06, ex + 0.06, ey - 0.06, err_red[0], err_red[1], err_red[2]))
            # Flatline mouth / ECG blip!
            strokes.append(_poly_stroke([(-0.16, -0.56), (0.16, -0.56)], err_red))
            return strokes

        if slide == 1:
            # Slide 2: "RIP CODERS" + Cracking / Breaking Gear splitting apart in half!
            strokes.extend(render_text_strokes("RIP CODERS", warn_amb, cx=glitch, cy=0.54, max_width=1.52, max_height=0.26))

            # Gear splitting apart dramatically along a jagged crack!
            split = min(0.22, 0.24 * (st / 3.5))
            # Left cracked half of gear
            l_pts = []
            for k in range(5):
                a = math.pi * 0.55 + (math.pi * 0.90 * k / 4.0)
                r = 0.36 if k % 2 == 0 else 0.26
                l_pts.append((-split + r * math.cos(a), -0.26 + r * math.sin(a)))
            l_pts.extend([(-split + 0.05, -0.44), (-split - 0.04, -0.26), (-split + 0.05, -0.08), l_pts[0]])
            strokes.append(_poly_stroke(l_pts, err_red))

            # Right cracked half of gear tilting & falling away!
            r_pts = []
            for k in range(5):
                a = -math.pi * 0.45 + (math.pi * 0.90 * k / 4.0)
                r = 0.36 if k % 2 == 0 else 0.26
                rx, ry = _rot(r * math.cos(a), r * math.sin(a), -split * 1.4)
                r_pts.append((split + rx, -0.26 - split * 0.4 + ry))
            r_pts.extend([(split - 0.05, -0.08 - split * 0.4), (split + 0.04, -0.26 - split * 0.4), (split - 0.05, -0.44 - split * 0.4), r_pts[0]])
            strokes.append(_poly_stroke(r_pts, warn_amb))
            return strokes

        # Slide 3: "JUST PROMPT / LOL" + Smug laughing AI-overlord face!
        strokes.extend(render_text_strokes("JUST PROMPT", term_grn, cx=glitch, cy=0.56, max_width=1.60, max_height=0.23))
        strokes.extend(render_text_strokes("LOL!", glitch_mag, cx=-glitch, cy=0.22, max_width=0.95, max_height=0.24))

        # Smug laughing neon face shaking with laughter!
        laugh = 0.04 * abs(math.sin(t * 14.0))
        strokes.append(circle_stroke(0.0, -0.40 + laugh, 0.30, glitch_mag[0], glitch_mag[1], glitch_mag[2], segments=16))
        # ^ ^ laughing eyes!
        for ex in (-0.11, 0.11):
            ey = -0.32 + laugh
            strokes.append(_poly_stroke([(ex - 0.06, ey - 0.02), (ex, ey + 0.05), (ex + 0.06, ey - 0.02)], term_grn))
        # Big smug open laughing grin!
        grin = [(-0.16, -0.44 + laugh), (0.16, -0.44 + laugh), (0.10, -0.58 + laugh), (-0.10, -0.58 + laugh), (-0.16, -0.44 + laugh)]
        strokes.append(_poly_stroke(grin, warn_amb))
        return strokes

    if scene_id == "moose_candle_tree":
        # A real broadleaf deciduous tree (NOT a pine tree!) filled with flickering Christmas candles + a proud moose!
        trunk_col = col(225, 130, 45)    # warm oak trunk brown-amber
        leaf_grn = col(45, 245, 95)      # lush round deciduous tree canopy
        candle_wht = col(250, 248, 255)  # crisp white Christmas candle sticks
        candle_red = col(255, 40, 55)    # red Christmas candle accent
        flame_gld = col(255, 220, 40)    # warm flickering candle flames
        moose_col = col(245, 165, 75)    # warm golden-brown moose body
        antler_col = col(250, 240, 215)  # wide palmate moose antlers (Schaufelgeweih!)

        ground_y = -0.74
        strokes: List[Stroke] = []

        # --- 1. DECIDUOUS BROADLEAF TREE (Left-center, rounded fluffy oak crown — NOT a pine!) ---
        # Sturdy trunk flaring into roots + two spreading boughs
        trunk = [
            (-0.56, ground_y), (-0.48, -0.52), (-0.46, -0.08),
            (-0.58, 0.08), (-0.46, -0.02), (-0.36, -0.02), (-0.22, 0.08),
            (-0.34, -0.08), (-0.32, -0.52), (-0.24, ground_y),
        ]
        strokes.append(_poly_stroke(trunk, trunk_col))

        # Big fluffy scalloped broadleaf canopy (cloud-like oak/beech crown!)
        sway = 0.02 * math.sin(t * 1.6)
        canopy = [
            (-0.56, -0.06),
            (-0.78, 0.04), (-0.86, 0.24), (-0.76, 0.44),
            (-0.66 + sway, 0.54), (-0.54 + sway, 0.72), (-0.36 + sway, 0.78),
            (-0.18 + sway, 0.70), (-0.06 + sway, 0.56),
            (0.04, 0.40), (0.04, 0.18), (-0.08, 0.00), (-0.26, -0.06),
        ]
        strokes.append(_poly_stroke(canopy, leaf_grn))

        # --- 2. SEVEN FLICKERING CHRISTMAS CANDLES (Christkerzen) ALL OVER THE TREE! ---
        candles = [
            (-0.70, 0.16, 0),
            (-0.58, 0.44, 1),
            (-0.40, 0.62, 2),
            (-0.38, 0.24, 3),
            (-0.20, 0.50, 4),
            (-0.08, 0.22, 5),
            (-0.24, 0.04, 6),
        ]
        for cx, cy, idx in candles:
            ccol = candle_wht if idx % 2 == 0 else candle_red
            # Little vertical candle stick
            strokes.append(line_stroke(cx, cy - 0.05, cx, cy + 0.05, ccol[0], ccol[1], ccol[2]))
            # Flickering diamond/teardrop flame perched on top!
            fl = 0.018 * math.sin(t * 8.5 + idx * 1.7)
            fh = 0.085 + 0.025 * math.sin(t * 11.0 + idx * 2.3) + 0.03 * audio
            strokes.append(_poly_stroke([
                (cx, cy + 0.06),
                (cx + 0.026 + fl * 0.4, cy + 0.095),
                (cx + fl, cy + 0.06 + fh),
                (cx - 0.026 + fl * 0.4, cy + 0.095),
                (cx, cy + 0.06),
            ], flame_gld))

        # --- 3. PROUD MOOSE (ELCH) STANDING ON THE RIGHT LOOKING AT THE CANDLE TREE! ---
        nod = 0.025 * math.sin(t * 2.2)
        mx, my = 0.46, ground_y
        sc = 0.52

        def mxf(px: float, py: float) -> Tuple[float, float]:
            return max(-0.94, min(0.94, mx + px * sc)), max(-0.94, min(0.94, my + py * sc))

        # Classic Moose silhouette facing LEFT toward the tree:
        # tall humped shoulders, long legs, big bulbous drooping moose snout + iconic chin beard (Kehlbart)!
        moose_body = [
            (0.54, 0.46),          # rump
            (0.46, 0.68),          # back
            (0.18, 0.72),          # dipping mid-back
            (-0.06, 0.86),         # iconic HIGH MOOSE SHOULDER HUMP!
            (-0.24, 0.80 + nod),   # thick neck
            (-0.36, 0.90 + nod),   # crown of head
            (-0.68, 0.74 + nod),   # long drooping bulbous moose muzzle!
            (-0.68, 0.60 + nod),   # big hanging upper lip
            (-0.46, 0.56 + nod),   # jaw
            (-0.34, 0.50 + nod),   # throat
            (-0.36, 0.36 + nod),   # iconic moose chin beard (Kehlbart)!
            (-0.26, 0.48),         # chest
            (-0.18, 0.42),
            (0.36, 0.42),
            (0.54, 0.46),
        ]
        strokes.append(_poly_stroke([mxf(x, y) for x, y in moose_body], moose_col))

        # Long sturdy moose legs (front pair + hind pair)
        step = 0.03 * math.sin(t * 2.2)
        strokes.append(_poly_stroke([mxf(-0.14, 0.44), mxf(-0.18 + step, 0.0)], moose_col))
        strokes.append(_poly_stroke([mxf(-0.04, 0.44), mxf(-0.02 - step, 0.0)], moose_col))
        strokes.append(_poly_stroke([mxf(0.38, 0.44), mxf(0.40, 0.0)], moose_col))
        strokes.append(_poly_stroke([mxf(0.48, 0.44), mxf(0.54, 0.0)], moose_col))

        # ICONIC WIDE PALMATE MOOSE ANTLERS (Schaufelgeweih — scalloped broad shovels!)
        antler_l = [
            (-0.32, 0.88 + nod), (-0.42, 1.12 + nod), (-0.56, 1.24 + nod),
            (-0.46, 1.34 + nod), (-0.36, 1.24 + nod), (-0.28, 1.38 + nod),
            (-0.20, 1.24 + nod), (-0.12, 1.34 + nod), (-0.10, 1.12 + nod),
            (-0.24, 0.88 + nod),
        ]
        strokes.append(_poly_stroke([mxf(x, y) for x, y in antler_l], antler_col))

        return strokes

    if scene_id == "kinetic_stripes":
        # Open architectural kinetic laser stripes cycling cleanly through all 4 requested motions (~4s each):
        # 0: Horizontal inside -> outside   1: Horizontal outside -> inside
        # 2: Vertical inside -> outside     3: Vertical outside -> inside
        palette = [
            col(255, 255, 255),  # crisp pure white
            col(0, 245, 255),    # electric cyan
            col(255, 25, 220),   # neon magenta
            col(45, 255, 85),    # laser green
            col(255, 195, 25),   # warm amber-gold
            col(255, 25, 40),    # Swiss red
        ]

        mode = int(t / 4.0) % 4
        is_vertical = mode >= 2
        inward = (mode % 2) == 1  # False = inside->outside, True = outside->inside

        num_pairs = 4  # 4 symmetric pairs = 8 crisp open stripes across the full scan field!
        spd = 0.72 * (1.0 + 0.30 * audio)
        span = 0.90
        strokes: List[Stroke] = []

        for i in range(num_pairs):
            u = (t * spd + i / float(num_pairs)) % 1.0
            # Ease slightly so motion feels punchy & sculptural
            d = (1.0 - u) if inward else u
            pos = 0.04 + (d ** 1.15) * 0.86

            # Alternate crisp colors across pairs & cycle slowly over time
            sc = palette[(i + int(t * 0.5)) % len(palette)]
            for side in (-1.0, 1.0):
                coord = side * pos
                if is_vertical:
                    strokes.append(line_stroke(coord, -span, coord, span, sc[0], sc[1], sc[2]))
                else:
                    strokes.append(line_stroke(-span, coord, span, coord, sc[0], sc[1], sc[2]))

        return strokes

    if scene_id == "snake_arcade":
        # Classic Retro Arcade Snake slithering on a grid, chasing & eating glowing snacks and growing longer!
        border_col = col(40, 145, 255)   # retro arcade blue frame
        snake_grn = col(45, 255, 80)     # glowing Nokia/arcade neon green snake
        head_lime = col(185, 255, 95)    # bright snake head highlight
        snack_red = col(255, 25, 45)     # pulsing juicy red apple/snack
        snack_gld = col(255, 215, 40)    # sparkle eat pop

        strokes: List[Stroke] = []

        # Retro playfield border
        b = 0.84
        strokes.append(_poly_stroke([(-b, -b), (b, -b), (b, b), (-b, b), (-b, -b)], border_col))

        # Precomputed classic 90-degree Hamiltonian-style arcade loop (grid coords in [-5..5])
        path = [
            (-4, -4), (-3, -4), (-2, -4), (-1, -4), (0, -4), (1, -4), (2, -4), (3, -4), (4, -4),
            (4, -3), (4, -2), (3, -2), (2, -2), (1, -2), (0, -2), (-1, -2), (-2, -2), (-3, -2),
            (-3, -1), (-3, 0), (-2, 0), (-1, 0), (0, 0), (1, 0), (2, 0), (3, 0), (4, 0),
            (4, 1), (4, 2), (3, 2), (2, 2), (1, 2), (0, 2), (-1, 2), (-2, 2),
            (-2, 3), (-2, 4), (-1, 4), (0, 4), (1, 4), (2, 4), (3, 4), (4, 4),
            (4, 3), (3, 3), (2, 3), (1, 3), (0, 3), (-1, 3),
            (-3, 4), (-4, 4), (-4, 3), (-4, 2), (-4, 1), (-4, 0), (-4, -1), (-4, -2), (-4, -3),
        ]
        # Clean non-jumping closed loop: remove any diagonal jump by building clean orthogonal cells!
        loop: List[Tuple[int, int]] = []
        # Clean orthogonal serpentine circuit on 9x9 grid (-4..+4)
        for y in range(-4, 5):
            if y % 2 == 0:
                xs = range(-3, 5)
            else:
                xs = range(4, -4, -1)
            for x in xs:
                loop.append((x, y))
        for y in range(4, -5, -1):
            loop.append((-4, y))

        n_cells = len(loop)
        step_f = t * (6.2 + 2.0 * audio)
        head_idx = int(step_f) % n_cells
        frac = step_f - int(step_f)

        # Food positions evenly spaced around the circuit — snake grows each time it eats one!
        food_indices = [12, 28, 44, 62, 74]
        eaten = sum(1 for fi in food_indices if head_idx >= fi)
        snake_len = 5 + eaten * 3  # grows from 5 up to 20 segments!

        def cell_xy(gx: float, gy: float) -> Tuple[float, float]:
            return gx * 0.175, gy * 0.175

        # Build smooth interpolated snake spine from tail -> head
        spine: List[Tuple[float, float]] = []
        for s in range(snake_len, -1, -1):
            idx = (head_idx - s) % n_cells
            nxt = (idx + 1) % n_cells
            if s == 0:
                gx = loop[idx][0] + (loop[nxt][0] - loop[idx][0]) * frac
                gy = loop[idx][1] + (loop[nxt][1] - loop[idx][1]) * frac
            elif s == snake_len:
                gx = loop[idx][0] + (loop[nxt][0] - loop[idx][0]) * frac
                gy = loop[idx][1] + (loop[nxt][1] - loop[idx][1]) * frac
            else:
                gx, gy = float(loop[idx][0]), float(loop[idx][1])
            spine.append(cell_xy(gx, gy))

        strokes.append(_poly_stroke(spine, snake_grn))

        # Bold snake head box + flicking red tongue!
        hx, hy = spine[-1]
        px, py = spine[-2]
        dx, dy = hx - px, hy - py
        dlen = max(1e-5, math.hypot(dx, dy))
        ux, uy = dx / dlen, dy / dlen
        hs = 0.055
        strokes.append(_poly_stroke([
            (hx - hs, hy - hs), (hx + hs, hy - hs), (hx + hs, hy + hs), (hx - hs, hy + hs), (hx - hs, hy - hs),
        ], head_lime))
        if int(t * 7.0) % 2 == 0:
            strokes.append(line_stroke(hx + ux * hs, hy + uy * hs, hx + ux * (hs + 0.08), hy + uy * (hs + 0.08),
                                       snack_red[0], snack_red[1], snack_red[2]))

        # Next upcoming glowing snack/apple on the path!
        next_food = next((fi for fi in food_indices if fi > head_idx), food_indices[0])
        fx, fy = cell_xy(*loop[next_food])
        fr = 0.065 * (0.85 + 0.25 * abs(math.sin(t * 8.0)))
        strokes.append(circle_stroke(fx, fy, fr, snack_red[0], snack_red[1], snack_red[2], segments=8))
        # Cute little green apple leaf on the snack!
        strokes.append(line_stroke(fx, fy + fr, fx + 0.04, fy + fr + 0.05, snake_grn[0], snake_grn[1], snake_grn[2]))

        # Celebratory golden sparkle burst right when snake eats a snack!
        for fi in food_indices:
            dist = (head_idx - fi) % n_cells
            if dist <= 2:
                ex, ey = cell_xy(*loop[fi])
                er = 0.08 + dist * 0.05
                strokes.append(line_stroke(ex - er, ey, ex + er, ey, snack_gld[0], snack_gld[1], snack_gld[2]))
                strokes.append(line_stroke(ex, ey - er, ex, ey + er, snack_gld[0], snack_gld[1], snack_gld[2]))

        return strokes

    if scene_id == "pink_panther":
        # The Pink Panther ("Der Rosarote Panther") in classic cartoon action:
        # Slinky tiptoe prowl -> painting the blue wall PINK ("The Pink Phink"!) with jazz notes & pink pawprints!
        panther_pnk = col(255, 70, 185)   # iconic Pink Panther rose-pink
        hot_pnk = col(255, 20, 155)       # fresh neon pink paint!
        muzzle_lt = col(255, 190, 230)    # lighter pink snout & whiskers
        eye_yel = col(255, 225, 35)       # classic cool yellow Pink Panther eyes
        wall_blu = col(40, 140, 255)      # the poor blue wall about to get painted pink!
        jazz_cyn = col(90, 240, 255)      # Mancini saxophone jazz notes ♪

        ground_y = -0.68
        strokes: List[Stroke] = []

        # Full cartoon action loop (~6.0s):
        # 0.00..0.52: Sneaky tiptoe prowl from left -> right toward the blue wall
        # 0.52..0.85: Cheekily painting the blue wall PINK with big up-down brushstrokes!
        # 0.85..1.00: Cool victory pose admiring his pink wall!
        cyc = (t * 0.17) % 1.0
        wall_x = 0.62

        # 1. The tall wall on the right (starts blue, turns glowing HOT PINK as he paints it!)
        paint_prog = 0.0 if cyc < 0.52 else min(1.0, (cyc - 0.52) / 0.30)
        wall_top = 0.52
        wall_bot = ground_y
        wall_h = wall_top - wall_bot
        split_y = wall_bot + wall_h * paint_prog
        if paint_prog < 0.98:
            # Remaining unpainted blue section of wall
            strokes.append(_poly_stroke([
                (wall_x, split_y), (wall_x, wall_top), (0.86, wall_top), (0.86, split_y),
            ], wall_blu))
        if paint_prog > 0.02:
            # Freshly painted glowing HOT PINK section!
            strokes.append(_poly_stroke([
                (wall_x, wall_bot), (wall_x, split_y), (0.86, split_y), (0.86, wall_bot), (wall_x, wall_bot),
            ], hot_pnk))

        # 2. Pink Panther character position & sneaky jazz tiptoe choreography
        if cyc < 0.52:
            u = cyc / 0.52
            px = -0.66 + u * 0.88
            step_ph = t * 5.5
            painting = False
        else:
            px = 0.22
            step_ph = 0.0
            painting = cyc < 0.85

        sneak_bob = 0.035 * abs(math.sin(step_ph)) if not painting else 0.02 * math.sin(t * 7.0)
        py = ground_y + 0.02 + sneak_bob
        sc = 0.60

        def xf(x: float, y: float) -> Tuple[float, float]:
            return max(-0.94, min(0.94, px + x * sc)), max(-0.94, min(0.94, py + y * sc))

        # Iconic long sinuous S-curved pink tail flicking coolly behind him!
        twag = 0.14 * math.sin(t * 3.8)
        tail = [
            (-0.14, 0.56), (-0.36, 0.50), (-0.54, 0.64 + twag * 0.5),
            (-0.68, 0.56 + twag), (-0.76, 0.72 + twag),
        ]
        strokes.append(_poly_stroke([xf(x, y) for x, y in tail], panther_pnk))

        # Tall, lanky, slightly hunched sneaky feline torso + slim neck + iconic cat head with ears & snout!
        hunch = 0.10 if not painting else 0.04
        body_head = [
            (-0.14, 0.54), (-0.16, 0.92), (-0.08 + hunch, 1.24),   # slinky back & hunched shoulders
            (-0.04 + hunch, 1.38),                                  # slim neck
            (-0.10 + hunch, 1.54), (-0.04 + hunch, 1.68), (0.04 + hunch, 1.56),  # left pointed cat ear!
            (0.14 + hunch, 1.58), (0.20 + hunch, 1.70), (0.22 + hunch, 1.54),    # right pointed cat ear!
            (0.32 + hunch, 1.46), (0.44 + hunch, 1.40),             # sleek Pink Panther snout!
            (0.38 + hunch, 1.32), (0.22 + hunch, 1.30),             # cool smirking chin
            (0.14 + hunch, 1.18), (0.12, 0.88), (0.10, 0.54), (-0.14, 0.54),
        ]
        strokes.append(_poly_stroke([xf(x, y) for x, y in body_head], panther_pnk))

        # Iconic cool yellow eye + long whiskers!
        ex, ey = xf(0.18 + hunch, 1.47)
        strokes.append(circle_stroke(ex, ey, 0.032, eye_yel[0], eye_yel[1], eye_yel[2], segments=6))
        strokes.append(_poly_stroke([xf(0.36 + hunch, 1.38), xf(0.56 + hunch, 1.44)], muzzle_lt))
        strokes.append(_poly_stroke([xf(0.36 + hunch, 1.35), xf(0.56 + hunch, 1.30)], muzzle_lt))

        # Sneaky tiptoe legs (high exaggerated knee lift during prowl!)
        if not painting:
            l1 = math.sin(step_ph)
            l2 = math.sin(step_ph + math.pi)
            # Back leg
            k1x, k1y = -0.06 + 0.16 * l1, 0.30 + 0.12 * max(0.0, l1)
            f1x, f1y = -0.10 + 0.22 * l1, 0.00 + 0.16 * max(0.0, l1)
            # Front leg (tiptoeing high!)
            k2x, k2y = 0.08 + 0.18 * l2, 0.30 + 0.14 * max(0.0, l2)
            f2x, f2y = 0.12 + 0.24 * l2, 0.00 + 0.18 * max(0.0, l2)
        else:
            k1x, k1y, f1x, f1y = -0.08, 0.28, -0.14, 0.0
            k2x, k2y, f2x, f2y = 0.10, 0.28, 0.16, 0.0

        strokes.append(_poly_stroke([xf(-0.08, 0.54), xf(k1x, k1y), xf(f1x, f1y), xf(f1x + 0.08, f1y)], panther_pnk))
        strokes.append(_poly_stroke([xf(0.06, 0.54), xf(k2x, k2y), xf(f2x, f2y), xf(f2x + 0.08, f2y)], panther_pnk))

        # Expressive arm holding the DRIPPING PINK PAINTBRUSH!
        if painting:
            # Sweeping big comic brushstrokes up and down the wall!
            brush_y = 0.45 + 0.85 * (0.5 + 0.5 * math.sin(t * 9.0))
            hand_x, hand_y = 0.42, brush_y
            strokes.append(_poly_stroke([xf(0.08 + hunch, 1.12), xf(0.26, 0.96), xf(hand_x, hand_y)], panther_pnk))
            # Paintbrush handle + bright glowing pink bristles touching the wall!
            strokes.append(_poly_stroke([xf(hand_x, hand_y), xf(0.64, brush_y + 0.06)], eye_yel))
            strokes.append(_poly_stroke([xf(0.62, brush_y + 0.14), xf(0.70, brush_y + 0.06), xf(0.62, brush_y - 0.02)], hot_pnk))
        else:
            # Sneaky creeping arm carrying the pink paintbrush ready for mischief!
            arm_sw = 0.10 * math.cos(step_ph)
            hand_x, hand_y = 0.38, 0.94 + arm_sw
            strokes.append(_poly_stroke([xf(0.08 + hunch, 1.12), xf(0.24, 0.88), xf(hand_x, hand_y)], panther_pnk))
            strokes.append(_poly_stroke([xf(hand_x, hand_y), xf(hand_x + 0.16, hand_y + 0.12)], eye_yel))
            strokes.append(circle_stroke(*xf(hand_x + 0.18, hand_y + 0.14), 0.032, hot_pnk[0], hot_pnk[1], hot_pnk[2], segments=6))

        # Trail of iconic little Pink Panther pawprints left behind on the floor + floating jazz note ♪!
        for k in range(3):
            paw_x = -0.76 + k * 0.24
            if paw_x < px - 0.18:
                strokes.append(circle_stroke(paw_x, ground_y - 0.04, 0.025, hot_pnk[0], hot_pnk[1], hot_pnk[2], segments=6))

        # Floating Mancini jazz sax note ♪ bobbing overhead!
        nx = -0.58 + 0.06 * math.sin(t * 2.5)
        ny = 0.52 + 0.08 * math.sin(t * 3.5) + 0.05 * audio
        strokes.append(_poly_stroke([(nx, ny), (nx, ny + 0.14), (nx + 0.08, ny + 0.10)], jazz_cyn))
        strokes.append(circle_stroke(nx - 0.03, ny, 0.028, jazz_cyn[0], jazz_cyn[1], jazz_cyn[2], segments=6))
        return strokes

    if scene_id == "cube_6d":
        # True 6-Dimensional Hypercube (Hexeract) rotating across 6 independent 6D planes & drifting through space!
        # Projects real 6D vertices (x0..x5 in {-1, +1}^6) down 6D -> 4D -> 3D -> 2D with nested perspective!
        c_cyn = col(0, 245, 255)
        c_mag = col(255, 30, 220)
        c_gld = col(255, 215, 45)
        c_grn = col(50, 255, 110)
        c_wht = col(245, 250, 255)

        # Six simultaneous 6D plane rotations (incommensurate speeds so the motion never feels repetitive)
        planes = [
            (0, 3, t * 0.63),  # X-W
            (1, 4, t * 0.49),  # Y-U
            (2, 5, t * 0.41),  # Z-V
            (0, 1, t * 0.37),  # X-Y
            (3, 5, t * 0.53),  # W-V
            (2, 4, t * 0.29),  # Z-U
        ]
        rot_cs = [(a, b, math.cos(ang), math.sin(ang)) for a, b, ang in planes]

        # Smooth drifting / floating orbital movement around the scan field ("moving around")
        ox = 0.24 * math.sin(t * 0.65)
        oy = 0.18 * math.cos(t * 0.85)
        sc = 0.54 * (1.0 + 0.10 * audio)

        def proj_6d(v6: Tuple[float, float, float, float, float, float]) -> Tuple[float, float]:
            v = list(v6)
            for a, b, cs, sn in rot_cs:
                va, vb = v[a], v[b]
                v[a] = va * cs - vb * sn
                v[b] = va * sn + vb * cs
            # Cascaded true higher-dimensional perspective: 6D -> 5D -> 4D -> 3D -> 2D
            p6 = 1.0 / (3.4 - v[5])
            p5 = 1.0 / (3.4 - v[4] * p6 * 2.2)
            p4 = 1.0 / (3.4 - v[3] * p5 * 2.2)
            p3 = 1.0 / (3.2 - v[2] * p4 * 2.4)
            scale_all = p6 * p5 * p4 * p3 * 42.0 * sc
            px = max(-0.94, min(0.94, ox + v[0] * scale_all))
            py = max(-0.94, min(0.94, oy + v[1] * scale_all))
            return px, py

        # Compact single-pass 3D cube traversal (covers all 12 edges with minimal retracing!)
        # Vertices of 3D cube indexed 0..7 via (bit0, bit1, bit2)
        def cube_3d_coords(i: int) -> Tuple[float, float, float]:
            return (1.0 if (i & 1) else -1.0, 1.0 if (i & 2) else -1.0, 1.0 if (i & 4) else -1.0)

        cube_walk_a = [0, 1, 3, 2, 0, 4, 5, 7, 6, 4]  # bottom square + top square + 1 vertical pillar
        cube_pillars = [(1, 5), (3, 7), (2, 6)]       # remaining 3 vertical pillars

        strokes: List[Stroke] = []

        # 4 symmetric 3D hyper-cells of the 6D Hexeract spanning all 3 extra dimensions (w, u, v):
        # Each cell is a full 3D cube rotating & turning inside-out in 6D space!
        cells = [
            ((-1.0, -1.0, -1.0), c_cyn),
            (( 1.0,  1.0,  1.0), c_mag),
            (( 1.0, -1.0,  1.0), c_gld),
            ((-1.0,  1.0, -1.0), c_grn),
        ]

        projected_cells: List[List[Tuple[float, float]]] = []
        for (w, u, v), cell_col in cells:
            pts2d = [proj_6d((*cube_3d_coords(i), w, u, v)) for i in range(8)]
            projected_cells.append(pts2d)
            strokes.append(_poly_stroke([pts2d[i] for i in cube_walk_a], cell_col))
            for a, b in cube_pillars:
                strokes.append(_poly_stroke([pts2d[a], pts2d[b]], cell_col))

        # Glowing white 6D inter-dimensional hyper-struts linking the 4D/5D/6D cells!
        # Connects matching corners between adjacent 6D cells (e.g. cell 0 <-> cell 2 & cell 3, cell 1 <-> cell 2 & cell 3)
        for c_idx in (0, 3, 5, 6):
            strokes.append(_poly_stroke([
                projected_cells[0][c_idx],
                projected_cells[2][c_idx],
                projected_cells[1][c_idx],
                projected_cells[3][c_idx],
                projected_cells[0][c_idx],
            ], c_wht))

        return strokes

    if scene_id == "silly_doodle":
        # Classic goofy childish notebook doodle launching wiggly little tadpole squiggles!
        doodle_pnk = col(255, 115, 195)
        tip_col = col(255, 55, 130)
        wiggle_wht = col(245, 250, 255)

        strokes: List[Stroke] = []

        # Goofy rhythmic bounce + slight cartoon recoil on each launch
        recoil = 0.05 * abs(math.sin(t * 4.5))
        tilt = 0.42 + 0.08 * math.sin(t * 4.5)  # angled ~25 deg upward-right
        ox, oy = -0.34 - recoil * 0.6, -0.22 - recoil * 0.4
        sc = 0.56

        def xf(px: float, py: float) -> Tuple[float, float]:
            rx, ry = _rot(px * sc, py * sc, tilt)
            return max(-0.94, min(0.94, ox + rx)), max(-0.94, min(0.94, oy + ry))

        # Two goofy notebook-doodle circles at the base
        for cy_b in (-0.20, 0.20):
            circ = [xf(-0.46 + 0.22 * math.cos(a), cy_b + 0.20 * math.sin(a))
                    for a in [2.0 * math.pi * k / 12.0 for k in range(13)]]
            strokes.append(_poly_stroke(circ, doodle_pnk))

        # Rounded shaft + goofy dome tip
        shaft = [
            xf(-0.28, -0.18), xf(0.42, -0.18),
            xf(0.60, -0.14), xf(0.70, 0.00), xf(0.60, 0.14),
            xf(0.42, 0.18), xf(-0.28, 0.18),
        ]
        strokes.append(_poly_stroke(shaft, doodle_pnk))
        # Classic childish notebook collar & tip slit lines
        strokes.append(_poly_stroke([xf(0.42, -0.17), xf(0.38, 0.0), xf(0.42, 0.17)], tip_col))
        strokes.append(_poly_stroke([xf(0.62, 0.0), xf(0.70, 0.0)], tip_col))

        # 5 animated wiggly tadpole squiggles arcing out in parabolic flight!
        tip_x, tip_y = xf(0.72, 0.0)
        for k in range(5):
            u = (t * 0.85 + k / 5.0) % 1.0
            # Parabolic arc shooting up-right from the tip
            vx = 0.92 + (k % 3) * 0.14
            vy = 0.68 + ((k + 1) % 3) * 0.16
            sx = tip_x + vx * u
            sy = tip_y + vy * u - 0.88 * (u * u)
            if sx > 0.92 or sy < -0.92 or sy > 0.92:
                continue
            # Velocity tangent angle for natural swimming orientation
            ang = math.atan2(vy - 1.76 * u, vx)
            # Tiny oval head
            strokes.append(circle_stroke(sx, sy, 0.028, wiggle_wht[0], wiggle_wht[1], wiggle_wht[2], segments=6))
            # Wiggly sinusoidal swimming tail behind head!
            tail = []
            for j in range(6):
                tu = j / 5.0
                lx = -0.03 - tu * 0.14
                ly = 0.028 * math.sin(t * 24.0 - j * 1.4 + k * 2.0) * tu
                rx, ry = _rot(lx, ly, ang)
                tail.append((max(-0.94, min(0.94, sx + rx)), max(-0.94, min(0.94, sy + ry))))
            strokes.append(_poly_stroke(tail, wiggle_wht))

        return strokes

    if scene_id == "clitoris_3d":
        # True 3D rotating anatomical clitoris sculpture (glans, curved body, twin crura & vestibular bulbs) in rainbow!
        yaw = t * 1.15
        pitch = 0.22 * math.sin(t * 0.7)
        cy, sy = math.cos(yaw), math.sin(yaw)
        cp, sp = math.cos(pitch), math.sin(pitch)
        sc = 0.92 * (1.0 + 0.08 * audio)

        def proj3(x: float, y: float, z: float) -> Tuple[float, float]:
            # Rotate around Y (360 deg spin), then gentle X tilt, then 3D perspective projection
            x1 = x * cy + z * sy
            z1 = -x * sy + z * cy
            y2 = y * cp - z1 * sp
            z2 = y * sp + z1 * cp
            persp = 2.4 / (3.1 - z2)
            return max(-0.92, min(0.92, x1 * persp * sc)), max(-0.92, min(0.92, y2 * persp * sc))

        def rb_3d(pts3: Sequence[Tuple[float, float, float]], hue_shift: float = 0.0) -> Stroke:
            out: Stroke = []
            n = max(1, len(pts3) - 1)
            for idx, (x, y, z) in enumerate(pts3):
                px, py = proj3(x, y, z)
                h = (t * 0.28 + hue_shift + (idx / float(n)) * 0.75) % 1.0
                r_raw = max(0.0, min(1.0, abs(h * 6.0 - 3.0) - 1.0)) * 255.0
                g_raw = max(0.0, min(1.0, 2.0 - abs(h * 6.0 - 2.0))) * 255.0
                b_raw = max(0.0, min(1.0, 2.0 - abs(h * 6.0 - 4.0))) * 255.0
                # Slight kawaii-luminous lift so rainbow colors stay bright & vivid
                cr, cg, cb = col(r_raw * 0.8 + 50, g_raw * 0.8 + 50, b_raw * 0.8 + 50)
                out.append((px, py, cr, cg, cb))
            return out

        strokes: List[Stroke] = []

        # 1. Glans + arched central body/shaft (curving forward then rising into the wishbone arch!)
        glans_ring = [
            (0.09 * math.cos(a), 0.36 + 0.09 * math.sin(a), 0.32 + 0.04 * math.cos(a))
            for a in [2.0 * math.pi * k / 10.0 for k in range(11)]
        ]
        strokes.append(rb_3d(glans_ring, hue_shift=0.0))

        # Dorsal & ventral ribs of the curved shaft rising from glans -> apex -> split
        shaft_top = [
            (0.0, 0.43, 0.32), (0.0, 0.62, 0.24), (0.0, 0.72, 0.08), (0.0, 0.62, -0.06), (0.0, 0.44, -0.08),
        ]
        shaft_bot = [
            (0.0, 0.29, 0.28), (0.0, 0.44, 0.16), (0.0, 0.50, 0.02), (0.0, 0.40, -0.08),
        ]
        strokes.append(rb_3d(shaft_top, hue_shift=0.10))
        strokes.append(rb_3d(shaft_bot, hue_shift=0.18))

        # 2. Symmetric Twin Crura (iconic sweeping wishbone wings arching left & right and downward!)
        for s in (-1.0, 1.0):
            crus_outer = [
                (0.0, 0.62, -0.04),
                (s * 0.24, 0.56, -0.08),
                (s * 0.48, 0.30, -0.14),
                (s * 0.62, -0.06, -0.20),
                (s * 0.66, -0.44, -0.24),
                (s * 0.56, -0.66, -0.22),
            ]
            crus_inner = [
                (s * 0.56, -0.66, -0.22),
                (s * 0.50, -0.34, -0.16),
                (s * 0.36, 0.08, -0.10),
                (s * 0.18, 0.38, -0.06),
                (0.0, 0.44, -0.06),
            ]
            strokes.append(rb_3d(crus_outer + crus_inner[1:], hue_shift=0.30 if s < 0 else 0.55))

            # 3. Symmetric Twin Vestibular Bulbs (sculptural 3D teardrop lobes curving forward & down!)
            bulb_front = [
                (s * 0.08, 0.40, 0.10),
                (s * 0.24, 0.26, 0.20),
                (s * 0.34, -0.06, 0.24),
                (s * 0.32, -0.36, 0.16),
                (s * 0.20, -0.52, 0.04),
                (s * 0.12, -0.32, 0.00),
                (s * 0.14, 0.02, 0.04),
                (s * 0.08, 0.40, 0.10),
            ]
            strokes.append(rb_3d(bulb_front, hue_shift=0.72 if s < 0 else 0.88))

        return strokes

    if scene_id == "rocket_moon":
        # Retro rocket blasting off through twinkling stars, curving to the cratered Moon, landing & planting a flag!
        moon_wht = col(245, 246, 255)   # luminous silver moon
        crater_gld = col(230, 200, 115) # warm moon craters
        rkt_wht = col(250, 250, 255)    # retro rocket fuselage
        rkt_red = col(255, 25, 35)      # red nose cone, fins & Swiss moon flag!
        porthole_cyn = col(70, 235, 255)# glowing cockpit window
        flame_ora = col(255, 130, 20)   # roaring orange-gold engine flame
        flame_yel = col(255, 230, 45)
        star_cyn = col(160, 235, 255)

        strokes: List[Stroke] = []

        # 1. Big glowing Full Moon in upper-right with 3 classic craters
        mx, my, mr = 0.50, 0.44, 0.30
        strokes.append(circle_stroke(mx, my, mr, moon_wht[0], moon_wht[1], moon_wht[2], segments=20))
        for cx_o, cy_o, cr in ((-0.10, 0.08, 0.065), (0.11, -0.06, 0.055), (-0.02, -0.14, 0.042)):
            strokes.append(circle_stroke(mx + cx_o, my + cy_o, cr, crater_gld[0], crater_gld[1], crater_gld[2], segments=8))

        # 4 twinkling background stars
        for idx, (sx, sy) in enumerate(((-0.76, 0.66), (-0.24, 0.72), (-0.72, 0.08), (0.62, -0.58))):
            sr = 0.045 * (0.6 + 0.4 * math.sin(t * 3.5 + idx * 1.8))
            sc_c = star_cyn if idx % 2 == 0 else flame_yel
            strokes.append(line_stroke(sx - sr, sy, sx + sr, sy, sc_c[0], sc_c[1], sc_c[2]))
            strokes.append(line_stroke(sx, sy - sr, sx, sy + sr, sc_c[0], sc_c[1], sc_c[2]))

        # 2. Rocket flight trajectory (~5.5s cycle: 0..0.72 flying to moon, 0.72..1.0 landed + flag!)
        cyc = (t * 0.18) % 1.0
        landed = cyc >= 0.72

        if not landed:
            u = cyc / 0.72  # 0..1 smooth curved ascent from bottom-left to Moon edge
            # Gentle quadratic Bezier curve from (-0.76, -0.72) via (-0.30, 0.10) to (0.14, 0.24)
            p0x, p0y = -0.76, -0.72
            p1x, p1y = -0.34, 0.18
            p2x, p2y = 0.12, 0.24
            inv = 1.0 - u
            rx = inv * inv * p0x + 2.0 * inv * u * p1x + u * u * p2x
            ry = inv * inv * p0y + 2.0 * inv * u * p1y + u * u * p2y
            # Tangent heading angle along the Bezier curve!
            dx = 2.0 * inv * (p1x - p0x) + 2.0 * u * (p2x - p1x)
            dy = 2.0 * inv * (p1y - p0y) + 2.0 * u * (p2y - p1y)
            ang = math.atan2(dy, dx) - math.pi / 2.0  # rocket nose points along +Y in local coords
            rkt_sc = 0.34 * (1.0 - 0.25 * u)          # slight perspective shrink as it nears the Moon!
        else:
            # Gently landed upright right on top of the Moon!
            rx, ry = mx - 0.08, my + mr + 0.12
            ang = 0.14
            rkt_sc = 0.22

        def rxf(lx: float, ly: float) -> Tuple[float, float]:
            tx, ty = _rot(lx * rkt_sc, ly * rkt_sc, ang)
            return max(-0.94, min(0.94, rx + tx)), max(-0.94, min(0.94, ry + ty))

        # Retro rocket body + pointed red nose cone + sweeping red tail fins + cyan porthole!
        fuselage = [
            (-0.22, -0.42), (-0.26, 0.05), (-0.18, 0.42),
            (0.18, 0.42), (0.26, 0.05), (0.22, -0.42), (-0.22, -0.42),
        ]
        nose = [(-0.18, 0.42), (0.00, 0.82), (0.18, 0.42)]
        fin_l = [(-0.24, -0.08), (-0.48, -0.46), (-0.22, -0.36)]
        fin_r = [(0.24, -0.08), (0.48, -0.46), (0.22, -0.36)]

        strokes.append(_poly_stroke([rxf(x, y) for x, y in fuselage], rkt_wht))
        strokes.append(_poly_stroke([rxf(x, y) for x, y in nose], rkt_red))
        strokes.append(_poly_stroke([rxf(x, y) for x, y in fin_l], rkt_red))
        strokes.append(_poly_stroke([rxf(x, y) for x, y in fin_r], rkt_red))
        strokes.append(circle_stroke(*rxf(0.0, 0.14), 0.11 * rkt_sc, porthole_cyn[0], porthole_cyn[1], porthole_cyn[2], segments=8))

        if not landed:
            # Roaring flickering rocket engine exhaust flame!
            flen = 0.58 + 0.26 * abs(math.sin(t * 24.0)) + 0.30 * audio
            fwag = 0.08 * math.sin(t * 30.0)
            flame = [(-0.14, -0.42), (fwag, -0.42 - flen), (0.14, -0.42)]
            strokes.append(_poly_stroke([rxf(x, y) for x, y in flame], flame_ora if int(t * 16) % 2 == 0 else flame_yel))
        else:
            # Little celebratory Moon Flag waving next to the landed rocket!
            fx, fy = mx + 0.12, my + mr - 0.02
            fw = 0.03 * math.sin(t * 10.0)
            strokes.append(_poly_stroke([(fx, fy), (fx + 0.05, fy + 0.22)], moon_wht))
            strokes.append(_poly_stroke([
                (fx + 0.05, fy + 0.22), (fx + 0.20, fy + 0.19 + fw),
                (fx + 0.18, fy + 0.10 + fw), (fx + 0.03, fy + 0.13),
            ], rkt_red))

        return strokes

    if scene_id == "sleeping_rose":
        # A peaceful sleeping rose gently bowing & breathing with closed sleepy lashes and floating "Z z z"!
        rose_red = col(255, 35, 95)      # velvety rose crimson
        rose_pnk = col(255, 145, 205)    # soft sakura inner petals
        stem_grn = col(45, 230, 95)      # graceful drooping green stem & leaves
        dream_blu = col(150, 225, 255)   # soft dreamy starlight-blue Zzz
        lash_wht = col(250, 240, 250)    # peaceful closed sleeping eyelashes

        strokes: List[Stroke] = []

        # Slow, peaceful sleeping breath cycle (~4.8s per breath)
        breath = math.sin(t * 1.3)
        nod = 0.06 * breath
        sway = 0.04 * math.sin(t * 0.8)

        # 1. Gracefully bowed green rose stem + 2 rose leaves + tiny thorn
        bx, by = -0.10, -0.78
        hx, hy = 0.14 + sway, 0.08 + 0.03 * breath  # gently drooping rose head position
        stem = [
            (bx, by),
            (-0.18 + sway * 0.2, -0.42),
            (-0.14 + sway * 0.5, -0.08),
            (-0.02 + sway * 0.8, 0.14),
            (hx, hy),
        ]
        strokes.append(_poly_stroke(stem, stem_grn))

        # Two delicate rose leaves branching off the stem
        leaf_l = [(-0.16, -0.34), (-0.42, -0.24), (-0.54, -0.34), (-0.36, -0.44), (-0.16, -0.34)]
        leaf_r = [(-0.12, -0.16), (0.14, -0.26), (0.24, -0.38), (0.04, -0.38), (-0.12, -0.16)]
        strokes.append(_poly_stroke(leaf_l, stem_grn))
        strokes.append(_poly_stroke(leaf_r, stem_grn))

        # 2. Drooping Rose Bloom (layered spiral rosette gently breathing & tilted slightly downward in sleep)
        tilt = -0.36 + nod  # gracefully bowed head
        bloom_sc = 1.0 + 0.05 * breath + 0.04 * audio

        def bxf(px: float, py: float) -> Tuple[float, float]:
            rx, ry = _rot(px * bloom_sc, py * bloom_sc, tilt)
            return max(-0.92, min(0.92, hx + rx)), max(-0.92, min(0.92, hy + ry))

        # Outer cupped rose petals silhouette
        outer_cup = [
            bxf(-0.14, -0.02), bxf(-0.30, 0.10), bxf(-0.32, 0.30),
            bxf(-0.16, 0.42), bxf(0.02, 0.44), bxf(0.22, 0.38),
            bxf(0.32, 0.22), bxf(0.28, 0.04), bxf(0.14, -0.04), bxf(-0.14, -0.02),
        ]
        strokes.append(_poly_stroke(outer_cup, rose_red))

        # Delicate inner rose spiral (classic rose petal swirl!)
        spiral = []
        segs = 22
        for i in range(segs + 1):
            u = i / float(segs)
            ang = u * 2.1 * 2.0 * math.pi + 0.4
            rad = 0.03 + u * 0.21
            sx = rad * math.cos(ang)
            sy = 0.22 + rad * 0.78 * math.sin(ang)
            spiral.append(bxf(sx, sy))
        strokes.append(_poly_stroke(spiral, rose_pnk))

        # Two serene closed sleeping eyelashes (◡ ◡) resting peacefully on the bloom!
        for ex_o in (-0.10, 0.10):
            lash = [bxf(ex_o + 0.065 * math.cos(a), 0.15 + 0.045 * math.sin(a))
                    for a in [-math.pi + math.pi * k / 5.0 for k in range(6)]]
            strokes.append(_poly_stroke(lash, lash_wht))

        # 3. Floating dreamy "Z  z  z" rising gently from the sleeping rose into the night!
        for zi in range(3):
            zu = (t * 0.26 + zi / 3.0) % 1.0
            zx = hx + 0.22 + zu * 0.34 + 0.05 * math.sin(t * 2.0 + zi * 2.0)
            zy = hy + 0.20 + zu * 0.56
            zsz = 0.045 + 0.075 * math.sin(zu * math.pi)
            if zsz > 0.02 and zx < 0.86 and zy < 0.86:
                z_pts = [
                    (zx - zsz, zy + zsz), (zx + zsz, zy + zsz),
                    (zx - zsz, zy - zsz), (zx + zsz, zy - zsz),
                ]
                strokes.append(_poly_stroke(z_pts, dream_blu if zi % 2 == 0 else lash_wht))

        return strokes

    if scene_id == "moire_grids":
        # Two overlapping dense op-art grids slowly changing size (X & Y independently) at different rates!
        # Using 4x4 vs 5x5 creates Vernier/moiré interference lattices that evolve endlessly without repeating.
        grid_a_col = col(0, 240, 255)    # crisp electric cyan
        grid_b_col = col(255, 45, 200)   # neon magenta-rose
        # Subtle slow color drift on Grid B between magenta & warm gold
        mix = 0.5 + 0.5 * math.sin(t * 0.14)
        grid_b_col = col(
            255,
            int(45 + 155 * mix),
            int(200 - 150 * mix),
        )

        strokes: List[Stroke] = []

        def add_grid(n_lines: int, sx: float, sy: float, angle: float, ox: float, oy: float, gcol):
            # Generate n_lines vertical + n_lines horizontal lines centered at (ox, oy)
            ca, sa = math.cos(angle), math.sin(angle)

            def pt(x: float, y: float) -> Tuple[float, float]:
                rx = ox + x * ca - y * sa
                ry = oy + x * sa + y * ca
                return max(-0.92, min(0.92, rx)), max(-0.92, min(0.92, ry))

            # Vertical lines (alternating top->bottom and bottom->top to minimize blanking!)
            for i in range(n_lines):
                u = (i / float(n_lines - 1)) * 2.0 - 1.0  # -1..+1
                x = u * sx
                p0, p1 = pt(x, -sy), pt(x, sy)
                if i % 2 == 1:
                    p0, p1 = p1, p0
                strokes.append(line_stroke(p0[0], p0[1], p1[0], p1[1], gcol[0], gcol[1], gcol[2]))

            # Horizontal lines
            for j in range(n_lines):
                v = (j / float(n_lines - 1)) * 2.0 - 1.0
                y = v * sy
                p0, p1 = pt(-sx, y), pt(sx, y)
                if j % 2 == 1:
                    p0, p1 = p1, p0
                strokes.append(line_stroke(p0[0], p0[1], p1[0], p1[1], gcol[0], gcol[1], gcol[2]))

        # Grid A (4x4): slow breathing at incommensurate X / Y rates
        ax = 0.52 + 0.34 * math.sin(t * 0.23) + 0.05 * audio
        ay = 0.52 + 0.34 * math.cos(t * 0.31) + 0.05 * audio
        a_ang = 0.09 * math.sin(t * 0.13)
        add_grid(4, ax, ay, a_ang, 0.04 * math.sin(t * 0.11), 0.04 * math.cos(t * 0.09), grid_a_col)

        # Grid B (5x5): overlapping denser grid scaling at slower, different X / Y rates!
        bx = 0.54 + 0.32 * math.sin(t * 0.17 + 1.4) + 0.05 * audio
        by = 0.54 + 0.32 * math.cos(t * 0.19 + 2.6) + 0.05 * audio
        b_ang = -0.11 * math.sin(t * 0.09 + 0.8)
        add_grid(5, bx, by, b_ang, -0.04 * math.cos(t * 0.08), 0.04 * math.sin(t * 0.12), grid_b_col)

        return strokes

    if scene_id == "fox_bbq":
        # A sly fox in the forest sitting by a crackling campfire, turning a rotisserie chicken on a spit!
        forest_grn = col(35, 225, 85)    # forest pine silhouettes
        fox_ora = col(255, 95, 20)       # bright autumn red-fox orange
        fox_wht = col(250, 250, 255)     # iconic white fox tail tip & smoke
        log_brn = col(210, 120, 40)      # campfire logs & wooden spit
        flame_red = col(255, 45, 20)     # outer flickering campfire flame
        flame_yel = col(255, 225, 35)    # bright inner flame core
        chkn_gld = col(255, 185, 65)     # crispy golden roast chicken!

        gy = -0.74
        strokes: List[Stroke] = []

        # 1. Forest trees framing left & right (im Wald!)
        tree_l = [(-0.92, gy), (-0.78, -0.18), (-0.86, -0.18), (-0.72, 0.34), (-0.80, 0.34), (-0.66, 0.74), (-0.54, 0.34)]
        tree_r = [(0.92, gy), (0.78, -0.12), (0.86, -0.12), (0.72, 0.42), (0.80, 0.42), (0.68, 0.78), (0.56, 0.42)]
        strokes.append(_poly_stroke(tree_l, forest_grn))
        strokes.append(_poly_stroke(tree_r, forest_grn))

        # 2. Crackling Campfire in center-right (x = 0.24)
        fx_c = 0.26
        # Crossed wooden logs
        strokes.append(_poly_stroke([(fx_c - 0.22, gy), (fx_c + 0.22, gy + 0.08)], log_brn))
        strokes.append(_poly_stroke([(fx_c - 0.20, gy + 0.08), (fx_c + 0.22, gy)], log_brn))
        # Animated roaring campfire flames!
        fl1 = 0.04 * math.sin(t * 11.0)
        fl2 = 0.04 * math.cos(t * 14.0)
        fh = 0.30 + 0.07 * math.sin(t * 9.5) + 0.08 * audio
        outer_fl = [
            (fx_c - 0.16, gy + 0.06), (fx_c - 0.12 + fl1, gy + 0.22),
            (fx_c - 0.06, gy + 0.16), (fx_c + fl2, gy + 0.06 + fh),
            (fx_c + 0.07, gy + 0.18), (fx_c + 0.13 - fl1, gy + 0.24),
            (fx_c + 0.16, gy + 0.06),
        ]
        inner_fl = [
            (fx_c - 0.07, gy + 0.08), (fx_c - fl1 * 0.6, gy + 0.08 + fh * 0.65), (fx_c + 0.07, gy + 0.08),
        ]
        strokes.append(_poly_stroke(outer_fl, flame_red))
        strokes.append(_poly_stroke(inner_fl, flame_yel))

        # 3. Rotisserie Spit & Roasting Chicken (grillt ein Huhn!) right over the fire!
        spit_y = gy + 0.46
        # Two wooden Y-stands + horizontal skewer bar
        strokes.append(line_stroke(fx_c - 0.26, gy, fx_c - 0.26, spit_y + 0.04, log_brn[0], log_brn[1], log_brn[2]))
        strokes.append(line_stroke(fx_c + 0.28, gy, fx_c + 0.28, spit_y + 0.04, log_brn[0], log_brn[1], log_brn[2]))
        strokes.append(line_stroke(fx_c - 0.34, spit_y, fx_c + 0.32, spit_y, fox_wht[0], fox_wht[1], fox_wht[2]))

        # Plump roast chicken body + iconic sticking-up drumsticks turning slowly on the spit!
        spin = math.sin(t * 2.4)
        drum_y = 0.11 * spin  # drumsticks flip up and down as the chicken turns!
        chicken = [
            (fx_c - 0.14, spit_y), (fx_c - 0.09, spit_y + 0.11), (fx_c + 0.08, spit_y + 0.11),
            (fx_c + 0.15, spit_y + 0.02), (fx_c + 0.10, spit_y - 0.10),
            (fx_c - 0.09, spit_y - 0.10), (fx_c - 0.14, spit_y),
        ]
        strokes.append(_poly_stroke(chicken, chkn_gld))
        # Two crispy chicken drumsticks (Keulen!) rotating with the spit!
        strokes.append(_poly_stroke([(fx_c + 0.06, spit_y + drum_y * 0.6), (fx_c + 0.18, spit_y + drum_y * 1.65)], chkn_gld))
        strokes.append(_poly_stroke([(fx_c - 0.06, spit_y - drum_y * 0.6), (fx_c - 0.16, spit_y - drum_y * 1.55)], chkn_gld))

        # Sizzling yummy aroma / steam wisps curling up from the roasting chicken!
        for k in range(2):
            su = (t * 0.45 + k * 0.5) % 1.0
            sx = fx_c - 0.05 + k * 0.12
            sy0 = spit_y + 0.14 + su * 0.26
            wisp = [(sx + 0.03 * math.sin(t * 6.0 + j + k), sy0 + j * 0.055) for j in range(4)]
            strokes.append(_poly_stroke(wisp, fox_wht))

        # 4. SLY FOX sitting on the left, happily turning the spit handle!
        fox_x, fox_y = -0.30, gy
        sc = 0.50

        def fxf(px: float, py: float) -> Tuple[float, float]:
            return max(-0.94, min(0.94, fox_x + px * sc)), max(-0.94, min(0.94, fox_y + py * sc))

        # Big bushy fox tail curving up behind him + iconic WHITE tail tip!
        twag = 0.06 * math.sin(t * 4.0)
        fox_tail = [(-0.22, 0.14), (-0.52, 0.22), (-0.70, 0.44 + twag), (-0.54, 0.50 + twag), (-0.34, 0.30), (-0.18, 0.24)]
        strokes.append(_poly_stroke([fxf(x, y) for x, y in fox_tail], fox_ora))
        strokes.append(_poly_stroke([fxf(-0.70, 0.44 + twag), fxf(-0.80, 0.56 + twag), fxf(-0.62, 0.56 + twag)], fox_wht))

        # Sitting fox body + sharp pointed ears + long pointy sly fox snout!
        head_bob = 0.025 * math.sin(t * 3.0)
        fox_body = [
            (-0.22, 0.00), (-0.24, 0.42), (-0.16, 0.78 + head_bob),
            (-0.26, 1.04 + head_bob), (-0.10, 0.90 + head_bob),  # back pointed fox ear!
            (0.02, 1.06 + head_bob), (0.10, 0.88 + head_bob),    # front pointed fox ear!
            (0.38, 0.76 + head_bob),                             # iconic long pointy fox snout!
            (0.14, 0.68 + head_bob), (0.18, 0.42), (0.20, 0.00), (-0.22, 0.00),
        ]
        strokes.append(_poly_stroke([fxf(x, y) for x, y in fox_body], fox_ora))

        # Fox's paw turning the crank handle of the rotisserie spit!
        crank_x = fx_c - 0.34 + 0.04 * math.cos(t * 2.4)
        crank_y = spit_y + 0.06 * math.sin(t * 2.4)
        strokes.append(_poly_stroke([fxf(0.14, 0.52), (crank_x, crank_y)], fox_ora))
        return strokes

    if scene_id == "graveyard_fireflies":
        # Magical twilight graveyard with crooked tombstones, a gnarled tree, crescent moon & bioluminescent fireflies!
        hill_blu = col(65, 95, 220)      # eerie twilight graveyard hill & fence
        stone_vio = col(155, 110, 245)   # mossy twilight stone tombstones & cross
        tree_blu = col(85, 130, 235)     # gnarled bare graveyard tree
        moon_silv = col(225, 238, 255)   # pale crescent moon
        fly_lime = col(175, 255, 45)     # authentic bioluminescent firefly yellow-green!
        fly_gold = col(255, 235, 65)     # warm firefly peak glow

        strokes: List[Stroke] = []

        # 1. Rolling graveyard hill silhouette
        hill = [
            (-0.92, -0.74), (-0.54, -0.62), (-0.12, -0.68),
            (0.28, -0.58), (0.66, -0.66), (0.92, -0.72),
        ]
        strokes.append(_poly_stroke(hill, hill_blu))

        # 2. Gnarled twisted bare tree arching on the left
        tree_trunk = [(-0.78, -0.68), (-0.74, -0.18), (-0.84, 0.24), (-0.64, 0.42)]
        branch_r = [(-0.74, -0.06), (-0.48, 0.22), (-0.36, 0.16)]
        branch_l = [(-0.80, 0.08), (-0.90, 0.34)]
        strokes.append(_poly_stroke(tree_trunk, tree_blu))
        strokes.append(_poly_stroke(branch_r, tree_blu))
        strokes.append(_poly_stroke(branch_l, tree_blu))

        # 3. Crooked old gravestones & a tilted gothic stone cross
        # Left arched tombstone (leaning slightly left)
        tomb1 = [(-0.44, -0.64), (-0.48, -0.34), (-0.38, -0.24), (-0.28, -0.32), (-0.26, -0.66)]
        strokes.append(_poly_stroke(tomb1, stone_vio))
        # Center tall gothic cross (tilted gently right)
        strokes.append(_poly_stroke([(0.04, -0.64), (0.10, -0.10)], stone_vio))
        strokes.append(_poly_stroke([(-0.04, -0.26), (0.22, -0.22)], stone_vio))
        # Right rounded tombstone (leaning right)
        tomb2 = [(0.42, -0.62), (0.44, -0.34), (0.54, -0.26), (0.64, -0.36), (0.60, -0.64)]
        strokes.append(_poly_stroke(tomb2, stone_vio))
        # Far-right mini crooked stone
        tomb3 = [(0.74, -0.68), (0.76, -0.48), (0.84, -0.48), (0.86, -0.70)]
        strokes.append(_poly_stroke(tomb3, hill_blu))

        # 4. Quiet pale crescent moon in upper-right sky
        mx, my, mr = 0.68, 0.60, 0.13
        m_out = [(mx + mr * math.cos(a), my + mr * math.sin(a))
                 for a in [-0.65 * math.pi + 1.30 * math.pi * k / 10.0 for k in range(11)]]
        p_t, p_b = m_out[-1], m_out[0]
        m_in = [(p_t[0] * (1.0 - k / 6.0) + p_b[0] * (k / 6.0) + mr * 0.58 * math.cos(0.5 * math.pi - (k / 6.0) * math.pi),
                 p_t[1] * (1.0 - k / 6.0) + p_b[1] * (k / 6.0)) for k in range(1, 6)]
        strokes.append(_poly_stroke(m_out + m_in + [m_out[0]], moon_silv))

        # 5. Dancing Bioluminescent Fireflies (Glühwürmchen!) drifting & organically blinking!
        # (x_c, y_c, x_amp, y_amp, fx, fy, blink_freq, phase)
        fireflies = [
            (-0.56, -0.18, 0.16, 0.14, 0.72, 0.95, 1.35, 0.0),
            (-0.24,  0.04, 0.20, 0.16, 0.61, 0.83, 1.10, 1.4),
            ( 0.02, -0.32, 0.18, 0.12, 0.85, 0.67, 1.55, 2.7),
            ( 0.28,  0.14, 0.22, 0.18, 0.54, 0.91, 1.25, 4.0),
            ( 0.52, -0.22, 0.16, 0.15, 0.78, 0.73, 1.45, 5.1),
            (-0.12,  0.42, 0.26, 0.14, 0.48, 0.79, 0.95, 2.1),
            ( 0.18,  0.46, 0.20, 0.16, 0.66, 0.58, 1.65, 3.5),
            (-0.42, -0.44, 0.14, 0.10, 0.92, 0.64, 1.30, 0.8),
        ]
        for idx, (xc, yc, xa, ya, fx, fy, bf, ph) in enumerate(fireflies):
            # Organic bioluminescent firefly blink: soft dark rest -> warm golden-lime glow pulse!
            glow = (0.5 + 0.5 * math.sin(t * bf + ph)) ** 2.6
            if glow < 0.14:
                continue
            gx = max(-0.90, min(0.90, xc + xa * math.sin(t * fx + ph)))
            gy = max(-0.62, min(0.84, yc + ya * math.cos(t * fy + ph * 1.3)))
            r = (0.018 + 0.036 * glow) * (1.0 + 0.25 * audio)
            fc = fly_gold if glow > 0.72 else fly_lime
            # Glowing firefly sparkle cross/orb
            strokes.append(line_stroke(gx - r, gy, gx + r, gy, fc[0], fc[1], fc[2]))
            strokes.append(line_stroke(gx, gy - r, gx, gy + r, fc[0], fc[1], fc[2]))
            if glow > 0.62:
                strokes.append(circle_stroke(gx, gy, r * 0.55, fc[0], fc[1], fc[2], segments=6))

        return strokes

    if scene_id == "pink_flamingo":
        # Hilarious groovy Pink Flamingo wearing cyan sunglasses, wobbling on one leg, switching legs & flapping!
        flam_pnk = col(255, 65, 190)    # vibrant neon flamingo pink
        flam_hot = col(255, 25, 145)    # bright hot-pink wing & crest feathers
        leg_ora = col(255, 130, 110)    # spindly salmon-coral flamingo legs
        beak_wht = col(250, 245, 255)   # iconic curved flamingo beak
        shades_cyn = col(0, 245, 255)   # cool late-night party sunglasses & water ripple!
        star_gld = col(255, 225, 45)    # disco sparkle

        gy = -0.76
        strokes: List[Stroke] = []

        # Shallow tropical water ripple right around his standing foot
        rip_r = 0.24 + 0.05 * math.sin(t * 4.5)
        ripple = [(rip_r * math.cos(a), gy + 0.05 * math.sin(a))
                  for a in [2.0 * math.pi * k / 14.0 for k in range(15)]]
        strokes.append(_poly_stroke(ripple, shades_cyn))

        # Funny balance wobble + switches which leg he stands on every ~2.8s!
        leg_flip = 1.0 if int(t / 2.8) % 2 == 0 else -1.0
        wobble = 0.20 * math.sin(t * 3.8) + 0.08 * math.sin(t * 9.0)
        hop = 0.04 * abs(math.sin(t * 5.2)) + 0.07 * audio
        body_x = 0.14 * math.sin(t * 3.8)
        body_y = -0.04 + hop
        sc = 0.58

        def bxf(px: float, py: float) -> Tuple[float, float]:
            rx, ry = _rot(px * sc, py * sc, wobble)
            return max(-0.94, min(0.94, body_x + rx)), max(-0.94, min(0.94, body_y + ry))

        # 1. One ridiculously long spindly STANDING LEG anchored to the water at (0, gy)!
        hip_x, hip_y = bxf(0.0, -0.14)
        knee_x = hip_x * 0.55 - 0.04 * leg_flip
        knee_y = (hip_y + gy) * 0.52
        strokes.append(_poly_stroke([
            (hip_x, hip_y), (knee_x, knee_y), (0.0, gy),
            (-0.07, gy - 0.02), (0.0, gy), (0.08, gy - 0.02),
        ], leg_ora))

        # 2. The OTHER leg tucked up awkwardly like a '4' (kick-dangles playfully on beat!)
        tuck_wiggle = 0.08 * math.sin(t * 8.0)
        strokes.append(_poly_stroke([
            bxf(0.06 * leg_flip, -0.14),
            bxf(0.32 * leg_flip, -0.34 + tuck_wiggle),
            bxf(0.02 * leg_flip, -0.52 + tuck_wiggle),
        ], leg_ora))

        # 3. Plump oval flamingo body + fluffy tail feathers
        body = [
            (-0.42, 0.06), (-0.30, 0.20), (0.04, 0.22), (0.30, 0.12),
            (0.34, -0.06), (0.14, -0.18), (-0.22, -0.16), (-0.42, -0.04),
            (-0.56, 0.02), (-0.42, 0.06),  # cheeky ruffled tail tuft!
        ]
        strokes.append(_poly_stroke([bxf(x, y) for x, y in body], flam_pnk))

        # 4. Wildly flapping balance wing (flaps faster when wobble gets big!)
        flap = math.sin(t * 11.0)
        w_y = 0.14 + 0.34 * flap
        wing = [(-0.14, 0.10), (-0.28, w_y), (0.06, w_y - 0.05), (0.14, 0.06)]
        strokes.append(_poly_stroke([bxf(x, y) for x, y in wing], flam_hot))

        # 5. Long elastic rubbery S-curved Flamingo Neck grooving to the beat!
        neck_sw = 0.16 * math.sin(t * 4.8)
        head_bob = 0.08 * math.cos(t * 4.8)
        hx, hy = 0.26 + neck_sw, 0.96 + head_bob
        neck = [
            (0.24, 0.12),
            (0.42 + neck_sw * 0.3, 0.36),
            (0.14 + neck_sw * 0.6, 0.68),
            (hx, hy),
        ]
        strokes.append(_poly_stroke([bxf(x, y) for x, y in neck], flam_pnk))

        # Head oval + iconic bent-down flamingo beak (squawking!) + COOL CYAN SUNGLASSES!
        head = [
            (hx - 0.10, hy), (hx - 0.04, hy + 0.12), (hx + 0.14, hy + 0.10),
            (hx + 0.18, hy - 0.02), (hx + 0.04, hy - 0.08), (hx - 0.10, hy),
        ]
        strokes.append(_poly_stroke([bxf(x, y) for x, y in head], flam_pnk))

        # Iconic downward-hooked flamingo beak opening in a cheeky squawk!
        sqk = 0.06 * abs(math.sin(t * 7.5))
        beak_top = [(hx + 0.16, hy + 0.04), (hx + 0.38, hy + 0.00), (hx + 0.42, hy - 0.18)]
        beak_bot = [(hx + 0.14, hy - 0.04), (hx + 0.30, hy - 0.08 - sqk), (hx + 0.36, hy - 0.20 - sqk)]
        strokes.append(_poly_stroke([bxf(x, y) for x, y in beak_top], beak_wht))
        strokes.append(_poly_stroke([bxf(x, y) for x, y in beak_bot], flam_hot))

        # Cool party sunglasses perched on his flamingo head!
        shades = [(hx - 0.02, hy + 0.05), (hx + 0.14, hy + 0.05), (hx + 0.12, hy - 0.01), (hx + 0.00, hy - 0.01), (hx - 0.02, hy + 0.05)]
        strokes.append(_poly_stroke([bxf(x, y) for x, y in shades], shades_cyn))

        # 2 twinkling disco sparkles around the grooving flamingo!
        for k, (sx, sy) in enumerate(((-0.62, 0.48), (0.64, 0.36))):
            sr = 0.055 * (0.55 + 0.45 * math.sin(t * 6.0 + k * 2.5))
            strokes.append(line_stroke(sx - sr, sy, sx + sr, sy, star_gld[0], star_gld[1], star_gld[2]))
            strokes.append(line_stroke(sx, sy - sr, sx, sy + sr, star_gld[0], star_gld[1], star_gld[2]))

        return strokes

    if scene_id == "machine_hall_rave":
        # Party people & animals dancing wildly inside an industrial SGMK machine hall under sweeping laser beams!
        steel_blu = col(70, 155, 255)    # industrial machine-hall girders & trusses
        gear_amb = col(255, 190, 35)     # spinning overhead machine gear
        beam_mag = col(255, 30, 220)     # sweeping rave beams from the ceiling
        beam_cyn = col(0, 245, 255)
        human1_c = col(0, 245, 255)      # dancing party person #1 (cyan)
        human2_c = col(50, 255, 95)      # dancing party person #2 (laser green)
        cat_pnk = col(255, 85, 200)      # dancing party cat/fox (neon pink)
        bunny_gld = col(255, 215, 55)    # dancing party bunny (golden amber)

        gy = -0.76
        beat = t * 6.6  # lively ~128 BPM dancefloor groove!
        bounce_a = abs(math.sin(beat))
        bounce_b = abs(math.cos(beat))
        strokes: List[Stroke] = []

        # 1. Industrial Machine Hall Architecture (outer walls + pitched steel roof girder!)
        hall_frame = [
            (-0.90, gy), (-0.90, 0.54), (-0.42, 0.84), (0.42, 0.84), (0.90, 0.54), (0.90, gy),
        ]
        strokes.append(_poly_stroke(hall_frame, steel_blu))
        strokes.append(_poly_stroke([(-0.90, 0.54), (0.0, 0.78), (0.90, 0.54)], steel_blu))

        # Spinning industrial machine-hall gear hanging in the upper center!
        g_pts = _gear_pts(0.0, 0.44, 0.12, 0.18, 6, t * 1.8)
        strokes.append(_poly_stroke(g_pts, gear_amb))

        # 2 Sweeping Club Laser Beams slicing down across the dancefloor from the roof girders!
        sw1 = 0.65 * math.sin(t * 2.2)
        sw2 = -0.65 * math.cos(t * 1.9)
        strokes.append(line_stroke(-0.42, 0.82, sw1, gy + 0.12, beam_mag[0], beam_mag[1], beam_mag[2]))
        strokes.append(line_stroke(0.42, 0.82, sw2, gy + 0.12, beam_cyn[0], beam_cyn[1], beam_cyn[2]))

        # Helper to draw a groovy dancing party person (compact 3 strokes!)
        def draw_dancer(cx: float, ph_off: float, dcol):
            ph = beat + ph_off
            b = 0.08 * abs(math.sin(ph)) + 0.07 * audio
            sway = 0.07 * math.sin(ph)
            arm_l = 0.16 * math.sin(ph)
            arm_r = -0.16 * math.sin(ph)
            by = gy + b
            strokes.append(circle_stroke(cx + sway * 0.5, by + 0.58, 0.075, dcol[0], dcol[1], dcol[2], segments=6))
            strokes.append(_poly_stroke([
                (cx - 0.11 + sway * 0.3, gy), (cx, by + 0.24), (cx + sway * 0.5, by + 0.50),
                (cx, by + 0.24), (cx + 0.11 - sway * 0.3, gy),
            ], dcol))
            strokes.append(_poly_stroke([
                (cx - 0.20, by + 0.64 + arm_l), (cx + sway * 0.4, by + 0.45), (cx + 0.20, by + 0.64 + arm_r),
            ], dcol))

        # 2. Party Person #1 (Far Left, grooving in electric cyan!)
        draw_dancer(-0.66, 0.0, human1_c)

        # 3. Dancing Party Cat/Fox (Center-Left, bouncing with pointy ears, paws up & wagging tail!)
        cx_cat = -0.22 + 0.04 * math.sin(beat * 0.5)
        cy_cat = gy + 0.09 * bounce_b + 0.06 * audio
        w_cat = 0.08 * math.sin(beat)
        cat_sil = [
            (cx_cat - 0.12, gy), (cx_cat - 0.10, cy_cat + 0.36),
            (cx_cat - 0.14, cy_cat + 0.52), (cx_cat - 0.04, cy_cat + 0.42),
            (cx_cat + 0.04, cy_cat + 0.42), (cx_cat + 0.14, cy_cat + 0.52),
            (cx_cat + 0.10, cy_cat + 0.36), (cx_cat + 0.12, gy),
        ]
        strokes.append(_poly_stroke(cat_sil, cat_pnk))
        strokes.append(_poly_stroke([
            (cx_cat - 0.22, cy_cat + 0.32 + w_cat), (cx_cat - 0.10, cy_cat + 0.24),
            (cx_cat + 0.10, cy_cat + 0.24), (cx_cat + 0.22, cy_cat + 0.32 - w_cat),
        ], cat_pnk))

        # 4. Party Person #2 (Center-Right, jumping & pumping fists in laser green!)
        draw_dancer(0.22, math.pi * 0.65, human2_c)

        # 5. Dancing Party Bunny (Far Right, tall flopping bunny ears hopping wildly in golden amber!)
        bx = 0.66 + 0.04 * math.cos(beat * 0.5)
        by = gy + 0.12 * bounce_a + 0.07 * audio
        ear_sw = 0.07 * math.sin(beat * 1.5)
        strokes.append(circle_stroke(bx, by + 0.18, 0.13, bunny_gld[0], bunny_gld[1], bunny_gld[2], segments=6))
        # Bunny head + both flopping tall ears in one crisp stroke!
        strokes.append(_poly_stroke([
            (bx - 0.08, by + 0.32), (bx - 0.08, by + 0.44),
            (bx - 0.11 + ear_sw, by + 0.72), (bx - 0.02, by + 0.46),
            (bx + 0.02, by + 0.46), (bx + 0.11 - ear_sw, by + 0.72),
            (bx + 0.08, by + 0.44), (bx + 0.08, by + 0.32), (bx - 0.08, by + 0.32),
        ], bunny_gld))
        strokes.append(_poly_stroke([
            (bx - 0.19, by + 0.28 - ear_sw), (bx - 0.11, by + 0.20),
            (bx + 0.11, by + 0.20), (bx + 0.19, by + 0.28 + ear_sw),
        ], bunny_gld))

        return strokes

    if scene_id == "omega_attraktor":
        # Live tribute visual for Omega Attraktor's modular synth set @ Ponyhof34!
        # Bottom: Synth artist tweaking knobs at a glowing modular rig + live synth scope wave
        # Top: Rotating 3D psychedelic Strange Attractor orbit + pulsing Greek Ω (Omega) symbol!
        def psy(h_val: float) -> Tuple[int, int, int]:
            h = h_val % 1.0
            r_raw = max(0.0, min(1.0, abs(h * 6.0 - 3.0) - 1.0)) * 255.0
            g_raw = max(0.0, min(1.0, 2.0 - abs(h * 6.0 - 2.0))) * 255.0
            b_raw = max(0.0, min(1.0, 2.0 - abs(h * 6.0 - 4.0))) * 255.0
            return col(r_raw, g_raw, b_raw)

        synth_cyn = col(0, 245, 255)
        artist_wht = col(240, 248, 255)
        omega_gld = col(255, 215, 45)
        beat = t * 6.4
        pulse = 1.0 + 0.16 * audio

        strokes: List[Stroke] = []

        # --- 1. PSYCHEDELIC 3D STRANGE ATTRACTOR (Double-lobe chaotic butterfly orbit overhead!) ---
        # Smooth continuous 3D chaotic double-scroll trajectory rotating in 3D behind the artist!
        yaw = t * 0.65
        cy, sy = math.cos(yaw), math.sin(yaw)
        attr_segs = 56
        attr_pts: Stroke = []
        for i in range(attr_segs + 1):
            u = (2.0 * math.pi * i) / attr_segs
            # Parametric chaotic double-scroll strange-attractor curve (smooth, fast, hypnotic!)
            a = u + t * 0.9
            x3 = 0.68 * math.sin(a) + 0.24 * math.sin(3.0 * a - t * 1.4)
            y3 = 0.26 * math.sin(2.0 * a + 0.5 * math.sin(t * 0.8)) + 0.14 * math.cos(5.0 * a + t * 1.1)
            z3 = 0.36 * math.cos(a) * math.sin(2.0 * a)
            # 3D Y-rotation + perspective projection into upper hall backdrop (cy = +0.34)
            rx = x3 * cy + z3 * sy
            rz = -x3 * sy + z3 * cy
            persp = 2.2 / (2.6 - rz)
            px = max(-0.92, min(0.92, rx * persp * 0.82 * pulse))
            py = max(-0.20, min(0.90, 0.36 + y3 * persp * 0.88 * pulse))
            cr, cg, cb = psy(t * 0.28 + i / float(attr_segs) * 1.5)
            attr_pts.append((px, py, cr, cg, cb))
        strokes.append(attr_pts)

        # --- 2. GLOWING PULSING GREEK OMEGA 'Ω' RIGHT IN THE HEART OF THE ATTRACTOR! ---
        osc = 0.22 * (0.92 + 0.10 * math.sin(beat) + 0.18 * audio)
        ocy = 0.34
        om_pts = [(-1.05, -0.70), (-0.42, -0.70), (-0.42, -0.46)]
        for k in range(11):
            ang = -math.pi * 0.72 + (math.pi * 1.44 * (10 - k) / 10.0)
            # Arch over the top from left -> top -> right
            ang = math.pi * 1.25 - (math.pi * 1.50 * k / 10.0)
            om_pts.append((0.78 * math.cos(ang), 0.10 + 0.78 * math.sin(ang)))
        om_pts.extend([(0.42, -0.46), (0.42, -0.70), (1.05, -0.70)])
        om_col = omega_gld if int(t * 4) % 2 == 0 else psy(t * 0.4 + 0.5)
        strokes.append(_poly_stroke([(x * osc, ocy + y * osc) for x, y in om_pts], om_col))

        # --- 3. OMEGA ATTRAKTOR LIVE BEHIND HIS MODULAR SYNTHESIZER RIG (Bottom Foreground!) ---
        # Head bobbing intently to the synth groove
        hbob = 0.045 * abs(math.sin(beat)) + 0.05 * audio
        hsway = 0.05 * math.sin(beat * 0.5)
        # Head + headphones silhouette!
        strokes.append(circle_stroke(hsway, -0.14 - hbob, 0.10, artist_wht[0], artist_wht[1], artist_wht[2], segments=8))
        # Shoulders + both arms reaching down & actively tweaking modular synth knobs!
        lk_x = -0.34 + 0.12 * math.sin(t * 4.2)
        rk_x = 0.34 + 0.12 * math.cos(t * 3.7)
        lk_y = -0.50 + 0.04 * math.sin(t * 9.0)
        rk_y = -0.50 + 0.04 * math.cos(t * 8.5)
        strokes.append(_poly_stroke([
            (lk_x, lk_y), (-0.28, -0.32 - hbob * 0.5),
            (hsway, -0.26 - hbob * 0.7),
            (0.28, -0.32 - hbob * 0.5), (rk_x, rk_y),
        ], artist_wht))

        # Angled Modular Eurorack Synthesizer Table across the bottom!
        desk = [(-0.74, -0.84), (-0.64, -0.46), (0.64, -0.46), (0.74, -0.84), (-0.74, -0.84)]
        strokes.append(_poly_stroke(desk, synth_cyn))

        # Live dancing Synthesizer Oscillator Waveform right across the front of the modular rig!
        w_pts: Stroke = []
        w_segs = 18
        for i in range(w_segs + 1):
            wx = -0.58 + (1.16 * i / w_segs)
            wy = -0.66 + (0.09 + 0.08 * audio) * math.sin(wx * 11.0 + t * 14.0) * math.cos(wx * 3.0 - t * 4.0)
            cr, cg, cb = psy(t * 0.5 + i / float(w_segs))
            w_pts.append((wx, wy, cr, cg, cb))
        strokes.append(w_pts)

        return strokes

    if scene_id == "polytope_4d":
        # True 4D Regular Polytopes rotating in 4D space -> projected into 3D -> 2D,
        # with the 4th-dimensional coordinate W encoded directly into live color along every edge!
        # Cycles smoothly every ~7s: 16-Cell {3,3,4} -> Tesseract {4,3,3} -> 5-Cell {3,3,3}
        def w_to_color(w_val: float) -> Tuple[int, int, int]:
            # Map 4th dimension w in [-1.2 .. +1.2] smoothly across a rich 4D depth color ramp:
            # Far kata (-w): Deep Blue -> Cyan -> Acid Green -> Gold -> Hot Magenta (+w near ana)
            u = max(0.0, min(1.0, (w_val + 1.15) / 2.30))
            stops = [
                (45, 75, 255),    # -W: deep cosmic sapphire
                (0, 235, 255),    # -W/2: electric cyan
                (60, 255, 110),   # W=0: 3D hyperplane emerald-lime
                (255, 215, 40),   # +W/2: warm radiant gold
                (255, 30, 200),   # +W: hot ana magenta
            ]
            pos = u * (len(stops) - 1)
            i0 = min(len(stops) - 2, int(pos))
            f = pos - i0
            c0, c1 = stops[i0], stops[i0 + 1]
            return col(
                c0[0] + (c1[0] - c0[0]) * f,
                c0[1] + (c1[1] - c0[1]) * f,
                c0[2] + (c1[2] - c0[2]) * f,
            )

        # Six 4D plane rotations (smoothly sweeping through all 4D degrees of freedom!)
        rots = [
            (0, 3, t * 0.72),  # X-W (4D inside-out turn)
            (1, 3, t * 0.48),  # Y-W
            (2, 3, t * 0.37),  # Z-W
            (0, 2, t * 0.54),  # X-Z (3D spin)
            (1, 2, t * 0.31),  # Y-Z (3D tilt)
        ]
        rot_cs = [(a, b, math.cos(ang), math.sin(ang)) for a, b, ang in rots]
        sc = 0.86 * (1.0 + 0.10 * audio)

        def proj_4d(v4: Tuple[float, float, float, float]) -> Tuple[float, float, float]:
            v = list(v4)
            for a, b, cs, sn in rot_cs:
                va, vb = v[a], v[b]
                v[a] = va * cs - vb * sn
                v[b] = va * sn + vb * cs
            w_coord = v[3]
            # 4D -> 3D perspective projection
            p4 = 1.95 / (2.75 - w_coord)
            x3, y3, z3 = v[0] * p4, v[1] * p4, v[2] * p4
            # 3D -> 2D perspective projection
            p3 = 2.15 / (3.15 - z3)
            px = max(-0.92, min(0.92, x3 * p3 * sc))
            py = max(-0.92, min(0.92, y3 * p3 * sc))
            return px, py, w_coord

        poly_idx = int(t / 7.0) % 3
        verts4: List[Tuple[float, float, float, float]] = []
        edges: List[Tuple[int, int]] = []

        if poly_idx == 0:
            # --- 16-CELL {3,3,4} (4D Orthoplex / Hyperoctahedron: 8 vertices, 24 edges) ---
            s = 1.12
            verts4 = [
                ( s, 0, 0, 0), (-s, 0, 0, 0),
                ( 0, s, 0, 0), ( 0,-s, 0, 0),
                ( 0, 0, s, 0), ( 0, 0,-s, 0),
                ( 0, 0, 0, s), ( 0, 0, 0,-s),
            ]
            # Every vertex connects to all others except its antipodal opposite (i ^ 1)
            for i in range(8):
                for j in range(i + 1, 8):
                    if (i ^ 1) != j:
                        edges.append((i, j))
        elif poly_idx == 1:
            # --- 8-CELL / TESSERACT {4,3,3} (4D Hypercube: 16 vertices, 32 edges) ---
            s = 0.68
            for i in range(16):
                verts4.append((
                    s if (i & 1) else -s,
                    s if (i & 2) else -s,
                    s if (i & 4) else -s,
                    s if (i & 8) else -s,
                ))
            for i in range(16):
                for bit in (1, 2, 4, 8):
                    j = i ^ bit
                    if j > i:
                        edges.append((i, j))
        else:
            # --- DUAL COMPOUND 5-CELL {3,3,3} (Two interlocked 4D Hypertetrahedra: 10 verts, 20 edges!) ---
            r5 = 0.92
            base5 = [
                ( 1.0,  1.0,  1.0, -0.45),
                ( 1.0, -1.0, -1.0, -0.45),
                (-1.0,  1.0, -1.0, -0.45),
                (-1.0, -1.0,  1.0, -0.45),
                ( 0.0,  0.0,  0.0,  1.55),
            ]
            # Normalize & add its antipodal dual 5-cell for dramatic 4D symmetry!
            for sign in (1.0, -1.0):
                for vx, vy, vz, vw in base5:
                    nrm = math.sqrt(vx * vx + vy * vy + vz * vz + vw * vw)
                    verts4.append((sign * r5 * vx / nrm, sign * r5 * vy / nrm, sign * r5 * vz / nrm, sign * r5 * vw / nrm))
            for base_off in (0, 5):
                for i in range(5):
                    for j in range(i + 1, 5):
                        edges.append((base_off + i, base_off + j))

        # Project all 4D vertices to (x2d, y2d, w_4d)
        pverts = [proj_4d(v) for v in verts4]

        # Build strokes with true per-vertex W-dimension color gradients along every edge!
        # Chain connected edges greedily into longer paths to minimize blanking & maximize FPS!
        unused = set(range(len(edges)))
        adj: Dict[int, List[int]] = {i: [] for i in range(len(verts4))}
        for ei, (a, b) in enumerate(edges):
            adj[a].append(ei)
            adj[b].append(ei)

        strokes: List[Stroke] = []
        while unused:
            # Start a chain at any unused edge
            start_e = next(iter(unused))
            unused.remove(start_e)
            a, b = edges[start_e]
            chain = [a, b]
            # Extend forward
            cur = b
            while True:
                nxt_e = next((ei for ei in adj[cur] if ei in unused), None)
                if nxt_e is None:
                    break
                unused.remove(nxt_e)
                ea, eb = edges[nxt_e]
                cur = eb if ea == cur else ea
                chain.append(cur)

            st: Stroke = []
            for vi in chain:
                px, py, wv = pverts[vi]
                cr, cg, cb = w_to_color(wv)
                st.append((px, py, cr, cg, cb))
            strokes.append(st)

        return strokes

    # Default / "text" scene (clean centered text only, no outer corner brackets)
    text = custom_text.strip() or "SGMK\nX-MAS"
    color_cycle = [green, white, cyan, amber, red]
    tcol = color_cycle[int(t * 0.45) % len(color_cycle)]
    bob_y = 0.03 * math.sin(t * 2.2)
    return render_text_strokes(text, tcol, cx=0.0, cy=bob_y, max_width=1.48, max_height=0.58)
