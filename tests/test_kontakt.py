# Touch-Sensing-Fin-Ray-Gripper  Copyright (C) 2026  Stefan Rohringer
# SPDX-License-Identifier: GPL-3.0-or-later
# This program comes with ABSOLUTELY NO WARRANTY. It is free software, and you are welcome
# to redistribute it under the terms of the GNU GPL, version 3 or later (see LICENSE).

"""Unit tests for the shared MicroPython/PC contact detector (`pico/kontakt.py`)."""

from __future__ import annotations

import math
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "pico"))

import kontakt  # noqa: E402


def _add_scaled(base: tuple[float, float, float], vec: tuple[float, float, float], mag: float) -> tuple[float, float, float]:
    return (base[0] + vec[0] * mag, base[1] + vec[1] * mag, base[2] + vec[2] * mag)


def _orthogonal_unit(vec: tuple[float, float, float]) -> tuple[float, float, float]:
    cand = (0.0, 1.0, 0.0) if abs(vec[1]) < 0.9 else (1.0, 0.0, 0.0)
    dot = cand[0] * vec[0] + cand[1] * vec[1] + cand[2] * vec[2]
    ox, oy, oz = cand[0] - dot * vec[0], cand[1] - dot * vec[1], cand[2] - dot * vec[2]
    n = math.sqrt(ox * ox + oy * oy + oz * oz)
    return (ox / n, oy / n, oz / n)


def test_druckrichtung_vectors_are_unit_length() -> None:
    assert set(kontakt.DRUCKRICHTUNG.keys()) == {"L1", "L2", "R1", "R2"}
    for name, (x, y, z) in kontakt.DRUCKRICHTUNG.items():
        norm = math.sqrt(x * x + y * y + z * z)
        assert norm == pytest.approx(1.0, abs=0.01), f"{name} norm={norm}"


def test_unknown_sensor_raises_value_error() -> None:
    with pytest.raises(ValueError, match="keine Druckrichtung"):
        kontakt.Kontakt("X9")


def test_first_sample_initializes_baselines_without_trigger() -> None:
    k = kontakt.Kontakt("L1")
    assert k.neu(10.0, 20.0, 30.0, 0.02) is False
    assert k.basis == [10.0, 20.0, 30.0]
    assert k.basis_l == [10.0, 20.0, 30.0]


def test_fast_contact_triggers_along_press_direction() -> None:
    k = kontakt.Kontakt("L1")
    r = kontakt.DRUCKRICHTUNG["L1"]
    base = (100.0, -50.0, 25.0)
    assert k.neu(*base, 0.02) is False

    pressed = _add_scaled(base, r, 350.0)
    assert k.neu(*pressed, 0.02) is True
    assert k.ursache == "schnell"
    assert k.spitze == pytest.approx(350.0, abs=1.0)


@pytest.mark.parametrize("sensor", ["L1", "L2", "R1", "R2"])
def test_opposite_and_orthogonal_deflections_do_not_trigger(sensor: str) -> None:
    k = kontakt.Kontakt(sensor)
    r = kontakt.DRUCKRICHTUNG[sensor]
    ortho = _orthogonal_unit(r)
    base = (0.0, 0.0, 0.0)
    assert k.neu(*base, 0.02) is False

    # Large orthogonal change (e.g., jaw opening interference)
    assert k.neu(*_add_scaled(base, ortho, 400.0), 0.02) is False
    # Large opposite change (e.g., back-side creep)
    assert k.neu(*_add_scaled(base, r, -400.0), 0.02) is False


def test_slow_ramp_triggers_slow_contact() -> None:
    k = kontakt.Kontakt("R1")
    r = kontakt.DRUCKRICHTUNG["R1"]
    base = (0.0, 0.0, 0.0)
    assert k.neu(*base, 0.02) is False

    triggered = False
    # 50 uT/s ramp over 10 s (dt=0.2s -> 10 uT/step): fast baseline follows, slow baseline detects
    for step in range(1, 60):
        pt = _add_scaled(base, r, step * 10.0)
        if k.neu(*pt, 0.2):
            triggered = True
            break
    assert triggered is True
    assert k.ursache == "langsam"


def test_release_hysteresis_and_post_release_creep_recovery() -> None:
    k = kontakt.Kontakt("L2")
    r = kontakt.DRUCKRICHTUNG["L2"]
    base = (0.0, 0.0, 0.0)
    k.neu(*base, 0.02)

    # Strong press to 500 uT -> peak=500, release threshold = max(AUS_UT=100, 0.4*500=200)
    assert k.neu(*_add_scaled(base, r, 500.0), 0.02) is True
    # Drop to 250 uT (still above 40% of 500) -> remains in contact
    assert k.neu(*_add_scaled(base, r, 250.0), 0.02) is True
    # Drop to 150 uT (below 200 uT = 40% of peak) -> releases and sets seit_aus=0.0
    assert k.neu(*_add_scaled(base, r, 150.0), 0.02) is False
    assert k.seit_aus == 0.0

    # Creep back towards negative direction: baselines must track quickly (TAU_ZURUECK_S=0.3)
    creep_pt = _add_scaled(base, r, -50.0)
    k.neu(*creep_pt, 0.3)
    # Fast rebound returning to 0 (less than +100 vs slow baseline) must NOT falsely trigger
    assert k.neu(*base, 0.02) is False


def test_counter_check_blocks_rebound_from_opposite_deflection() -> None:
    k = kontakt.Kontakt("R2")
    r = kontakt.DRUCKRICHTUNG["R2"]
    base = (0.0, 0.0, 0.0)
    k.neu(*base, 0.02)

    # Drift strongly in opposite direction so fast baseline settles near -350 uT
    neg = _add_scaled(base, r, -350.0)
    for _ in range(30):
        assert k.neu(*neg, 0.2) is False

    # Sudden return to 0 looks like +350 uT relative to fast baseline,
    # but pl vs slow baseline is <= 0 (< GEGENPROBE_UT=100) -> must stay False!
    assert k.neu(*base, 0.02) is False


def test_greifer_3d_html_has_no_external_cdn_links() -> None:
    html = (ROOT / "ansicht" / "greifer_3d.html").read_text(encoding="utf-8")
    assert "cdnjs.cloudflare.com" not in html
    assert "cdn.jsdelivr.net" not in html
    for asset in ["three.min.js", "STLLoader.js", "OrbitControls.js", "LICENSE-three.txt"]:
        assert (ROOT / "ansicht" / "vendor" / asset).exists()


def _unit(vec: tuple[float, float, float]) -> tuple[float, float, float]:
    n = math.sqrt(vec[0] * vec[0] + vec[1] * vec[1] + vec[2] * vec[2])
    return (vec[0] / n, vec[1] / n, vec[2] / n)


def _angle_deg(a: tuple[float, float, float], b: tuple[float, float, float]) -> float:
    dot = max(-1.0, min(1.0, a[0] * b[0] + a[1] * b[1] + a[2] * b[2]))
    return math.degrees(math.acos(dot))


def _rotate_toward(vec: tuple[float, float, float], ortho: tuple[float, float, float], deg: float) -> tuple[float, float, float]:
    rad = math.radians(deg)
    c, s = math.cos(rad), math.sin(rad)
    return _unit((vec[0] * c + ortho[0] * s, vec[1] * c + ortho[1] * s, vec[2] * c + ortho[2] * s))


@pytest.mark.parametrize("sensor", ["L1", "L2", "R1", "R2"])
def test_seite_triggers_on_strong_opposite_and_lateral_push(sensor: str) -> None:
    r = kontakt.DRUCKRICHTUNG[sensor]
    ortho = _orthogonal_unit(r)
    base = (50.0, -30.0, 120.0)

    # Strong opposite push (-600 uT): inward stays False, seite becomes True
    k_opp = kontakt.Kontakt(sensor)
    assert k_opp.neu(*base, 0.02) is False
    assert k_opp.seite is False
    assert k_opp.neu(*_add_scaled(base, r, -600.0), 0.02) is False
    assert k_opp.seite is True
    assert k_opp.ursache == "seite"
    assert k_opp.seite_spitze == pytest.approx(600.0, abs=1.0)

    # Strong lateral push (600 uT orthogonal): inward stays False, seite becomes True
    k_lat = kontakt.Kontakt(sensor)
    assert k_lat.neu(*base, 0.02) is False
    assert k_lat.neu(*_add_scaled(base, ortho, 600.0), 0.02) is False
    assert k_lat.seite is True
    assert k_lat.ursache == "seite"


def test_seite_ignores_jaw_opening_crosstalk_and_arm_motion() -> None:
    # R1 jaw opening to 87 mm: 339 uT at 81 deg from DRUCKRICHTUNG["R1"]
    k = kontakt.Kontakt("R1")
    r = kontakt.DRUCKRICHTUNG["R1"]
    ortho = _orthogonal_unit(r)
    jaw_vec = _rotate_toward(r, ortho, 81.0)
    base = (0.0, 0.0, 0.0)
    assert k.neu(*base, 0.02) is False

    assert k.neu(*_add_scaled(base, jaw_vec, 339.0), 0.02) is False
    assert k.seite is False

    # Arm motion up to 65 uT in opposite/lateral direction
    assert k.neu(*_add_scaled(base, r, -65.0), 0.02) is False
    assert k.seite is False


def test_seite_does_not_trigger_during_post_release_creep() -> None:
    k = kontakt.Kontakt("L1")
    r = kontakt.DRUCKRICHTUNG["L1"]
    base = (0.0, 0.0, 0.0)
    k.neu(*base, 0.02)

    # Genuine inward grasp and release -> enters seit_aus creep window
    assert k.neu(*_add_scaled(base, r, 600.0), 0.02) is True
    assert k.neu(*_add_scaled(base, r, 150.0), 0.02) is False
    assert k.seit_aus == 0.0
    assert k.seite is False

    # Strong negative TPU creep right after release (> SEITE_EIN_UT) must NOT trigger ~seite
    assert k.neu(*_add_scaled(base, r, -450.0), 0.02) is False
    assert k.seite is False


def test_seite_release_back_to_rest_never_causes_false_inward_contact() -> None:
    k = kontakt.Kontakt("L2")
    r = kontakt.DRUCKRICHTUNG["L2"]
    base = (0.0, 0.0, 0.0)
    k.neu(*base, 0.02)

    # Strong outer collision at -600 uT
    assert k.neu(*_add_scaled(base, r, -600.0), 0.02) is False
    assert k.seite is True

    # Hold while above 40% of peak (240 uT)
    assert k.neu(*_add_scaled(base, r, -300.0), 0.02) is False
    assert k.seite is True

    # Pass through -200 uT (< 240 uT = 40% of 600) -> releases ~seite, keeps basis_l at rest
    assert k.neu(*_add_scaled(base, r, -200.0), 0.02) is False
    assert k.seite is False
    assert k.an is False

    # Return to 0 (looks like +200 uT vs basis, but 0 vs basis_l) -> MUST stay False!
    assert k.neu(*base, 0.02) is False
    assert k.an is False
    assert k.seite is False


def test_seite_transitions_cleanly_to_inward_contact() -> None:
    k = kontakt.Kontakt("R2")
    r = kontakt.DRUCKRICHTUNG["R2"]
    base = (0.0, 0.0, 0.0)
    k.neu(*base, 0.02)

    assert k.neu(*_add_scaled(base, r, -600.0), 0.02) is False
    assert k.seite is True

    # Genuine inward squeeze (+350 uT along +r) clears seite and triggers inward contact
    assert k.neu(*_add_scaled(base, r, 350.0), 0.02) is True
    assert k.an is True
    assert k.seite is False
    assert k.ursache == "schnell"


def test_pico_kontakt_is_micropython_compatible() -> None:
    import ast

    src = (ROOT / "pico" / "kontakt.py").read_text(encoding="utf-8")
    tree = ast.parse(src)
    imported: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imported.add(alias.name)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imported.add(node.module)
        elif isinstance(node, ast.Attribute) and node.attr == "radians":
            pytest.fail("pico/kontakt.py must not use math.radians (MicroPython compatibility)")
    assert imported == {"math"}


def _write_calibration_csv(
    path: Path,
    true_dirs: dict[str, tuple[float, float, float]],
    rest_fields: dict[str, tuple[float, float, float]] | None = None,
    with_creep: bool = True,
) -> None:
    import csv

    names = list(true_dirs.keys())
    header = ["pc_zeit", "ms"]
    for n in names:
        header += [f"{n}x", f"{n}y", f"{n}z", f"{n}b"]
    header.append("kontakt")

    rest = rest_fields or {n: (0.0, 0.0, 0.0) for n in names}

    # Build 3 crisp presses (peak 800 uT) separated by rest + optional negative creep overshoot
    dt_ms = 20
    profile: list[float] = []
    profile += [0.0] * 25  # 0.5 s initial rest
    for _ in range(3):
        profile += [200.0, 500.0, 800.0, 800.0, 800.0, 500.0, 300.0]
        if with_creep:
            # Release below 40% (300 < 320), then rebound/creep to -180 uT and decay to 0
            profile += [-180.0, -140.0, -100.0, -60.0, -30.0]
        profile += [0.0] * 100  # 2.0 s rest

    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        for idx, mag in enumerate(profile):
            ms = idx * dt_ms
            row: list[str] = [f"{1700000000.0 + ms / 1000.0:.3f}", str(ms)]
            for n in names:
                rx, ry, rz = true_dirs[n]
                bx, by, bz = rest[n]
                x = bx + rx * mag
                y = by + ry * mag
                z = bz + rz * mag
                b = math.sqrt(x * x + y * y + z * z)
                row += [f"{x:.1f}", f"{y:.1f}", f"{z:.1f}", f"{b:.1f}"]
            row.append("-")
            w.writerow(row)


def test_kontakt_vergleich_richtung_recovers_normal_inverted_and_rotated_vectors(tmp_path: Path) -> None:
    import subprocess

    sys.path.insert(0, str(ROOT / "pc"))
    import kontakt_vergleich  # noqa: E402

    # 1. Normal prototype polarity (DRUCKRICHTUNG verbatim) + strong negative post-release creep
    csv_norm = tmp_path / "calib_normal.csv"
    _write_calibration_csv(csv_norm, dict(kontakt.DRUCKRICHTUNG), with_creep=True)
    measured_norm = kontakt_vergleich.messe_richtungen(str(csv_norm))
    assert set(measured_norm.keys()) == {"L1", "L2", "R1", "R2"}
    for name, exp_vec in kontakt.DRUCKRICHTUNG.items():
        assert _angle_deg(measured_norm[name], exp_vec) < 2.0

    # 2. V2.0-A hardware: L1/R1 inverted polarity, L2/R2 rotated +22 deg by magnet dome
    l1_inv = tuple(-c for c in kontakt.DRUCKRICHTUNG["L1"])
    r1_inv = tuple(-c for c in kontakt.DRUCKRICHTUNG["R1"])
    l2_rot = _rotate_toward(kontakt.DRUCKRICHTUNG["L2"], _orthogonal_unit(kontakt.DRUCKRICHTUNG["L2"]), 22.0)
    r2_rot = _rotate_toward(kontakt.DRUCKRICHTUNG["R2"], _orthogonal_unit(kontakt.DRUCKRICHTUNG["R2"]), 22.0)
    expected = {"L1": l1_inv, "L2": l2_rot, "R1": r1_inv, "R2": r2_rot}

    csv_dev = tmp_path / "calib_dev.csv"
    _write_calibration_csv(csv_dev, expected, with_creep=True)
    measured = kontakt_vergleich.messe_richtungen(str(csv_dev))
    assert set(measured.keys()) == {"L1", "L2", "R1", "R2"}
    for name, exp_vec in expected.items():
        assert _angle_deg(measured[name], exp_vec) < 2.0, f"{name} mismatch: {measured[name]} vs {exp_vec}"

    # 3. CLI invocation (`--richtung`) with raw values & mixed z polarity (no git commit 737eb0a needed!)
    csv_raw = tmp_path / "calib_raw.csv"
    rest_mixed = {
        "L1": (1200.0, -300.0, 5093.0),
        "L2": (-900.0, 200.0, -5010.0),
        "R1": (1100.0, 400.0, 5069.0),
        "R2": (-1000.0, -150.0, -5182.0),
    }
    _write_calibration_csv(csv_raw, expected, rest_fields=rest_mixed, with_creep=True)
    res = subprocess.run(
        [sys.executable, str(ROOT / "pc" / "kontakt_vergleich.py"), str(csv_raw), "--richtung"],
        check=True,
        capture_output=True,
        text=True,
    )
    assert "DRUCKRICHTUNG = {" in res.stdout
    assert '"L1":' in res.stdout and '"R2":' in res.stdout
    assert "gegenlaeufige Magnetpolung" in res.stdout
    measured_raw = kontakt_vergleich.messe_richtungen(str(csv_raw))
    for name, exp_vec in expected.items():
        assert _angle_deg(measured_raw[name], exp_vec) < 2.0


@pytest.mark.parametrize("peak_ut,ramp_s", [(800.0, 0.5), (1000.0, 1.0), (1500.0, 2.0)])
def test_seite_smooth_opposite_release_never_causes_false_inward_contact(peak_ut: float, ramp_s: float) -> None:
    k = kontakt.Kontakt("L1")
    r = kontakt.DRUCKRICHTUNG["L1"]
    base = (0.0, 0.0, 0.0)
    k.neu(*base, 0.02)

    # Strong outer collision
    assert k.neu(*_add_scaled(base, r, -peak_ut), 0.02) is False
    assert k.seite is True

    # Smooth linear release back to 0 over ramp_s at 50 Hz
    steps = int(round(ramp_s / 0.02))
    for step in range(1, steps + 1):
        mag = -peak_ut * (1.0 - step / steps)
        assert k.neu(*_add_scaled(base, r, mag), 0.02) is False
    assert k.an is False
    assert k.seite is False

    # Remain at rest for 0.5 s -> still no false inward or side trigger
    for _ in range(25):
        assert k.neu(*base, 0.02) is False
        assert k.seite is False


def test_seite_strong_lateral_release_does_not_retrigger_on_return() -> None:
    k = kontakt.Kontakt("R1")
    r = kontakt.DRUCKRICHTUNG["R1"]
    ortho = _orthogonal_unit(r)
    base = (0.0, 0.0, 0.0)
    k.neu(*base, 0.02)

    # Strong 2000 uT lateral collision
    assert k.neu(*_add_scaled(base, ortho, 2000.0), 0.02) is False
    assert k.seite is True

    # Drops below 40% (800 uT) -> releases at 790 uT
    assert k.neu(*_add_scaled(base, ortho, 790.0), 0.02) is False
    assert k.seite is False

    # Continuing back toward rest (250 uT -> 0) must NOT re-trigger ~seite or inward contact
    for mag in (250.0, 100.0, 0.0):
        assert k.neu(*_add_scaled(base, ortho, mag), 0.02) is False
        assert k.seite is False
        assert k.an is False


def test_dt_non_positive_and_nan_are_numerically_stable() -> None:
    sys.path.insert(0, str(ROOT / "pc"))
    import kontakt_vergleich  # noqa: E402

    for det in (kontakt.Kontakt("L1"), kontakt_vergleich._RichtungsfreiKontakt()):
        assert det.neu(10.0, 20.0, 30.0, 0.02) is False
        b0 = list(det.basis)
        bl0 = list(det.basis_l)
        for bad_dt in (0.0, -10.0, float("nan")):
            assert det.neu(50.0, -40.0, 70.0, bad_dt) is False
            assert det.basis == b0
            assert det.basis_l == bl0
            assert all(math.isfinite(v) for v in det.basis)
            assert all(math.isfinite(v) for v in det.basis_l)


