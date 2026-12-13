# SGMK X-Mas Umtrunk 2026 — Helios ILDA Laser Show (`NOTES.md`)

**Date:** 12–13 Dec 2026  
**Event:** SGMK X-MAS UMTRUNK 2026 @ Ponyhof34, Zürich  
**Workspace:** `/home/dusjagr/Documents/SGMK/LaserShow`

---

## 1. Hardware & Projector Calibration (Verified)

- **DAC:** Helios Laser DAC USB (`1209:e500`, `Helios 808923186`, firmware `v5`, native 12-bit XY / 8-bit RGBI).
- **Linux USB Permissions:** Existing udev rule `/etc/udev/rules.d/011_heliosdac.rules` (`MODE="0660", GROUP="plugdev"`) works without `sudo`.
- **Shared Library:** Compiled locally from official `Grix/helios_dac` SDK into `libHeliosDacAPI.so` (`g++ -std=c++14 -O2 -fPIC -shared ... -lusb-1.0 -lpthread`).
- **Discovered Projector Quirks (saved in `projector_config.json`):**
  - **X-axis mirrored:** `invert_x: true` fixes horizontal mirroring (`invert_y: false`).
  - **Red & Blue ILDA pins swapped:** `swap_rb: true` maps logical RGB cleanly to physical diodes.
  - **Analog White Balance:** `R: 1.00, G: 0.5833, B: 0.50` (`white_reference_rgb: [120, 70, 60]`) produces neutral white (red diode is dimmer per mW than blue/green).
  - **Galvo Headroom:** Runs cleanly at `23–33 kpps` (UI slider supports `12–45 kpps`); bidirectional nearest-neighbor stroke sorting + adjustable `density` (`0.0–1.0`) keeps complex scenes at `40–120+ fps`.
- **Python Environment Note:** Use `/usr/bin/python3` (shebang in `sgmk_laser.py` and `export_gifs.py`), which has `aiohttp`, `rich`, `numpy`, and `PIL` preinstalled. Always shut down gracefully (`q` or `SIGTERM`, not `SIGKILL`) so `CloseDevices()` releases the Helios USB control endpoint cleanly.

---

## 2. Architecture & File Map

| File | Purpose |
|---|---|
| `sgmk_laser.py` | Unified launcher: **Rich true-color Terminal TUI** (with live Unicode Braille CRT preview & single-key hotkeys) + synced **`aiohttp` HTTP/WebSocket server** (`0.0.0.0:8080`). |
| `web_ui.html` | SGMK Constructivist / CRT oscilloscope browser UI (desktop & mobile LAN control, live `<canvas>` preview, scene pads, program cues, hardware & white-balance sliders, instant blackout). |
| `laser_engine.py` | Thread-safe real-time Helios DAC output loop, auto USB reconnect (`-1000`/`-5007`), **live hot-reloading of `scenes.py` (~0.45s polling)**, `projector_config.json` persistence, optional `parec` audio reactivity, and `cue_loop` / `auto_mode`. |
| `scenes.py` | **46 animated vector scenes**, single-stroke ILDA font (`A–Z`, `0–9`, punctuation), and Ponyhof34 program cues (`SGMK X-MAS`, `PONYHOF34`, `BLINKESHIT`, `RACLETTE 19:30`, `FOOBAR 20:30`, `LEAN 22:00`, `STAHL 23:00`, `OMEGA ATTRAKTOR`). |
| `helios_utils.py` | `ctypes` wrapper around `libHeliosDacAPI.so`, normalized coordinate mapping (`invert_x/y`, `swap_rb`), bidirectional nearest-neighbor stroke optimizer, and safe blanking/dwell compiler. |
| `projector_config.json` | Persisted orientation, RGB swap, white-balance trims, default PPS, scale, and density. |
| `test_helios.py` | Minimal safe USB probe (`--pattern none`) and low-power `circle`/`square` test script. |
| `diagnose_laser.py` | 5-stage low-brightness diagnostic suite (brightness ramp, RGB trio, white convergence, orientation `F`, mini ILDA calibration). |
| `calibrate_white.py` | Numbered white-balance preset sweeper & config saver. |
| `export_gifs.py` | Offline neon laser-bloom GIF exporter + showreel builder (does not touch the DAC). |
| `gifs/` | **47 animated GIFs** (`00_SGMK_XMAS_2026_SHOWREEL.gif` + `01`–`46`) + `gifs/index.html` local browser gallery. |
| `helios_dac/` | Shallow clone of `https://github.com/Grix/helios_dac`. |

---

## 3. Quick-Start Commands

```bash
cd /home/dusjagr/Documents/SGMK/LaserShow

# Launch BOTH Rich Terminal CLI + HTML Web UI (starts in safe STANDBY/BLACKOUT):
./sgmk_laser.py

# Headless Web UI only (bind 0.0.0.0:8080 for LAN phones/laptops):
./sgmk_laser.py --web-only --port 8080

# Simulator mode (no Helios DAC attached):
./sgmk_laser.py --sim

# Re-export all scene GIFs + updated showreel (offline, safe during live show):
./export_gifs.py
```

- **Web UI:** `http://localhost:8080` (or `http://<laptop-lan-ip>:8080` from any phone on the same Wi-Fi; at Ponyhof34: `http://192.168.1.82:8080`).
- **Live Hot-Reload Workflow:** Edit or add scenes in `scenes.py` while `sgmk_laser.py` is running — `laser_engine.py` reloads automatically within ~0.5s with zero downtime, and new scene pads appear live in both the Web UI and Rich CLI.
- **CLI Hotkeys:** `SPACE` Arm/Blackout · `1–9, 0` Scenes · `c` Next Cue · `l` Loop All Texts · `m` Type Custom Text · `[/]` Brightness · `-/+` Size · `{/}` PPS · `d/D` Density · `,/.` Speed · `a` Auto-Show · `v` Audio Reactive · `x/y/b` Flip X/Y / Swap R↔B · `s` Save Config · `q` Quit & Blank.

---

## 4. All 46 Laser Scenes (`scenes.py`)

1. `sgmk_mark` — SGMK Swiss Constructivist emblem + rotating gear
2. `xmas_tree` — Flyer green CRT oscilloscope X-mas tree + twinkling star & ornaments
3. `mecha_bot` — Antler scrap-metal robot + blinking LED eyes + sawtooth synth mouth
4. `snowflake` — Spinning calibrated white/cyan 6-fold snowflake
5. `gears` — Interlocking counter-rotating mechatronic cogwheels
6. `lissajous` — Evolving modular synth XY Lissajous waves
7. `tunnel` — Spinning rave vortex polygons
8. `text` — Clean centered live text / Ponyhof34 program cues (no outer corner brackets)
9. `pony` — Kawaii pastel pink/pearl-white/lavender galloping Ponyhof34 rainbow pony + sparkles
10. `hearts` — Swarm of 6 pulsing kawaii flying hearts
11. `unicorns` — Two kawaii unicorns galloping over a 3-band pastel rainbow arch
12. `underworld` — 3-episode Christmas Underworld: Krampus in Santa hat, Höllenfeuer tree + pentagram, Rauhnächte portal
13. `rudolph` — Rudolph the Red-Nosed Reindeer triple hurdle jump
14. `elephant_falls` — Cascading waterfall + cliff-diving elephant + giant splash & snorkel trunk
15. `hippo_unicorn` — Chubby flying lavender hippo (wings + golden horn) soaring with a flying unicorn
16. `triceratops` — Green Triceratops nibbling sugarcane while fleeing a scrolling prairie
17. `moonset` — 11 twinkling stars, shooting star, and crescent moon setting behind mountains
18. `mario_dance` — Super Mario dancing on a warp pipe + spinning gold coin & bouncing star
19. `la_linea` — Authentic Cavandoli *La Linea* whistling walk, scolding at ground gap, and leap
20. `mosquito_strobe` — ~11 Hz strobe spiral with erratic buzzing *Stechmücke*
21. `mario_memorial` — Serene 3-part memorial tribute for Mario Purkathofer (1974–2026)
22. `concert_show` — 5-phase festival aerial beams (Liquid Sky, 9-beam fan, cone tunnel, double helix, arena drop)
23. `water_waves` — Falling teardrops, expanding 3D ripple rings, rolling ocean waves & leaping dolphin
24. `outrun` — 1986 Synthwave sliced sunset, wireframe cyan mountains & rushing 3D neon grid
25. `star_wars` — Atari 1983 XY vector arcade homage: 3D TIE Fighter dogfight, Death Star Trench Run & explosion
26. `chocolate` — Swiss chocolate bar in red cross wrapper with snapping floating square
27. `squirrel_sun` — Squirrel on a branch calling out with sound waves to a smiling sun
28. `nonexistent_world` — Psychedelic morphing 4D hyper-portal & mirrored floating alien horizons
29. `eternal_warp` — Visual Shepard-Risset eternal acceleration starfield & twisted wormhole
30. `eng_dead` — 3-slide programmer roast (`ENGINEERING IS DEAD`, `RIP CODERS`, `JUST PROMPT LOL!`)
31. `moose_candle_tree` — Broadleaf oak tree filled with 7 flickering Christmas candles + moose
32. `kinetic_stripes` — 8 open architectural stripes (horizontal & vertical, inside↔outside)
33. `snake_arcade` — Autonomous retro arcade Snake chasing & eating glowing snacks
34. `pink_panther` — *The Pink Phink* homage: tiptoe prowl, pawprints, jazz note & painting the blue wall pink
35. `cube_6d` — True 6D Hexeract rotating across 6 planes (`6D → 2D`) with 4 color-coded hyper-cells
36. `silly_doodle` — Cheeky animated notebook doodle
37. `clitoris_3d` — 3D rotating anatomical rainbow clitoris wishbone sculpture
38. `rocket_moon` — Retro rocket launching through stars, landing on the cratered Moon & raising a flag
39. `sleeping_rose` — Gently breathing drooping rose with closed sleeping lashes & floating `Z z z`
40. `moire_grids` — Overlapping dense `4×4` & `5×5` grids slowly scaling at incommensurate rates
41. `fox_bbq` — Sly fox in the forest turning a rotisserie chicken over a crackling campfire
42. `graveyard_fireflies` — Twilight graveyard with crooked tombstones, gnarled tree & bioluminescent fireflies
43. `pink_flamingo` — Groovy neon-pink flamingo in cyan sunglasses wobbling & switching legs
44. `machine_hall_rave` — Party people & animals dancing inside a steel-truss machine hall under rave lasers
45. `omega_attraktor` — Live modular synth performer behind Eurorack rig + 3D psychedelic strange attractor & `Ω`
46. `polytope_4d` — 4D regular polytopes (16-Cell, Tesseract, Dual 5-Cell) with 4th dimension `W` encoded in live color

---

## 5. Next / Follow-Up Ideas

- **Refresh Showreel & Gallery:** All 46 scenes (`01–46`) are exported in `gifs/`, `00_SGMK_XMAS_2026_SHOWREEL.gif` (`460 frames`), and `gifs/index.html`. If you add new scenes later, run `./export_gifs.py --skip-existing` to render only the new GIFs and update the showreel + gallery in a few seconds.
- **Audio Reactivity Tuning:** Pair `parec` with a dedicated line-in / mixer tap for tighter beat-sync on `concert_show`, `omega_attraktor`, `machine_hall_rave`, and `eternal_warp`.
- **Real MAME Vector Games:** Explore piping real MAME vector ROMs (*Star Wars*, *Tempest*, *Asteroids*) to the Helios DAC via `lase_mame` / `vmmenu`.
