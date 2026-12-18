# W2c Fin-Ray with PLA Fingernail: Print, Build & Test Guide

**🇬🇧 English** · [🇩🇪 Deutsch (`ANLEITUNG_W2c.md`)](ANLEITUNG_W2c.md) · [← Full English guide (`../GUIDE.md`)](../GUIDE.md)

19 Oct 2026. Precision variant for tiny electronics parts (`0603`, `0402` SMD). The finger stays the TPU lamella V1.6-N on `Basis_V1.8.1_PLA`, keeping the same cross-bolts, magnets, leaf springs, and stop. Only a small pin boss on top is added to mount a rigid PLA fingernail. Base, PCBs, sensors, and wiring remain unchanged.

## 1. What is in this package

| File | Purpose |
| --- | --- |
| `W2c_Lamelle_TPU_2Stueck.stl` | 2 TPU lamellae per plate; **print 2×** (4 lamellae total) |
| `W2c_Nagel_PLA_2Stueck.stl` | 2 PLA fingernails (one per base); print 1× |
| `../zeichnungen/Massblatt_W2c_Fingernagel.pdf` | Dimensioned blueprint with magnet orientation |
| `GUIDE_W2c.md` | This English guide |
| `ANLEITUNG_W2c.md` | German version |

## 2. 3D printing

**TPU lamellae** (same settings as V1.6-N, see `../GUIDE.md`, Section 8.1):
- Black TPU 95A, external spool, dried beforehand
- Profile `0.20mm Standard @BBL P2S`, filament `Generic TPU`, 4 wall loops, 100% infill, no supports
- Already oriented correctly — do not rotate

**PLA fingernails** (`~3 g` total):
- PLA+, `0.12 mm` layer height, 4 wall loops, 100% infill, no supports, `3 mm` brim, smooth build plate
- Pre-oriented with the gripping face on the bed — do not rotate
- Remove the brim carefully without snapping the tip or sanding the gripping face

## 3. Extra parts needed

- 4× `4 × 2 mm` N35 neodymium magnets and superglue (for the new lamellae)
- 2× short pieces of `1.75 mm` PLA filament, ~25 mm long (used as hinge/retention pins)
- Feeler gauge `0.1–1.0 mm` for testing
- No extra screws needed

## 4. Assembly

1. **Magnets:** Mark and glue with consistent polarity just like V1.6-N (`../GUIDE.md`, Sections 5.2 and 8.2), marked face pointing outward.
2. **Swap lamellae:** Remove old lamellae (2 cross-bolts per base), insert the W2c lamellae, reinstall cross-bolts.
3. **Fit the nail:** Slide one PLA fingernail down over both lamella pin bosses until seated firmly on the shoulder.
4. **Pin it:** Push a piece of `1.75 mm` PLA filament crosswise through the nail and both bosses (friction fit in TPU, clearance fit in PLA). Trim both ends flush.
5. Repeat for the other finger.

To switch back to standard Fin-Ray lamellae: push out the pin, remove the nail, swap the lamellae.

## 5. Bench test

1. Plug in the Pico, launch `pc/monitor.sh`, keep hands off during startup zeroing.
2. **Touch sensing:** Lightly press each nail. Both sensors on that side should deflect (`L1` & `L2` left, `R1` & `R2` right) and return near `0` on release with no `SAETTIGUNG` warning.
3. **Closed tip gap:** Close the gripper fully and measure the tip gap with a feeler gauge. Target: **`0.3 mm`** — tips must not touch.
4. **Grasping:** Test picking, lifting, and releasing a `0603` and `0402` component. Note whether it gripped, slipped, or stuck on release.
5. **Side stiffness:** Gently nudge the nail sideways to verify acceptable tip deflection.

<!-- Touch-Sensing-Fin-Ray-Gripper  Copyright (C) 2026  Stefan Rohringer. SPDX-License-Identifier: CERN-OHL-S-2.0 (see LICENSE-HARDWARE) -->
