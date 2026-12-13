# ■ SGMK X-MAS UMTRUNK 2026 — Helios ILDA Laser Show

**Live GitHub Pages Gallery (all 46 animated laser visuals):**  
👉 **https://sgmk.github.io/LaserShow-Xmas2026/**

Built live during the **SGMK X-MAS UMTRUNK 2026** (12–13 December 2026 @ **Ponyhof34**, Zürich) for a **Helios Laser DAC** (`1209:e500`) on Ubuntu — featuring a synchronized **Rich true-color Terminal CLI** (with live Braille CRT vector preview), an **HTML/WebSocket Control Deck** for laptop & phone control over Wi-Fi, **zero-restart hot-reloading** of scenes, and **46 live-prompted vector laser visuals** created on the fly throughout the night.

![SGMK X-Mas Umtrunk 2026 Showreel](gifs/00_SGMK_XMAS_2026_SHOWREEL.gif)

---

## Features

- **Dual Synchronized Interfaces:**
  - **Rich Terminal CLI** (`sgmk_laser.py`) with true-color Unicode Braille CRT preview & single-keypress controls
  - **HTML Web Deck** (`web_ui.html`) served over `aiohttp` + WebSockets on port `8080` (works on phones/tablets on LAN)
- **Zero-Restart Hot-Reload:** Edit or add visuals in `scenes.py` while the laser is live — `laser_engine.py` automatically reloads every ~0.45s without dropping the USB DAC or blanking the show.
- **Projector Calibration:** Persisted in `projector_config.json` (`invert_x`, `invert_y`, `swap_rb`, per-channel R/G/B white-balance trims, scan rate `12–45 kpps`, scan size, and flicker↔sharpness density slider).
- **Bidirectional Stroke Optimizer:** Greedy nearest-neighbor stroke sorting & reversal cuts point counts ~40–50% for smooth `40–120+ fps` flicker-free scanning.
- **Audio Reactivity:** Optional PipeWire/PulseAudio envelope tracking via `parec`.
- **Offline Laser-Bloom GIF Exporter:** `export_gifs.py` renders glowing CRT neon GIFs + a compilation showreel & HTML gallery.

---

## Setup on Ubuntu / Linux

### 1. System Dependencies & USB Permissions (`udev`)
```bash
sudo apt-get update && sudo apt-get install -y libusb-1.0-0-dev g++ git python3-aiohttp python3-rich python3-numpy python3-pil

echo 'SUBSYSTEM=="usb", ENV{DEVTYPE}=="usb_device", ATTRS{idVendor}=="1209", ATTRS{idProduct}=="e500", MODE="0660", GROUP="plugdev", TAG+="uaccess"' | sudo tee /etc/udev/rules.d/70-helios-dac.rules
sudo udevadm control --reload-rules && sudo udevadm trigger
```
*(Unplug and replug the Helios DAC.)*

### 2. Build `libHeliosDacAPI.so` from `Grix/helios_dac`
```bash
git clone --depth 1 https://github.com/Grix/helios_dac.git
g++ -std=c++14 -O2 -fPIC -shared \
  -Ihelios_dac/sdk/cpp -I/usr/include/libusb-1.0 \
  helios_dac/sdk/cpp/shared_library/HeliosDacAPI.cpp \
  helios_dac/sdk/cpp/HeliosDac.cpp \
  helios_dac/sdk/cpp/idn/idn.cpp \
  helios_dac/sdk/cpp/idn/idnServerList.cpp \
  helios_dac/sdk/cpp/idn/plt-posix.cpp \
  -lusb-1.0 -lpthread -o libHeliosDacAPI.so
```

### 3. Run the Laser Deck
```bash
# Launch BOTH Rich Terminal CLI + HTML Web UI (starts in safe STANDBY/BLACKOUT):
./sgmk_laser.py

# Headless Web UI only:
./sgmk_laser.py --web-only --port 8080

# Simulator mode (no DAC required):
./sgmk_laser.py --sim
```

Open **`http://localhost:8080`** (or `http://<your-lan-ip>:8080` from a phone) and press **Space** / click **ARM** once the projector is safely aimed above head height.

---

## Calibration & Diagnostics

- **No-beam USB probe:** `python3 test_helios.py --pattern none`
- **5-stage low-brightness diagnostic:** `python3 diagnose_laser.py --test all --invert-x --brightness 50`
- **White-balance calibration:** `python3 calibrate_white.py --mode white`
- **Export neon GIFs:** `./export_gifs.py` (or `./export_gifs.py --skip-existing` to only render newly added scenes)

See [NOTES.md](NOTES.md) for full hardware calibration findings and [PROMPTS.md](PROMPTS.md) for the complete verbatim prompt log from the night.

---

*Created by SGMK (Schweizerische Gesellschaft für Mechatronische Kunst) @ Ponyhof34, Zürich — December 2026.*
