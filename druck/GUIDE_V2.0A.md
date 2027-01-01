# Symmetrically Tapered 1-Piece Fin-Ray Finger V2.0-A (2-Finger / 4-Sensor Upgrade)

![Technical Blueprint Lamella V2.0-A](../zeichnungen/Massblatt_Lamelle_V2.0A.png)

> **Mechanical Drop-In Upgrade for `Basis_V1.8.1_PLA`:** Replaces the previous **4 narrow individual lamellae** (`V1.6-N`, two side-by-side per jaw) with **2 symmetrically tapered, heavy-duty 1-piece TPU Fin-Ray fingers (`28.04 → 15.00 mm`)**. All 4 `MLX90393` 3D magnetometers (`L1, L2, R1, R2`), wiring, and host software remain unchanged; after gluing the magnets, calibrate `DRUCKRICHTUNG` in `pico/kontakt.py` once (~5 minutes, see Section 4).

---

## 1. Key Engineering Highlights of V2.0-A

1. **Monolithic 1-Piece Body with Symmetric `4.27°` Taper (`28.04 mm` Base → `15.00 mm` Tip):**
   * Eliminates the center gap completely: thin pins, screws, wires, and PCB edges can never slip between lamellae.
   * The slim `15.0 mm` fingertip reaches cleanly between tightly packed parts.
   * **100% Flat Print-Bed Contact (`Z = 0.000 mm`):** Because both `4.27°` tapered side faces are single continuous planes (like Seeed's `Soft_Gripper_Finger.step`), the STL rests on one side face **100% flat on the PEI build plate from foot sole to fingertip**, printing every rib and leaf spring in continuous, tear-proof `XY` filament perimeters!
2. **Free-Standing, Strain-Decoupled Magnet Dome (`1.70 mm` Decoupling Channel):**
   * During grasping, the parallel leaf springs translate the cross-beam **backward (`+x`)**, while concave Fin-Ray wrapping pulls the slanted rear wall **forward (`-x`)**.
   * An unobstructed **`1.70 mm` decoupling channel** isolates the semicircular **Magnet Dome (`R = 2.98 mm`, `≥ 0.84 mm` concentric rim + `21 mm` solid core)** from the elastic rear root hinge (`1.35 → 1.85 mm`):
     * **Zero opposing `-x` pull** from rear-wall Fin-Ray bending against the force signal,
     * **Unobstructed Contact-Height sensing (`ΔBy / ΔBx`)** via cross-beam pitch under fingertip lever moments,
     * **0% peel / ovalization strain** on the CA glue joint of the flush-recessed `Ø 4 × 2 mm` N35 magnets (`2× Ø 4.24 × 2.12 mm` pockets),
     * **Full active Fin-Ray compliance** all the way down to the cross-beam.
3. **Progressively Graded `20.5°` Fin-Ray Cross-Ribs (`10×`, `1.62 → 1.24 mm`):**
   * Short upper ribs would otherwise be $\sim(L_{\text{base}}/L_{\text{tip}})^3 \approx 40\times$ stiffer than long lower ribs. Grading rib thickness smoothly from **`1.62 mm` at the base (buckle-proof under heavy loads)** to **`1.24 mm` near the tip (soft adaptive wrap)** ensures uniform conformability along the entire finger.
4. **`6×` Fine Fingertip Micro-Grippen (`Detail X`) + Scooping Wedge Lip:**
   * Above the heavy-duty main sawtooth teeth (`0.54 mm` deep, `2.20 mm` pitch), **`6×` fine micro-grip ribs (`0.36 mm` deep, `1.22 mm` fine pitch)** across the front fingertip nose secure precision pinch grasps right at the tip while preserving the crisp scooping lip (`x = -2.28 mm`) for flat parts.
5. **Anti-Snag Parallel-Leaf-Spring Base (`1.90 mm` Stroke) & Symmetric Straight Feet:**
   * **`4× 0.96 mm` full-width parallel leaf springs** (`L = 8.25 mm`, `R 0.80 mm` root fillets): ~10× higher lateral stiffness, +50% total return force (~3× stronger return snap than a single `V1.6-N` strip).
   * **Rounded Ski-Profile Stop Lug (`Anschlagnabe`, `R 1.30 mm`) + `1.35 mm` Vertical Clearance:** Thanks to the natural `4.27°` taper, the stop lug is only `|z| ≤ 12.55 mm` wide (`1.64 mm` safely inside the `±14.19 mm` stop-wall ends in `Basis V1.8.1`) and bridges smoothly across the `Ø 6.5 mm` screw holes on solid center PLA — **making sticking or edge-hooking impossible**.
   * **100% Symmetric, Straight Twin Feet** straddling the `2.52 mm` center slot (`0.55 × 45°` bottom lead-in chamfer, `2× Ø 2.70 mm` transverse screw holes).

---

## 2. Beyond Simple Grasp Detection – 8 Tactile Sensing Modalities

Combining **elastic parallel-spring yaw torsion**, the **decoupled magnet dome**, and **four 3-axis magnetometers (`4 × 3 = 12` DoFs `ΔBx, ΔBy, ΔBz`)** unlocks 8 distinct tactile capabilities:

| # | Tactile Modality | Sensor Signature (`L1, L2, R1, R2`) | Practical Manipulation Benefit |
| :- | :--- | :--- | :--- |
| **1** | **Secure Grasp & Form Closure** | `L1 ≈ L2` and `R1 ≈ R2` high | Full `1.90 mm` parallel-spring stroke confirms true two-finger capture instead of relying on jaw width. |
| **2** | **Lateral Contact Position (Yaw Torsion)** | `L1 > L2` *(front)* · `L1 ≈ L2` *(center)* · `L2 > L1` *(rear)* | Off-center grasps elastically yaw the TPU parallel-spring suspension — resolving lateral part offset with zero center slit. |
| **3** | **Vertical Contact Height** | Axis ratio `ΔBy / ΔBx` (cross-beam pitch) | Distinguishes fingertip pinch grasps (high lever moment) from grasps near the base. |
| **4** | **Part Tilt & External Torques** | Cross pattern: `L1 > L2` while `R2 > R1` | Detects skewed workpieces as well as external lever torques on held tools during assembly. |
| **5** | **Touchdown Detection (0 mm Placement)** | Vertical shear rotation `ΔBz / ΔBx / ΔBy` | Perceives the exact instant a held part touches a table or fragile stack — enabling **0 mm drop** release. |
| **6** | **Surface Probing & Flat-Part Picking** | Tip impulse during slow descent | The `15 mm` tapered tip with `6×` micro-grippen & scooping lip probes `Z = 0` and picks flat parts (`≥ 1.5–1.8 mm`), even when glossy, black, or transparent. |
| **7** | **Side & Outer-Wall Collisions** | Directional flag `~seite` (outer/lateral field) | Separates inward gripping force from lateral collisions against bin walls, boxes, or neighboring clutter. |
| **8** | **Object Hardness & Slip Monitoring** | Slope `µT / mm` while closing · field drop on lift | Classifies object compliance (*hard / medium / soft*) and flags slip immediately during motion. |

---

## 3. 3D Printing Guide (Bambu Lab P2S / P1S / X1C · TPU 95A)

* **File:** `druck/Lamelle_V2.0A_2Finger_TPU.stl` (**print 2× identical copies** — fits both left and right jaws; `~18.3 g` TPU per finger).
* **Orientation:** Keep **lying flat on its `4.27°` side face (`Z = 0.000 mm`)** exactly as imported (**do not rotate or stand upright!**).
* **Filament:** Soft **TPU 95A** (or `90A`) fed directly from the **External Spool** (bypass AMS; dry at `65 °C` beforehand).

### Recommended Bambu Studio Settings (`0.4 mm` Nozzle, Textured PEI Plate)

| Setting | Recommended Value | Notes |
| :--- | :--- | :--- |
| **Process Preset** | **`0.20mm Standard @BBL P2S`** (*Generic TPU*) | Full-length `87.4 mm` flat first-layer contact on the PEI plate. |
| **Wall Generator & Loops** | **`Arachne`** · **`4` Wall Loops** | Prints all 10 graded ribs (`1.62 → 1.24 mm`), the magnet dome, and all 4 parallel leaf springs (`0.96 mm`) as continuous `XY` perimeters. |
| **Sparse Infill** | **`100%`** (*Rectilinear*) | Solid mounting feet, solid magnet dome, and crisp fingertip wedge. |
| **Support** | **All ribs, magnet dome & springs: `0 Support`** | Optional: enable tiny local support (`Normal / Snug`, threshold `15°`) only inside the open `2.52 mm` bottom foot slot for a razor-sharp upper slot ceiling. |
| **Brim** | **`OFF` (`No-brim`)** | Large flat PEI footprint; `0.42 × 45°` perimeter chamfer eliminates elephant's foot. |
| **Max Volumetric Speed** | **`3.5 – 4.0 mm³/s`** · Seam **`Back`** | Clean finish with zero stringing (`Avoid crossing walls: ON`). |

---

## 4. Assembly & Upgrade

1. **Check Polarity Before Gluing & Glue Magnets:** Stack-and-mark all four **`Ø 4 × 2 mm` N35 neodymium magnets** first and verify **before gluing** that all four sensors (`L1, L2, R1, R2`) show the **same `z`-axis sign** in the Pico rest field / `pc/monitor.sh` pole indicator (see [`../GUIDE.md`](../GUIDE.md), Sections 5.2–5.3). Then glue one magnet flush into each lateral pocket (`Ø 4.24 × 2.12 mm`) of the magnet dome with a drop of CA glue — all four oriented the same way round, marked flat face pointing outward.
2. **Insert & Bolt into `Basis_V1.8.1_PLA`:** Slide the symmetric foot slot down over the two `2.0 mm` PLA center tabs in `Basis_V1.8.1_PLA` and secure with the **2 stock transverse screws** through the `Ø 2.70 mm` holes.
3. **Mandatory Step — Calibrate `DRUCKRICHTUNG`:** After upgrading to V2.0-A (or regluing any magnet), record once in `pc/monitor.sh` while firmly pressing each finger inward several times, run `.venv/bin/python pc/kontakt_vergleich.py <file>.csv --richtung`, enter the printed `DRUCKRICHTUNG` vectors in `pico/kontakt.py`, and flash to the Pico via `pc/pico_aufspielen.sh`. *Why this is required:* the free-standing V2.0-A magnet dome shifts the `L2/R2` field vectors by ~17–26°, and an accidentally inverted magnet flips the sign completely — calibrating once guarantees reliable detection on every build.
4. **Hand Counter-Check & Zero Baseline:** Press the gripping flank back to its `1.90 mm` stop by hand to verify crisp return to `0`, re-zero (`n`) in `pc/monitor.sh`, and verify by hand: **inward squeeze** cleanly triggers all four channels (`L1 L2 R1 R2`); **outer/side press** produces **no** false inward contact (strong outer/lateral deflection raises the separate `~seite` flag).

<!-- Touch-Sensing-Fin-Ray-Gripper  Copyright (C) 2026  Stefan Rohringer. SPDX-License-Identifier: CERN-OHL-S-2.0 (see LICENSE-HARDWARE) -->
