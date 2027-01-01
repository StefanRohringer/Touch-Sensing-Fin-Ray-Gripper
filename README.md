# Touch-Sensing Fin-Ray Gripper for Robot Arms

[![CI](https://github.com/StefanRohringer/Touch-Sensing-Fin-Ray-Gripper/actions/workflows/ci.yml/badge.svg)](https://github.com/StefanRohringer/Touch-Sensing-Fin-Ray-Gripper/actions/workflows/ci.yml) [![Release](https://img.shields.io/github/v/release/StefanRohringer/Touch-Sensing-Fin-Ray-Gripper)](https://github.com/StefanRohringer/Touch-Sensing-Fin-Ray-Gripper/releases/latest)

**Soft 3D-printed fingers that feel what they grip. Open hardware.**

<p align="center">
  <img src="bilder/spot.gif" width="100%" alt="Widescreen showcase of Symmetrically Tapered 1-Piece Fin-Ray V2.0-A: 2 solid TPU fingers with decoupled magnet domes and 4x 3D Hall sensors feeling form closure, hardness, lateral position, contact height, tilt torque, 1.8 mm flat parts, side collisions, and 0 mm touchdown stacking">
</p>
<p align="center">
  <sub>Full-HD 1080p video: <a href="bilder/spot_v2a.mp4"><code>bilder/spot_v2a.mp4</code></a> · Build &amp; Tactile Guide (EN): <a href="druck/GUIDE_V2.0A.md"><code>druck/GUIDE_V2.0A.md</code></a> · Anleitung (DE): <a href="druck/ANLEITUNG_V2.0A.md"><code>druck/ANLEITUNG_V2.0A.md</code></a></sub>
</p>

Gripper fingers with a 3D magnetic sense of touch, built for the Seeed reBot DevArm B601-DM (mounting directly on the stock Seeed jaw hole pattern). With the **V2.0-A Symmetrically Tapered 1-Piece Fin-Ray upgrade (`28.04 → 15.00 mm`)**, the gripper uses **only 2 heavy-duty, solid 1-piece soft TPU fingers** while keeping **all 4 3-axis magnetometers** (Adafruit MLX90393) on the unchanged **`Basis_V1.8.1_PLA`**. Resting 100% flat on one `4.27°` continuous side plane (`Z = 0`, continuous tear-proof XY perimeters), each finger features `10×` progressively graded `20.5°` Fin-Ray ribs (`1.62 → 1.24 mm`), `6×` fine fingertip micro-grippen, and a **free-standing, strain-decoupled magnet dome (`1.70 mm` decoupling channel)** on an anti-snag `1.90 mm` parallel-leaf-spring suspension (`L1`/`L2` left, `R1`/`R2` right). (The classic split twin lamellae `V1.6-N` and `W2c` fingernail variant remain included.)

```
PC ──USB── Pico (RP2040) ──I2C── hub ──┬── L1  left finger, lamella 1
                                       ├── L2  left finger, lamella 2
                                       ├── R1  right finger, lamella 1
                                       └── R2  right finger, lamella 2
```

## What it can do

- **Feels form closure & material hardness.** All four channels (`L1, L2, R1, R2`) report 3-axis magnetic deflection independently — confirming real part capture instead of guessing from jaw width, and estimating part stiffness (`µT/mm` while closing) plus slip during lifting.
- **Locates off-center parts & contact height without a center gap (V2.0-A Yaw Torsion & Decoupled Magnet Dome).** Thin pins, wires, or edges never slip into a slit: off-center loads elastically yaw the TPU parallel-spring suspension between front (`L1/R1`) and rear (`L2/R2`) magnets, while the decoupled magnet dome cleanly resolves **contact height** (`ΔBy/ΔBx` tip vs. base pitch).
- **Senses part skew & external lever torques.** Differential cross-patterns (`L1 > L2` while `R2 > R1`) reveal tilted grasps or external torques acting on held tools during assembly.
- **Probes table surfaces & scoops flat parts (`≥ 1.5–1.8 mm`).** The `15.0 mm` tapered solid wedge tip with **`6×` fine micro-grippen** and crisp scooping lip acts as a tactile Z-probe on contact and picks small parts, thin PCBs, or glossy/black/transparent objects where depth cameras fail.
- **3D outer side-collision guard (`~seite`).** Full 3-axis Hall vectors separate inward gripping pressure from lateral collisions when entering narrow bins or grazing neighboring objects.
- **Zero-drop placement & stacking (`0.0 mm` touchdown).** Upward reaction shear when a held part touches a table or fragile stack rotates the 3D magnetic vector immediately — enabling gentle, feel-triggered release with 0 mm drop height.
- **Swappable tips & adaptable base.** Variant **V2.0-A** (symmetrically tapered 1-piece finger, [`druck/GUIDE_V2.0A.md`](druck/GUIDE_V2.0A.md)), classic **V1.6-N** twin lamellae, and **W2c** PLA fingernails for `0603/0402` SMD parts all plug into the same **`Basis_V1.8.1_PLA`**. To adapt to other robot arms, only modify the base mounting flange (`zeichnungen/Massblatt_V1.8.1.pdf`).

The full build, wiring, soldering, magnet, software, testing, printing, and assembly guide is available in both languages: **[GUIDE.md (English)](GUIDE.md)** · **[README.de.md (Deutsch)](README.de.md)**.

## What's in here

| Path | What |
|---|---|
| `druck/Basis_V1.8.1_PLA.stl` | Finger base V1.8.1, PLA, print 2× |
| `druck/Lamelle_V2.0A_2Finger_TPU.stl` | **New (V2.0-A):** Symmetrically tapered 1-piece Fin-Ray finger (`28.04 → 15.00 mm`, decoupled magnet dome, `6×` tip micro-grippen, anti-snag parallel springs), TPU 95A (`~18.3 g`), rests 100% flat on its `4.27°` side face (`Z = 0`), print 2× |
| `druck/GUIDE_V2.0A.md`, `druck/ANLEITUNG_V2.0A.md` | Complete build, Bambu Studio slicer table & 8-mode tactile guide for V2.0-A (English & German) |
| `druck/Lamellen_V1.6N_TPU_2Stueck.stl` | Classic split twin Fin-Ray lamellae V1.6-N, TPU 95A, 2 per plate, print 2× |
| `druck/W2c_*.stl`, `druck/GUIDE_W2c.md`, `druck/ANLEITUNG_W2c.md` | Variant W2c: twin lamella with a PLA fingernail for very small parts (0603/0402 SMD) |
| `zeichnungen/Massblatt_Lamelle_V2.0A.pdf` | Dimensioned DIN A3 engineering blueprint of the V2.0-A 1-piece Fin-Ray finger (also as PNG) |
| `zeichnungen/Massblatt_V1.8.1.pdf` | Dimensioned drawing of the base V1.8.1 (also as PNG). **Only V1.8.1 is valid:** with older bases the lamellae could get stuck after a firm grip |
| `zeichnungen/Massblatt_Lamelle_V1.6N.pdf` | Dimensioned drawing of the Fin-Ray lamella V1.6-N (also as PNG) |
| `zeichnungen/Massblatt_W2c_Fingernagel.pdf` | Drawing of the W2c fingernail and its fit on the lamellae (also as PNG) |
| `bilder/spot.gif`, `bilder/spot_v2a.mp4`, `bilder/greifer.gif` | Widescreen 6-act V2.0-A showcase (GIF & Full-HD 1080p MP4) + grape/SMD demo animation |
| `ansicht/greifer_3d.html` | Interactive 3D view (open in a browser, works 100% offline — three.js r128 bundled in `ansicht/vendor/`, EN/DE toggle): demo button, live sensor readout per lamella, gripper width, gaps, Fin-Ray or W2c, grape or SMD part |
| `ANSCHLUSSPLAN.html`, `ANSCHLUSSPLAN.de.html`, `anschlussplan.svg` | Wiring diagram (EN & DE) |
| `zeichnungen/Loetbruecken_A0_A1.png` | Where to solder the address jumpers A0/A1 |
| `pico/` | MicroPython firmware for the Raspberry Pi Pico: reads the four sensors and detects contact |
| `pc/` | PC tools: live monitor with plots, CSV recording, flashing the Pico |

## Quick start

1. Print 2 bases (PLA) and 2 finger/lamella sets (TPU). **Check magnet polarity before gluing** (stack-and-mark + verify identical `z`-axis sign across all 4 sensors in `pc/monitor.sh`, see [`GUIDE.md`](GUIDE.md) Sections 5.2–5.3), then glue a 4 × 2 mm N35 magnet into each pocket, all the same way round.
2. Set the I2C address jumpers on the four MLX90393 boards (none / A0 / A1 / A0+A1 → 0x18 to 0x1B).
3. Wire Pico → I2C hub → sensors (3V3 on pin 36, GND pin 38, SDA GP4 pin 6, SCL GP5 pin 7), then plug in USB.
4. On Linux you need `python3-venv` and `python3-tk` (`sudo apt install python3-venv python3-tk`) and your user in the `dialout` group.
5. Flash MicroPython onto the Pico, then run `pc/pico_aufspielen.sh`.
6. Run `pc/monitor.sh` for the live view. The scripts create their own Python venv on first start (Linux).
7. **Calibrate `DRUCKRICHTUNG` once** after gluing magnets or upgrading to V2.0-A: record 1× in `pc/monitor.sh` (press each finger inward), run `.venv/bin/python pc/kontakt_vergleich.py <file>.csv --richtung`, enter the vectors in `pico/kontakt.py`, re-flash with `pc/pico_aufspielen.sh`, and verify by hand (see [`druck/GUIDE_V2.0A.md`](druck/GUIDE_V2.0A.md) Section 4 / [`GUIDE.md`](GUIDE.md) Section 3.7).

## Developer

Stefan Rohringer

## License

Copyright © 2026 Stefan Rohringer

- Hardware (`druck/`, `zeichnungen/`, `ansicht/` excluding `ansicht/vendor/`, `ANSCHLUSSPLAN*.html`, `anschlussplan.svg`, guides): **CERN-OHL-S-2.0**, see [`LICENSE-HARDWARE`](LICENSE-HARDWARE). *(Currently published as ready-to-print STL meshes, PDF/PNG drawings, and guides — no parametric CAD source files included yet.)*
- Software (`pc/`, `pico/`, `tests/`, `.github/workflows/ci.yml`): **GPL-3.0-or-later**, see [`LICENSE`](LICENSE).
- Third-party software (`ansicht/vendor/`: `three.js` r128 — `three.min.js`, `STLLoader.js`, `OrbitControls.js`): **MIT License**, Copyright © 2010–2021 three.js authors, see [`ansicht/vendor/LICENSE-three.txt`](ansicht/vendor/LICENSE-three.txt).

See [`NOTICE`](NOTICE) for the full overview. Each source file carries a short copyright and SPDX license header. Both project licenses are strongly reciprocal: if you distribute a modified version, you must publish its source under the same license.

**Attribution:** If you build upon or adapt this project, please keep the copyright/license notices and credit **Stefan Rohringer** with a link to [github.com/StefanRohringer/Touch-Sensing-Fin-Ray-Gripper](https://github.com/StefanRohringer/Touch-Sensing-Fin-Ray-Gripper).
