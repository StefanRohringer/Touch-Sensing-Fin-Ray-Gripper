#!/usr/bin/env python3
# Touch-Sensing-Fin-Ray-Gripper  Copyright (C) 2026  Stefan Rohringer
# SPDX-License-Identifier: GPL-3.0-or-later
# This program comes with ABSOLUTELY NO WARRANTY. It is free software, and you are welcome
# to redistribute it under the terms of the GNU GPL, version 3 or later (see LICENSE).

"""Kontakterkennung alt gegen neu an Aufnahmen vergleichen, Druckrichtung messen.

Aufruf (in der venv, z. B. .venv/bin/python pc/kontakt_vergleich.py ...):
  pc/kontakt_vergleich.py messungen/*.csv                 alt (git main) gegen pico/kontakt.py
  pc/kontakt_vergleich.py --alt <rev> datei.csv           anderer Vergleichsstand (git-Revision)
  pc/kontakt_vergleich.py --rampe datei.csv               zusaetzlich kuenstlicher langsamer Druck
  pc/kontakt_vergleich.py --richtung datei.csv            Druckrichtung je Sensor messen (nach
                                                          Neukleben/Umdrehen eines Magneten)

Je Sensor: Zahl der Kontakte, Kontaktzeit, ob am Ende noch Kontakt ist (haengt), Verzug des EIN
(neu minus alt, nur fuer Kontakte, die beide finden), Kontakte nur alt oder nur neu mit Uhrzeit.
CSV-Format wie von pc/start.sh und pc/monitor.sh (README 3.6).
"""
import argparse
import csv
import datetime
import math
import os
import statistics
import subprocess
import sys
import types

PROJEKT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(PROJEKT, "pico"))
import kontakt as NEU  # noqa: E402


def alt_laden(rev):
    quelle = subprocess.run(["git", "-C", PROJEKT, "show", rev + ":pico/kontakt.py"],
                            check=True, capture_output=True, text=True).stdout
    m = types.ModuleType("kontakt_alt")
    exec(compile(quelle, "kontakt_alt.py", "exec"), m.__dict__)
    return m


def erkenner(modul, name):
    if hasattr(modul, "DRUCKRICHTUNG"):
        return modul.Kontakt(name)
    return modul.Kontakt()         # alte Fassung ohne Druckrichtung und Sensorname


def lade(pfad):
    with open(pfad, newline="") as f:
        zeilen = list(csv.reader(f))
    kopf = zeilen[0]
    rumpf = [z for z in zeilen[1:] if len(z) == len(kopf)]
    i = kopf.index("ms")
    namen = [k[:-1] for k in kopf[i + 1:-1:4]]

    def zahl(s):
        try:
            return float(s)
        except ValueError:
            return float("nan")
    w = [[zahl(v) for v in z[:-1]] for z in rumpf]
    t0 = w[0][i] if w else 0.0
    t = [(row[i] - t0) / 1000.0 for row in w]
    pc = [row[0] for row in w] if kopf[0] == "pc_zeit" else None
    xyz = {n: [(row[i + 1 + 4 * k], row[i + 2 + 4 * k], row[i + 3 + 4 * k]) for row in w]
           for k, n in enumerate(namen)}
    return t, pc, namen, xyz


def lauf(k, t, xyz):
    an = [False] * len(t)
    t_prev = None
    for j in range(len(t)):
        x, y, z = xyz[j]
        if x == x and y == y and z == z:
            dt_s = (t[j] - t_prev) if t_prev is not None else 0.02
            an[j] = bool(k.neu(x, y, z, dt_s))
            t_prev = t[j]
        else:
            an[j] = an[j - 1] if j else False
    return an


def stuecke(an):
    erg = []
    start = None
    for j, v in enumerate(an):
        if v and start is None:
            start = j
        elif not v and start is not None:
            erg.append((start, j))
            start = None
    if start is not None:
        erg.append((start, len(an)))
    return erg


def uhr(pc, t, j):
    if pc is None:
        return "%.1f s" % t[j]
    return datetime.datetime.fromtimestamp(pc[j]).strftime("%H:%M:%S")


def vergleichen(pfad, alt):
    t, pc, namen, xyz = lade(pfad)
    diffs = [t[j] - t[j - 1] for j in range(1, len(t)) if t[j] > t[j - 1]]
    dt = statistics.median(diffs) if diffs else 0.02
    dt = dt if dt > 0.0 else 0.02
    print("== %s (%.0f s)" % (os.path.basename(pfad), t[-1] if t else 0))
    print("     %-28s | %-28s | EIN-Verzug neu-alt" % ("alt: Kontakte, Zeit", "neu: Kontakte, Zeit"))
    for n in namen:
        a = lauf(erkenner(alt, n), t, xyz[n])
        b = lauf(erkenner(NEU, n), t, xyz[n])
        sa, sb = stuecke(a), stuecke(b)
        nah = int(0.5 / dt)
        verzug = []
        nur_alt = []
        for i0, i1 in sa:
            treffer = [j0 for j0, j1 in sb if j0 < i1 + nah and j1 > i0]
            if treffer:
                verzug.append(t[treffer[0]] - t[i0])
            else:
                nur_alt.append("%s (%.1f s)" % (uhr(pc, t, i0), t[i1 - 1] - t[i0]))
        nur_neu = ["%s (%.1f s)" % (uhr(pc, t, j0), t[j1 - 1] - t[j0])
                   for j0, j1 in sb if not any(i0 < j1 + nah and i1 > j0 for i0, i1 in sa)]
        print("  %s  %3d  %7.1f s %-9s | %3d  %7.1f s %-9s | %s" % (
            n, len(sa), sum(a) * dt, "HAENGT" if (a and a[-1]) else "",
            len(sb), sum(b) * dt, "HAENGT" if (b and b[-1]) else "",
            "max %+.2f s, Median %+.2f s" % (max(verzug), statistics.median(verzug)) if verzug else "-"))
        if nur_alt:
            print("        nur alt: " + ", ".join(nur_alt))
        if nur_neu:
            print("        nur neu: " + ", ".join(nur_neu))
    return t, namen, xyz


def rampe(t, namen, xyz, alt):
    """Kuenstlicher Druck in Druckrichtung auf die ersten 200 s der Aufnahme (sollte ruhig sein):
    Rampe bis 600 uT, 5 s halten, Loslassen auf 35 % mit Zurueckkriechen (20 s)."""
    print("-- kuenstlicher Druck: Rampe auf 600 uT ab 20 s, 5 s halten, loslassen")
    print("     uT/s | alt: EIN nach / danach   | neu: EIN nach / danach")
    if not t:
        return
    t0 = t[0]
    idx = [j for j, tj in enumerate(t) if tj < t0 + 200.0]
    if not idx:
        return
    tt = [t[j] - t0 for j in idx]
    for n in namen:
        rx, ry, rz = NEU.DRUCKRICHTUNG[n]
        base_v = [xyz[n][j] for j in idx]
        for rate in (5, 10, 20, 50, 100, 300, 3000):
            s0, s1 = 20.0, 20.0 + 600.0 / rate
            s2 = s1 + 5.0
            if s2 + 10.0 > tt[-1]:
                continue
            h = []
            for tj in tt:
                if tj < s0:
                    h.append(0.0)
                elif tj < s1:
                    h.append(rate * (tj - s0))
                elif tj < s2:
                    h.append(600.0)
                else:
                    h.append(210.0 * math.exp(-(tj - s2) / 20.0))
            v = [(bx + hj * rx, by + hj * ry, bz + hj * rz)
                 for (bx, by, bz), hj in zip(base_v, h)]
            zeile = "  %s %5d |" % (n, rate)
            for modul in (alt, NEU):
                an = lauf(erkenner(modul, n), tt, v)
                erste = next((j for j, flag in enumerate(an) if flag), None)
                txt = ("%5.1f s bei %3.0f uT" % (tt[erste] - s0, h[erste])
                       if erste is not None else "nie")
                haengt = any(flag for tj, flag in zip(tt, an) if tj > s2 + 0.5)
                txt += " / " + ("HAENGT" if haengt else "aus")
                zeile += " %-24s |" % txt
            print(zeile)


class _RichtungsfreiKontakt:
    """Eigenstaendige richtungsfreie Kontakterkennung zum Einmessen von DRUCKRICHTUNG.

    Braucht keine Git-Historie und funktioniert auch in einem ZIP-Download ohne .git.
    Nach dem Loslassen wird das Zurueckkriechen in Gegenrichtung zur letzten Spitze
    ausgeblendet (MERKEN_S / TAU_ZURUECK_S + langsame Gegenprobe), damit kein falscher
    Gegenkontakt den gemittelten Richtungsvektor verfaelscht.
    """

    def __init__(self):
        self.ein_ut = NEU.EIN_UT
        self.gegenprobe_ut = NEU.GEGENPROBE_UT
        self.aus_ut = NEU.AUS_UT
        self.aus_anteil = NEU.AUS_ANTEIL
        self.tau_s = NEU.TAU_S
        self.tau_l_s = NEU.TAU_L_S
        self.merken_s = NEU.MERKEN_S
        self.tau_zurueck_s = NEU.TAU_ZURUECK_S
        self.zuruecksetzen()

    def zuruecksetzen(self):
        self.basis = None
        self.basis_l = None
        self.an = False
        self.spitze = 0.0
        self.richtung = (0.0, 0.0, 0.0)
        self.letzte_richtung = None
        self.seit_aus = None

    def neu(self, x, y, z, dt_s):
        if not (dt_s > 0.0):
            dt_s = 0.0
        if self.basis is None:
            self.basis = [x, y, z]
            self.basis_l = [x, y, z]
            return False
        dx, dy, dz = x - self.basis[0], y - self.basis[1], z - self.basis[2]
        d = (dx * dx + dy * dy + dz * dz) ** 0.5

        if self.an:
            if d > self.spitze:
                self.spitze = d
                if d > 0.0:
                    self.richtung = (dx / d, dy / d, dz / d)
            rx, ry, rz = self.richtung
            p = dx * rx + dy * ry + dz * rz
            if p < self.aus_ut or p < self.aus_anteil * self.spitze:
                self.an = False
                self.letzte_richtung = self.richtung
                self.basis = [x, y, z]
                self.seit_aus = 0.0
            return self.an

        lx, ly, lz = x - self.basis_l[0], y - self.basis_l[1], z - self.basis_l[2]
        dl = (lx * lx + ly * ly + lz * lz) ** 0.5
        if self.seit_aus is not None:
            self.seit_aus += dt_s
            if self.seit_aus > self.merken_s:
                self.seit_aus = None

        rueck = False
        rueck_l = False
        if self.seit_aus is not None and self.letzte_richtung is not None:
            rx, ry, rz = self.letzte_richtung
            rueck = (dx * rx + dy * ry + dz * rz) < 0.0
            rueck_l = (lx * rx + ly * ry + lz * rz) < 0.0

        if (not rueck and d > self.ein_ut and dl > self.gegenprobe_ut
                and (dx * lx + dy * ly + dz * lz) > 0.0):
            self.an = True
            self.spitze = d
            self.richtung = (dx / d, dy / d, dz / d)
        else:
            a = self.tau_zurueck_s if rueck else self.tau_s
            self.basis = NEU._nach(self.basis, x, y, z, min(dt_s / a, 1.0))
            al = self.tau_zurueck_s if rueck_l else self.tau_l_s
            self.basis_l = NEU._nach(self.basis_l, x, y, z, min(dt_s / al, 1.0))
        return self.an


def _messe_richtungen_detail(pfad):
    t, _pc, namen, xyz = lade(pfad)
    details = {}
    alle_b = []
    z_median = {}
    for n in namen:
        k = _RichtungsfreiKontakt()
        vek = []
        z_werte = []
        t_prev = None
        for j in range(len(t)):
            x, y, z = xyz[n][j]
            if x != x or y != y or z != z:
                continue
            alle_b.append((x * x + y * y + z * z) ** 0.5)
            z_werte.append(z)
            vor = k.an
            dt_s = (t[j] - t_prev) if t_prev is not None else 0.02
            an = k.neu(x, y, z, dt_s)
            t_prev = t[j]
            if vor and not an and k.spitze > 300.0:
                vek.append(k.richtung)
        if z_werte:
            z_median[n] = statistics.median(z_werte)
        if not vek:
            details[n] = None
            continue
        sx = sum(u[0] for u in vek) / len(vek)
        sy = sum(u[1] for u in vek) / len(vek)
        sz = sum(u[2] for u in vek) / len(vek)
        norm = (sx * sx + sy * sy + sz * sz) ** 0.5
        if norm == 0.0:
            details[n] = None
            continue
        mitte = (sx / norm, sy / norm, sz / norm)
        winkel = [
            math.degrees(math.acos(max(-1.0, min(1.0, u[0] * mitte[0] + u[1] * mitte[1] + u[2] * mitte[2]))))
            for u in vek
        ]
        details[n] = (mitte, len(vek), max(winkel))
    roh_z = z_median if (alle_b and statistics.median(alle_b) > 1000.0) else None
    return details, roh_z


def messe_richtungen(pfad):
    """Misst die mittlere Einheits-Druckrichtung je Sensor aus einer CSV-Aufnahme."""
    details, _roh_z = _messe_richtungen_detail(pfad)
    return {n: val[0] for n, val in details.items() if val is not None}


def richtung(pfad):
    """Mittlere Druckrichtung je Sensor aus Kontakten (> 300 uT) bestimmen und ausgeben."""
    details, roh_z = _messe_richtungen_detail(pfad)
    print("DRUCKRICHTUNG = {")
    for n, val in details.items():
        if val is None:
            print("    # %s: kein Kontakt (> 300 uT)" % n)
            continue
        mitte, anzahl, max_w = val
        print('    "%s": (%.3f, %.3f, %.3f),   # %d Kontakte, hoechstens %.0f Grad daneben' % (
            n, mitte[0], mitte[1], mitte[2], anzahl, max_w))
    print("}")
    if roh_z:
        pos = [n for n, zv in roh_z.items() if zv > 0]
        neg = [n for n, zv in roh_z.items() if zv < 0]
        if pos and neg:
            print("# Hinweis (Rohwerte): unterschiedliche z-Vorzeichen im Ruhefeld erkannt")
            print("#   z > 0: %s | z < 0: %s (gegenlaeufige Magnetpolung)." % (
                ", ".join("%s (%+.0f uT)" % (n, roh_z[n]) for n in pos),
                ", ".join("%s (%+.0f uT)" % (n, roh_z[n]) for n in neg)))
            print("#   Die ausgegebenen DRUCKRICHTUNG-Vektoren gleichen das automatisch aus.")
    return {n: val[0] for n, val in details.items() if val is not None}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("dateien", nargs="+")
    ap.add_argument("--alt", default="main", help="git-Revision der alten kontakt.py (Standard main)")
    ap.add_argument("--rampe", action="store_true", help="kuenstlichen langsamen Druck pruefen")
    ap.add_argument("--richtung", action="store_true", help="Druckrichtung je Sensor messen")
    a = ap.parse_args()
    if a.richtung:
        for p in a.dateien:
            print("== " + p)
            richtung(p)
        return
    alt = alt_laden(a.alt)
    for p in a.dateien:
        t, namen, xyz = vergleichen(p, alt)
        if a.rampe:
            rampe(t, namen, xyz, alt)


if __name__ == "__main__":
    main()
