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
