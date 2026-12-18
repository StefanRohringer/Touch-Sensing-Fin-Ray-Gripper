# Touch-Sensing Fin-Ray Gripper — Complete Build, Wiring & Software Guide

**Soft 3D-printed fingers that feel what they grip. Open hardware.**

**🇬🇧 English** · [🇩🇪 Deutsche Vollanleitung (`README.de.md`)](README.de.md) · [← Back to overview (`README.md`)](README.md)

<p align="center">
  <img src="bilder/spot.gif" width="100%" alt="Widescreen showcase of Symmetrically Tapered 1-Piece Fin-Ray V2.0-A: 2 gap-free fingers with 4x 3D Hall sensors feeling form closure, hardness, lateral position, tilt torque, 1.8 mm flat parts, side collisions, and 0 mm touchdown stacking">
</p>
<p align="center">
  <sub>Full-HD 1080p video: <a href="bilder/spot_v2a.mp4"><code>bilder/spot_v2a.mp4</code></a> · Grape &amp; SMD 0603 clip: <a href="bilder/greifer.gif"><code>bilder/greifer.gif</code></a> · V2.0-A guide: <a href="druck/GUIDE_V2.0A.md"><code>druck/GUIDE_V2.0A.md</code></a></sub>
</p>

Two gripper fingers with a 3D magnetic sense of touch, built for the Seeed reBot DevArm B601-DM (mounting directly on the stock Seeed jaw hole pattern). With the **V2.0-A symmetrically tapered 1-piece Fin-Ray upgrade (`28.04 → 15.00 mm`)**, the gripper uses **only 2 solid, heavy-duty 1-piece TPU fingers** while keeping **all 4 3-axis magnetometers** (Adafruit MLX90393) on the unchanged **`Basis_V1.8.1_PLA`**: each finger sits 100% flat on one `4.27°` continuous side plane (`Z = 0`, continuous XY perimeters), features `10×` progressively graded `20.5°` Fin-Ray ribs (`1.62 → 1.24 mm`), `6×` fine fingertip micro-grippen, and a **free-standing, strain-decoupled magnet dome (`1.70 mm` decoupling channel)** on an anti-snag parallel-leaf-spring suspension (`1.90 mm` travel; `L1`/`L2` left, `R1`/`R2` right). The classic split twin lamellae `V1.6-N` and `W2c` (PLA fingernail) remain included.

```text
PC ──USB── Pico (RP2040) ──I2C── hub ──┬── L1  left finger, lamella 1
                                       ├── L2  left finger, lamella 2
                                       ├── R1  right finger, lamella 1
                                       └── R2  right finger, lamella 2
```

## What it can do

- **Feels form closure, grip quality & material hardness.** All four channels (`L1, L2, R1, R2`) measure 3D magnetic deflection independently — confirming real part capture instead of guessing from jaw width, estimating compliance (`µT/mm` while closing: *hard / medium / soft*), and monitoring slip while lifting.
- **Senses lateral position & contact height without a center gap (V2.0-A yaw torsion & decoupled magnet dome).** Thin pins, wires, or edges cannot slip into a slit: off-center loads elastically twist the TPU parallel-spring suspension between the front (`L1/R1`) and rear (`L2/R2`) magnets, while the decoupled magnet dome measures **contact height** (`ΔBy/ΔBx`, tip vs. base) cleanly.
- **Detects skew & external lever torques.** Differential cross-patterns (`L1 > L2` while `R2 > R1`) reveal tilted grasps or external lever forces on held tools.
- **Probes table surfaces & picks flat parts (`≥ 1.5–1.8 mm`).** The `15.0 mm` tapered solid wedge tip with **`6×` fine micro-grippen** and a crisp scooping lip acts as a tactile Z-probe (`Z = 0`) and picks small parts, flat PCBs, and glossy, black, or transparent objects where depth cameras fail.
- **3D outer side-collision guard (`~seite`).** Using the 3D field vector, the finger distinguishes normal inward grip force from lateral bumps against bin or box walls.
- **Zero-drop placement & stacking (`0.0 mm` touchdown).** When a held part contacts a table or stack, the upward reaction force immediately rotates the 3D vector — enabling gentle release by feel.
- **Plug & play & adaptable to other arms.** **V2.0-A** (1-piece tapered finger, [`druck/GUIDE_V2.0A.md`](druck/GUIDE_V2.0A.md)), **V1.6-N** (twin lamellae), and **W2c** (PLA fingernail for `0603/0402` SMD parts, [`druck/GUIDE_W2c.md`](druck/GUIDE_W2c.md)) all drop into the same **`Basis_V1.8.1_PLA`** (`zeichnungen/Massblatt_V1.8.1.pdf`).

Status: Base V1.8.1, 1-piece Fin-Ray V2.0-A (symmetrically tapered, decoupled magnet dome, 2 fingers / 4 sensors), twin lamellae V1.6-N, variant W2c. Pico running MicroPython v1.29.0.

**Developer:** Stefan Rohringer

**License:** Copyright © 2026 Stefan Rohringer. Hardware (STLs, drawings, guides) under CERN-OHL-S-2.0 (`LICENSE-HARDWARE`), software (`pc/`, `pico/`) under GPL-3.0 (`LICENSE`). Both licenses are strongly reciprocal: if you distribute a modified version, you must publish your source under the same license.

## Contents

1. [Quick start](#1-quick-start)
2. [What is in this repository](#2-what-is-in-this-repository)
3. [Software: programs and usage](#3-software)
4. [Wiring the hardware](#4-wiring-the-hardware)
5. [Magnets: which pole goes where](#5-magnets-which-pole-goes-where)
6. [Step-by-step testing](#6-step-by-step-testing)
7. [Troubleshooting](#7-troubleshooting)
8. [3D printing and assembly](#8-3d-printing-and-assembly)

---

## 1. Quick start

Run these commands from the repository root:

```bash
cd Touch-Sensing-Fin-Ray-Gripper

pc/monitor.sh                  # live window with plots (main tool)
pc/monitor.sh greifer_XYZ.csv  # analyze a recorded CSV file
pc/start.sh                    # terminal text output + immediate CSV recording (Ctrl+C to stop)
pc/pico_aufspielen.sh          # flash pico/main.py and pico/kontakt.py to the Pico
```

Open `ansicht/greifer_3d.html` in a browser (double-click) for the offline interactive 3D view.

Wire the sensors **first**, **then** plug in USB (Section 4). Only **one** program can talk to the Pico at a time — do not run Thonny, `start.sh`, and `monitor.sh` together.

Linux prerequisite: `sudo apt install python3-venv python3-tk` (for the virtualenv and the live monitor window).

On first launch, the scripts create their own local Python virtual environment (takes about one minute, see Section 3.1).

---

## 2. What is in this repository

| Path | Purpose |
| --- | --- |
| `README.md` | English overview |
| `GUIDE.md` | This complete English guide |
| `README.de.md` | Complete German guide |
| **druck/** | |
| `druck/Basis_V1.8.1_PLA.stl` | Base V1.8.1, already oriented flat on the build plate; print 2× |
| `druck/Lamelle_V2.0A_2Finger_TPU.stl` | **New (V2.0-A):** Symmetrically tapered 1-piece Fin-Ray finger (`28.04 → 15.00 mm`, decoupled magnet dome, `6×` tip micro-grippen, anti-snag parallel springs), flat on its `4.27°` side face (`Z = 0`); print 2× |
| `druck/GUIDE_V2.0A.md`, `druck/ANLEITUNG_V2.0A.md` | Full V2.0-A build guide, Bambu Studio slicer settings & 8-mode tactile matrix (EN & DE) |
| `druck/Lamellen_V1.6N_TPU_2Stueck.stl` | Classic split twin Fin-Ray lamellae V1.6-N, 2 per plate (left + right), inner side down |
| `druck/W2c_Lamelle_TPU_2Stueck.stl`, `druck/W2c_Nagel_PLA_2Stueck.stl` | Variant W2c: twin lamella with pin boss and PLA fingernail for tiny SMD parts |
| `druck/GUIDE_W2c.md`, `druck/ANLEITUNG_W2c.md` | Printing, assembly, and testing for W2c (EN & DE) |
| `bilder/spot.gif`, `bilder/spot_v2a.mp4`, `bilder/greifer.gif` | 6-act V2.0-A showcase (GIF & 1080p MP4) plus grape/SMD demo animation |
| `ansicht/greifer_3d.html` | Interactive 3D view (works 100% offline — `three.js r128` bundled in `ansicht/vendor/`): demo button, per-lamella sensor readout, jaw width, gaps, Fin-Ray or W2c, grape or SMD part, EN/DE toggle |
| **zeichnungen/** | |
| `zeichnungen/Massblatt_Lamelle_V2.0A.pdf` | Dimensioned DIN A3 blueprint for the V2.0-A 1-piece Fin-Ray finger (also PNG) |
| `zeichnungen/Massblatt_V1.8.1.pdf` | Dimensioned blueprint for base V1.8.1 (also PNG). **Only V1.8.1 is valid:** older bases trapped lamellae after firm grips |
| `zeichnungen/Massblatt_Lamelle_V1.6N.pdf` | Blueprint for Fin-Ray lamella V1.6-N (also PNG) |
| `zeichnungen/Massblatt_W2c_Fingernagel.pdf` | Blueprint for W2c fingernail, pin boss, and fit (also PNG) |
| **Wiring and soldering** | |
| `anschlussplan.svg` | Wiring diagram SVG; `ANSCHLUSSPLAN.html` (EN) & `ANSCHLUSSPLAN.de.html` (DE) with step-by-step explanations |
| `zeichnungen/Loetbruecken_A0_A1.png` | Where to find and bridge the A0/A1 solder jumpers (note: the address table inside the image is outdated — use the table in Section 4.1) |
| **pico/** | |
| `pico/main.py` | MicroPython firmware: polls the four sensors at ~48–85 Hz and streams readings over USB |
| `pico/kontakt.py` | Shared contact detector (Section 3.7); runs identically on the Pico and on the PC |
| **pc/** | |
| `pc/monitor.sh` → `greifer_monitor.py` | Live monitor: plots, CSV recording, magnet-pole indicator, CSV replay/analysis |
| `pc/start.sh` → `greifer_lesen.py` | Terminal readout with immediate CSV logging |
| `pc/pico_aufspielen.sh` | Uploads `pico/main.py` and `pico/kontakt.py` to the Pico |
| `pc/kontakt_vergleich.py` | Compares contact-detection revisions on recordings and measures per-sensor press direction (Section 3.7) |
| `pc/_venv.sh`, `pc/requirements.txt` | Virtual environment helper (called automatically by the shell scripts) |
| **tests/** | Unit tests for `pico/kontakt.py` and the offline 3D view (`pytest -v`, run in CI) |
| **messungen/** | Created on first recording; CSV files are git-ignored |

---

## 3. Software

### 3.1 Python environment (automatic)

The three `.sh` scripts in `pc/` manage an **isolated virtual environment** `.venv` inside the repo containing `pyserial`, `mpremote`, and `matplotlib` (`pc/requirements.txt`).

- Automatically created on first run and updated when `requirements.txt` changes.
- System Python, conda (`base`), and ROS are left **untouched** (no `sudo` required).
- Any active `PYTHONPATH` (e.g., from a ROS workspace) is cleared inside those scripts only, avoiding conflicts.
- Broken venv? Delete `.venv` and re-run any script to rebuild it.

For rootless USB access on Linux, add your user to the `dialout` group once: `sudo usermod -aG dialout $USER` (log out and back in afterward).

### 3.2 Live monitor: `pc/monitor.sh`

```bash
pc/monitor.sh                                 # live from Pico
pc/monitor.sh --port /dev/ttyACM1             # if auto-discovery fails
pc/monitor.sh greifer_2026-10-16_194112.csv   # replay/analyze a CSV recording
```

**Live window:**
- **Top plot:** magnitude `|B|` offset from zero per sensor over the last 10 seconds (contact state comes from the Pico, see Section 3.7).
- **Bottom plot:** `x, y, z` components of the selected sensor.
- **Right panel:** live reading per sensor (`KONTAKT` / `SAETTIGUNG!`), **Zero** button (do not touch the fingers), **Record start/stop**, **pole indicator** (Section 5), and recent Pico status messages.
- Close the window to exit.

On startup, the monitor automatically zeroes all sensors — avoid touching the fingers during the first few seconds.

**CSV analysis:** displays plots for all sensors and prints a summary table:

| Column | Meaning |
| --- | --- |
| Noise (*Rauschen*) | Sample-to-sample jitter of `\|B\|` without contact (slow motion ignored). Good: `< 5 µT`; measured: `~1 µT` |
| Max (*Maximum*) | Peak deviation |
| Contacts (*Kontakte*) | Number of contacts recomputed using the exact same detector as the Pico (Section 3.7) |
| Contact time (*Kontaktzeit*) | Total time spent in contact |
| Strongest axis (*stärkste Achse*) | Axis and sign carrying the strongest deflection at peak |

Contacts are shaded green on each sensor plot.

### 3.3 Terminal readout & recording: `pc/start.sh`

```bash
pc/start.sh                 # re-zero on start
pc/start.sh --ohne-null     # keep existing zero reference
pc/start.sh --port /dev/ttyACM1
```

Prints a line 5×/s such as `L1    283   uT   Kontakt: L1` and records **all** samples (~85 Hz) to `messungen/greifer_<date>_<time>.csv`. Stop with `Ctrl+C`.

It matches the Pico specifically by its USB Vendor ID (Raspberry Pi, `2E8A`) so it never opens the robot arm's serial port by mistake.

### 3.4 Flashing the Pico: `pc/pico_aufspielen.sh`

```bash
pc/pico_aufspielen.sh
```

Copies `pico/main.py` and `pico/kontakt.py` onto the Pico and reboots it. Close `monitor.sh` and `start.sh` first.

**Fresh Pico setup (one-time):**
1. Download the latest MicroPython `.uf2` from https://micropython.org/download/RPI_PICO/.
2. Hold `BOOTSEL` on the Pico, plug in USB, release. A drive named `RPI-RP2` mounts.
3. Copy the `.uf2` file onto `RPI-RP2`. The Pico reboots and the drive disappears.
4. Run `pc/pico_aufspielen.sh`.

Alternatively, use Thonny (`sudo apt install thonny`): select *MicroPython (Raspberry Pi Pico)*, upload `pico/kontakt.py` and `pico/main.py`.

### 3.5 Serial protocol

In Thonny or a serial terminal, output looks like:

```text
# rebot Greifer-Sensorik v1
# I2C gefunden: 0x18 0x19
# FEHLT: R1 (Loetbruecke A1) - Kabel und Loetbruecke pruefen
# OK: L1 (0x18)
# OK: L2 (0x19)
# L1 Ruhefeld: x -31  y 18  z 37 uT  (Betrag 0.1 mT)
K,ms,L1x,L1y,L1z,L1b,L2x,L2y,L2z,L2b,kontakt
D,12345,0,3,-4,4,1,-2,0,2,-
```

- `#` lines are status messages, `K,` is the header, `D,` lines are measurements.
- Four numbers per sensor: `x, y, z` deltas and magnitude `|B|` in microtesla (`µT`) relative to zero.
- Last column lists sensors reporting contact (`> 200 µT` along press direction, Section 3.7), otherwise `-`. `L1!SAETTIGUNG` means the magnet is too close.

Single-character commands (send with Enter):

| Key | Effect |
| --- | --- |
| `n` | Take a new zero reference (hands off fingers); resends header |
| `r` | Toggle delta ↔ raw absolute field (contact detection keeps running) |
| `a` | Force delta mode (sent automatically by monitor & `start.sh`) |
| `s` | Toggle slow (5 Hz) ↔ fast (~85 Hz) streaming |
| `k` | Resend CSV header |
| `f` / `l` | Force fast / slow mode |
| `v` | Report firmware version (`# firmware 2`) |

**Host integration contract:** `K,…`, `D,…`, and `#…` lines as above, single-character commands. `FIRMWARE` at the top of `pico/main.py` increments on breaking changes. Firmware 2 (16 Oct) added `f`, `l`, and `v`.

Sensors are probed **only at boot**. After plugging or unplugging a sensor, power-cycle USB.

### 3.6 Sensor settings

Defined at the top of `pico/main.py`:

| Setting | Value | Meaning |
| --- | --- | --- |
| `GAIN_SEL` | `7` | Lowest gain to avoid saturation |
| `RES` | `2` | Resolution: `0.601 µT/LSB` (x/y), `0.968 µT/LSB` (z) |
| Range | `±19 mT` (x/y), `±30 mT` (z) | Exceeding triggers `!SAETTIGUNG` |
| `NULL_PROBEN` | `50` | Samples averaged for zeroing |
| I2C | `GP4` (SDA), `GP5` (SCL), `100 kHz` | Reliable even over 50 cm cables via the hub |
| Poll rate | ~85 Hz (1 sensor), ~48 Hz (4 sensors) | Sequential polling |

### 3.7 Contact detection (`pico/kontakt.py`)

**Physics:** Real pressing shifts the lamella cleanly along its parallel leaf springs, so the magnetic field moves consistently along one **press direction** per sensor (measured max deviation `24°` on firm presses, `51–59°` on light touch; 16–17 Oct recordings). TPU exhibits **viscoelastic creep**: after releasing a firm press (`2000 µT`), several hundred µT can linger for seconds to minutes (up to `1200 µT` on L2 on 17 Oct).

Therefore, only the **projection along the press direction** counts. Orthogonal or opposite shifts never trigger contact:

| State | Behavior |
| --- | --- |
| No contact | Two baselines track the field: fast (`2 s`) and slow (`60 s`), absorbing drift. |
| Contact ON (fast) | Distance from fast baseline `> 200 µT`, angle `≤ 70°` from press direction, **and** projection vs. slow baseline `> 100 µT` (counter-check rejects rebounds from opposite-direction deflection). |
| Contact ON (slow) | Projection vs. slow baseline `> 200 µT` (`≤ 70°`), catching gentle slow ramps (e.g., slow arm descent). |
| In contact | Baselines freeze; peak projection is tracked. **Sustained holding stays in contact.** |
| Contact OFF | Projection drops below `40%` of peak (or `< 100 µT`). Both baselines jump to the current reading. |
| Post-release | For `5 s`, both baselines track creep-back rapidly (`0.3 s`) so immediate re-grasps still trigger cleanly. |

**Before/after validation** (17 Oct, `pc/kontakt_vergleich.py`; old = omnidirectional fast-change detector from 16 Oct):

| Recording / scenario | Old detector | Current detector (`pico/kontakt.py`) |
| --- | --- | --- |
| 16 Oct 22:38 (6× grasps, upper/lower lamellae) | 30 contacts (L1 9, L2 7, R1 7, R2 7) | Same 30, same sensors, `0.00 s` lag |
| 16 Oct 22:35 | L1 1, L2 1, R1 2, R2 2 | Identical |
| 17 Oct on arm (L2, R2) | 20 and 19 contacts | Identical, max `0.02 s` lag |
| 17 Oct L1 from 01:56:20 | **Inverted:** creep drop 19 s after release triggered contact and latched for 140 s | Triggers on every press, releases cleanly |
| 17 Oct R1 opening to 87 mm (`339 µT`, `81°` off-axis) | False contact for 93 s | No contact |
| 17 Oct full 28 min session (arm motion up to `65 µT`, jaw 3–87 mm) | False contacts (L1 inversion, R1 open) | Zero false contacts |
| Synthetic slow ramp to `600 µT` then release | Never triggered; release latched falsely | `100 µT/s` at 2 s, `50 µT/s` at 4 s, `20 µT/s` at 11 s, `10 µT/s` at 24 s; fast press 0.1 s; clean release |

**Trade-off:** Forces in the **opposite direction** (lamella pushed from the back/outside) do not trigger contact.

**Still open:** Repeated very firm presses can latch if residual creep stays above `40%` of the peak (R1 on 17 Oct: `650 / 1500 µT`). Raising the threshold to `50%` would break genuine holds (L2 holds around `55–60%`). Minimum trigger force and response latency should also be measured on the arm before wiring touch directly into an emergency stop.

**Re-measuring press direction** after regluing or flipping a magnet: record a few crisp thumb presses, run `.venv/bin/python pc/kontakt_vergleich.py --richtung messungen/<file>.csv`, and paste the output into `DRUCKRICHTUNG` in `pico/kontakt.py`.

**Tuning:** Constants live at the top of `pico/kontakt.py` (`EIN_UT`, `LANGSAM_UT`, `GEGENPROBE_UT`, `WINKEL_EIN`, `AUS_UT`, `AUS_ANTEIL`, `TAU_S`, `TAU_L_S`, `MERKEN_S`, `TAU_ZURUECK_S`, `DRUCKRICHTUNG`). Re-flash with `pc/pico_aufspielen.sh` after editing. Compare against `main` with `.venv/bin/python pc/kontakt_vergleich.py messungen/*.csv`.

Detection operates on the absolute field, so it is unaffected by zeroing or raw-value mode. (CSV columns `L1b` etc. remain offsets from zero and may stay `> 200 µT` during creep — always trust the `kontakt` column.)

**CSV format** (one row per sample, comma-separated): `pc_zeit` (Unix epoch), `ms` (Pico milliseconds), `L1x,L1y,L1z,L1b,…` (µT deltas for connected sensors), `kontakt` (active sensors or `-`).

---

## 4. Wiring the hardware

Diagrams: `anschlussplan.svg`, [`ANSCHLUSSPLAN.html`](ANSCHLUSSPLAN.html) (EN), [`ANSCHLUSSPLAN.de.html`](ANSCHLUSSPLAN.de.html) (DE).

**Connect everything unpowered first, then plug in USB.** Red wire goes to **3V3 (Pin 36)** — never to VBUS (Pin 40, 5 V).

### 4.1 I2C addresses and solder jumpers

| Name | Position | Solder jumper | I2C address |
| --- | --- | --- | --- |
| `L1` | left finger, lamella 1 | none | `0x18` |
| `L2` | left finger, lamella 2 | `A0` | `0x19` |
| `R1` | right finger, lamella 1 | `A1` | `0x1A` |
| `R2` | right finger, lamella 2 | `A0` + `A1` | `0x1B` |

The supplied boards report **`0x18`** with no jumpers closed (tested 16 Oct), not `0x0C` as in older Adafruit docs. `pico/main.py` auto-detects both ranges (`0x0C–0x0F` and `0x18–0x1B`). Label each PCB with a permanent marker.

**Bridging a jumper** (see `zeichnungen/Loetbruecken_A0_A1.png`):
1. Flip the board over. Next to one connector are two split copper pads labeled `A0` and `A1`.
2. Touch both halves of one pad with a ~320–330 °C iron for 1–2 s and add a tiny bead of solder to bridge the gap.
3. Do **not** bridge `A0` to `A1`. Use solder wick if you add too much.
4. On boot, verify `# OK: L2 (0x19)` (or check jumpers if `FEHLT` / `DOPPELT` appears).

### 4.2 Cables

| From | To | Cable |
| --- | --- | --- |
| PC | Pico | Micro-USB **data** cable (not charge-only), own PC port (**not** the arm hub) |
| Pico Pin 36 (`3V3 OUT`) | Hub, red wire | 15 cm female adapter cable |
| Pico Pin 38 (`GND`) | Hub, black wire | same adapter cable |
| Pico Pin 6 (`GP4`, SDA) | Hub, blue wire | same adapter cable |
| Pico Pin 7 (`GP5`, SCL) | Hub, yellow wire | same adapter cable |
| Hub | `L1, L2, R1, R2` | 1× JST-SH cable each, into the **top** connector of each PCB |

Pico pin numbering: USB port facing up, Pin 1 is top-left (1–20 down the left, 21–40 up the right). Pins 36 & 38 are top-right; Pins 6 & 7 are top-left.

Suggested arm lengths: `20 cm` for the nearer finger, `30–50 cm` for the farther finger (`10 cm` works for bench tests). Mount **Pico and hub together at the wrist** so only the USB cable runs down the arm.

---

## 5. Magnets: which pole goes where

Magnets: **4 × 2 mm N35 neodymium discs**, axially magnetized through the flat faces.

### 5.1 Orientation matters for the assembled finger

1. **Flat face toward the chip.** Places the main field on the z-axis (`±30 mT` limit vs. `±19 mT` on x/y). Installed field is `~17 mT`, safely below saturation.
2. **All four facing the same way.** Keeps signs consistent across sensors for height calibration (`ΔBy/ΔBx`) and predictable neighbor crosstalk.
3. **Clearance.** Stay `≥ 4 mm` from the chip (finger pocket gives `5.4 mm`) to avoid `!SAETTIGUNG`.

### 5.2 Marking consistent polarity (no compass needed)

1. **Stack** all four magnets into one column — they self-align.
2. **Mark** the top face of the top magnet with a marker, remove it, and repeat until all four are marked on the same pole. (Two attracting faces are always opposite poles `N ↔ S`, so the exposed top face of every magnet in the stack is identical.)
3. **Glue** each magnet into its pocket with a drop of superglue, **marked face pointing outward** toward the side wall and PCB.

Caution: Neodymium magnets snap hard and can shatter — keep them away from fingers, phones, cards, and watches.

### 5.3 Checking polarity with the monitor (optional)

Launch `pc/monitor.sh`, hold each magnet's marked face ~5 mm from the **smooth back** of the PCB, and verify every sensor reads the **same sign** (e.g., `z MINUS (-5.2 mT)`).

### 5.4 Typical bench readings (L1)

- No magnet: `0–6 µT` noise
- Approaching magnet: `30 → 70 → >200 µT` (`Kontakt: L1`)
- Close: `300–1500 µT` (`1.6–2.2 mT` measured on firm presses inside the finger)
- Removed: drops back near `10 µT`

---

## 6. Step-by-step testing

1. **Single sensor on bench:** Connect `L1`, slowly bring a magnet toward the chip. Expect `~1 µT` noise, contact trigger above `200 µT`, up to `~1.5 mT` close up.
2. **Assembled finger on bench:** Install lamella + magnet in `Basis_V1.8.1_PLA`, insert PCB, zero, press with your thumb to the stop. One axis should shift several hundred µT and return near `0` on release.
3. **Tip vs. base:** A second axis should respond differently — this is the contact-height signal.
4. **All four channels:** Press each lamella individually and verify only that channel reports contact.

Record steps 2 and 3 as CSV files for calibration.

---

## 7. Troubleshooting

| Message / symptom | Cause | Fix |
| --- | --- | --- |
| `Kein Pico gefunden` | Unplugged, charge-only USB cable, or stuck in `BOOTSEL` (`RPI-RP2` drive) | Use a data cable; re-flash MicroPython if in `BOOTSEL` (Section 3.4) |
| `Mehrere Picos gefunden` | Second Pico connected | Pass `--port /dev/ttyACM0` (or `1`) |
| `could not open port` | Thonny, `start.sh`, or monitor already open | Close the other program |
| `FEHLT: L2 …` | Loose cable or wrong jumper | Check hub/PCB plugs, swap cable, verify jumper (4.1) |
| `DOPPELT: …` | Two PCBs share the same jumper config | Give each PCB a unique combination (4.1) |
| `I2C gefunden: nichts` | `K1` wiring wrong/loose | Recheck Pins 36, 38, 6, 7 (4.2) |
| Newly attached sensor missing | Probed only at boot | Unplug and replug USB |
| `!SAETTIGUNG` | Magnet closer than ~4 mm | Increase distance |
| Readings in thousands of µT / raw warning | Raw mode active (`r`) | Restart monitor (sends `a`) or replug USB |
| Contact stays stuck after release | Outdated threshold firmware | Run `pc/pico_aufspielen.sh` |
| Light touch missed | Shift `< 200 µT` | Lower `EIN_UT` in `pico/kontakt.py` (e.g., `120`) and test on CSV first |
| `ImportError: no module named 'kontakt'` | `kontakt.py` missing on Pico | Run `pc/pico_aufspielen.sh` |
| Slow drift | Temperature or nearby magnet moved | Re-zero (button or `n`) |
| Monitor blank (*Warte auf Pico…*) | Firmware stopped | Run `pc/pico_aufspielen.sh` or replug USB |
| Script Python error | Broken `.venv` | Delete `.venv` and re-run |

---

## 8. 3D printing and assembly

### 8.1 Print list (both fingers)

| File | Qty | Material | Bambu Studio settings |
| --- | --- | --- | --- |
| `druck/Basis_V1.8.1_PLA.stl` | 2× | White PLA+ | `0.20mm Standard @BBL P2S`, 4 wall loops, 100% infill, no supports |
| `druck/Lamelle_V2.0A_2Finger_TPU.stl` *(recommended: 1-piece tapered)* | 2× (`~18.3 g` each) | Black TPU 95A (dried, external spool) | Pre-oriented flat on `4.27°` side plane (`Z = 0`, do not stand upright!): `0.20mm Standard @BBL P2S`, `Generic TPU`, Arachne, 4 wall loops, 100% infill, no brim, no supports (see [`druck/GUIDE_V2.0A.md`](druck/GUIDE_V2.0A.md)) |
| `druck/Lamellen_V1.6N_TPU_2Stueck.stl` *(classic twin lamellae)* | 2× (4 lamellae) | Black TPU 95A (dried, external spool) | `0.20mm Standard @BBL P2S`, `Generic TPU`, 4 wall loops, 100% infill, no supports |

For W2c (PLA fingernail for `0603/0402` SMD parts), see [`druck/GUIDE_W2c.md`](druck/GUIDE_W2c.md).

Recommended order: **print one base first** and test-fit the jaw mounting, PCB slot, and clearances before printing the rest.

Measured weights (classic V1.6-N): base `19.5 g` each (`39 g` pair); lamella `8.5 g` each (`34 g` for all four).

### 8.2 Assembly per finger

1. Bolt the base to the jaw using the 4 stock Seeed screws through the top access holes.
2. Glue a `4 × 2 mm` N35 magnet into each lamella pocket (outer side, near the hub), all with the **marked face outward** (Section 5).
3. Insert the lamellae into the base with magnets facing the outer walls.
4. Insert the 2 cross-bolts through wall → foot → center wall → foot → wall.
5. Bridge address jumpers first (Section 4.1). Plug the cable into the **top** PCB connector, then slide the PCB into the slot from above with **components and chip facing outward** (smooth back against the wall). Either short edge down works; push gently until seated.

Bench check: press the gripping face with your thumb — it should deflect smoothly by `~2 mm` and hit a firm mechanical stop.

<!-- Touch-Sensing-Fin-Ray-Gripper  Copyright (C) 2026  Stefan Rohringer. SPDX-License-Identifier: CERN-OHL-S-2.0 (see LICENSE-HARDWARE) -->
