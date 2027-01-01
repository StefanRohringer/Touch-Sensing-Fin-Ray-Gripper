# Symmetrisch verjüngter 1-Stück-Fin-Ray-Finger V2.0-A (2-Finger / 4-Sensor-Upgrade)

![Technisches Maßblatt Lamelle V2.0-A](../zeichnungen/Massblatt_Lamelle_V2.0A.png)

> **Mechanisches Drop-in-Upgrade für `Basis_V1.8.1_PLA`:** Ersetzt die bisherigen **4 schmalen Einzellamellen** (`V1.6-N`, je zwei nebeneinander pro Seite) durch **2 symmetrisch verjüngte, hochgradig robuste 1-Stück-TPU-Fin-Ray-Finger (`28,04 → 15,00 mm`)**. Alle 4 `MLX90393` 3D-Magnetometer (`L1, L2, R1, R2`), die Verkabelung und die Host-Software bleiben unverändert; nach dem Einkleben der Magnete wird einmalig die `DRUCKRICHTUNG` in `pico/kontakt.py` kalibriert (~5 Minuten, siehe Abschnitt 4).

---

## 1. Technische Highlights von V2.0-A

1. **Ein massives Stück – symmetrisch verjüngt (`28,04 mm` Basis → `15,00 mm` Spitze, `4,27°` je Seite):**
   * Kein Mittelspalt mehr im Stegwerk: Dünne Stifte, Schrauben, Kabel oder Platinenkanten können nirgendwo mehr dazwischenrutschen.
   * Die schlanke `15,0 mm` Spitze greift gezielt zwischen eng stehende Bauteile.
   * **100 % plan auf `Z = 0` druckbar:** Weil beide `4,27°`-Seitenflächen als durchgehende Ebenen konstruiert sind (wie beim Seeed `Soft_Gripper_Finger.step`), liegt die STL auf einer Seitenfläche **von der Fußsohle bis zur Fingerspitze vollflächig plan auf dem PEI-Druckbett (`Z = 0,000 mm`)** – mit durchlaufenden, unzerreißbaren `XY`-Wandlinien durch jede Rippe und jede Blattfeder!
2. **Freistehender, biege-entkoppelter Magnet-Dom (`1,70 mm` Entkopplungskanal):**
   * Beim Greifen schieben die Parallelblattfedern den `Querbalken` nach **hinten (`+x`)**, während die konkave Fin-Ray-Verformung die schräge Rückenwand nach **vorn (`-x`)** zieht.
   * Ein durchgehender **`1,70 mm` Entkopplungskanal** trennt den runden **Magnet-Dom (`R = 2,98 mm`, `≥ 0,84 mm` konzentrische Ringwand + `21 mm` Vollkern)** komplett vom elastischen Rückenscharnier (`1,35 → 1,85 mm`):
     * **Kein Gegenzug** der Rückenwand gegen das Kraftsignal,
     * **Unverfälschtes Kontakthöhen-Signal (`ΔBy / ΔBx`)** über die Momentenneigung des `Querbalkens` (Spitze vs. Basis),
     * **0 % Schälspannung** auf der Klebenaht der `Ø 4 × 2 mm` N35-Magnete (`2×` bündig versenkte Taschen `Ø 4,24 × 2,12 mm`),
     * **Volle Fin-Ray-Beweglichkeit** bis hinunter zum `Querbalken`.
3. **Progressiv abgestufte `20,5°`-Fin-Ray-Rippen (`10×`, `1,62 → 1,24 mm`):**
   * Kurze Rippen nahe der Spitze wären bei konstanter Dicke um $\sim(L_{\text{unten}}/L_{\text{oben}})^3 \approx 40\times$ steifer als lange Basisrippen. Die kontinuierliche Abstufung von **`1,62 mm` unten (knickstabil bei schweren Teilen)** auf **`1,24 mm` oben (feinfühlig adaptiv)** sorgt für satten Formschluss über die gesamte Fingerlänge.
4. **`6×` feine Spitzen-Grippen (`Detail X`) + Schaufel-Lippe:**
   * Oberhalb der kräftigen Haupt-Sägezähne (`0,54 mm` tief, `2,20 mm` Teilung) sitzen vorn auf der Keilspitze **`6×` feine Mikro-Grippen (`0,36 mm` tief, `1,22 mm` Feinteilung)** für sicheren Halt beim Pinzetten-Griff an der Spitze, kombiniert mit der scharfen Schaufel-Lippe (`x = -2,28 mm`) für Flachteile.
5. **Anti-Hängen-Parallelfederbasis (`1,90 mm` Messhub) mit symmetrischen geraden Füßen:**
   * **`4× 0,96 mm` Parallelblattfedern** (`L = 8,25 mm`, `R 0,80 mm` Fußradien) über die volle Breite: ~10× seitensteifer, +50 % Gesamtrückstellkraft (~3× mehr Rückzugskraft als eine einzelne `V1.6-N`-Lamelle).
   * **Abgerundete Ski-`Anschlagnabe` (`R 1,30 mm`) + `1,35 mm` Höhenfreigang:** Durch die `4,27°`-Verjüngung ist die Anschlagnabe automatisch nur `|z| ≤ 12,55 mm` breit (`1,64 mm` innerhalb der `±14,19 mm` Anschlagwand-Enden in `Basis V1.8.1`) und überbrückt die beiden `Ø 6,5 mm` Schraublöcher mittig auf Vollmaterial – **kein Einhaken mehr möglich**.
   * **Beide Füße 100 % gerade & symmetrisch** links und rechts des `2,52 mm` Mittelschlitzes (`0,55 × 45°` Einführfase unten, `2× Ø 2,70 mm` Querbohrungen).

---

## 2. Mehr als nur „Teil gegriffen“ – 8 Taktile Fähigkeiten mit 4 Sensoren

Durch das Zusammenspiel aus **elastischer Parallelfeder-Torsion**, **freistehendem Magnet-Dom** und **vier 3-Achsen-Magnetometern (`4 × 3 = 12` Freiheitsgrade `ΔBx, ΔBy, ΔBz`)** spürt der Greifer:

| # | Taktile Fähigkeit | Signalbild (`L1, L2, R1, R2`) | Praktischer Nutzen für Robotik & Physical AI |
| :- | :--- | :--- | :--- |
| **1** | **Vollgriff & Formschluss** | `L1 ≈ L2` und `R1 ≈ R2` stark | Satter `1,90 mm` Parallelhub bestätigt echten beidseitigen Formschluss statt bloßer Greiferweite. |
| **2** | **Querposition im Greifer (Gier-Torsion)** | `L1 > L2` *(vorn)* · `L1 ≈ L2` *(Mitte)* · `L2 > L1` *(hinten)* | Außermittig gegriffene Teile tordieren die TPU-Parallelfederung elastisch um die Hochachse – ohne jeden Mittelspalt. |
| **3** | **Kontakthöhe entlang des Fingers** | Verhältnis `ΔBy / ΔBx` (Neigung `Querbalken`) | Unterscheidet Griff nahe der Fingerspitze (großes Hebelmoment) von Kontakt nahe der Fingerbasis. |
| **4** | **Schräglage & äußere Kippmomente** | Kreuzmuster: `L1 > L2` bei gleichzeitig `R2 > R1` | Erkennt verkippt gegriffene Bauteile sowie äußere Drehmomente und Hebelkräfte beim Fügen. |
| **5** | **Touchdown-Erkennung (0-mm-Ablage)** | Vertikaler Scherimpuls `ΔBz / ΔBx / ΔBy` | Spürt beim Absetzen auf Tisch oder empfindlichen Stapeln sofort den Bodenkontakt → sanftes Öffnen mit **0 mm Fallhöhe**. |
| **6** | **Oberflächen- & Flachteil-Tasten** | Spitzenimpuls beim langsamen Absenken | Die `15 mm` schmale Keilspitze mit `6×` Feingrippen & Schaufel-Lippe ertastet Höhen (`Z = 0`) und greift Flachteile ab `1,5–1,8 mm` (auch schwarz/spiegelnd/transparent). |
| **7** | **Seiten- & Außenkollisionen** | Richtungs-Flag `~seite` (Außen-/Querfeld) | Unterscheidet Greifdruck innen von seitlichem Anstoßen an Kartonwänden, Behältern oder Nachbarteilen. |
| **8** | **Materialhärte & Rutsch-Wache** | Steigung `µT / mm` beim Schließen · Feldeinbruch im Hub | Klassifiziert Nachgiebigkeit (*hart / mittel / weich*) und erkennt Rutschen beim Anheben sofort. |

---

## 3. 3D-Druck-Anleitung (Bambu Lab P2S / P1S / X1C · TPU 95A)

* **Datei:** `druck/Lamelle_V2.0A_2Finger_TPU.stl` (**2× identisch drucken** – passt links und rechts; `~18,3 g` TPU je Finger).
* **Drucklage:** **Flach auf der `4,27°`-Seitenfläche liegend (`Z = 0,000 mm`)** exakt so lassen, wie die STL geladen wird (**nicht drehen / nicht aufstellen!**).
* **Filament:** Weiches **TPU 95A** (oder `TPU 90A / PEBA 90A`) über die **externe Spule** zuführen (AMS umgehen, vorab bei `65 °C` trocknen).

### Empfohlene Slicer-Einstellungen in Bambu Studio (`0,4 mm` Düse, Textured PEI Plate)

| Parameter | Empfohlener Wert | Hinweis |
| :--- | :--- | :--- |
| **Profil** | **`0.20mm Standard @BBL P2S`** (*Generic TPU*) | Vollflächige erste Schicht über die gesamte `87,4 mm` Fingerlänge. |
| **Wandgenerator & Wände** | **`Arachne`** · **`4` Wandlinien (Wall Loops)** | Druckt alle 10 Rippen (`1,62 → 1,24 mm`), den Magnet-Dom und alle 4 Parallelfedern (`0,96 mm`) aus durchlaufenden `XY`-Linien. |
| **Füllung (Infill)** | **`100 %`** (*Geradlinig / Rectilinear*) | Massive Schraubfüße, massiver Magnet-Dom und kantenstabile Keilspitze. |
| **Support (Stützstruktur)** | **Alle Rippen, Magnet-Dom & Federn: `0 Support`** | Optional nur im offenen `2,52 mm` Fußschlitz unten kleine Stütze (`Normal / Snug`, Schwelle `15°`), falls perfekt scharfe innere Schlitzkante gewünscht. |
| **Brim** | **`AUS` (`No-brim`)** | Große plane PEI-Auflagefläche; umlaufende `0,42 × 45°` Fase verhindert Elefantenfuß. |
| **Max. Volumengeschwindigkeit** | **`3,5 – 4,0 mm³/s`** · Naht **`Hinten`** | Saubere Oberfläche ohne Fäden (`Avoid crossing walls: EIN`). |

---

## 4. Montage & Umrüstung

1. **Polung vor dem Einkleben prüfen & Magnete einkleben:** Alle vier **`Ø 4 × 2 mm` N35-Neodym-Magnete** erst als Stapel gleich herum markieren und **vor dem Kleben** prüfen, dass alle vier Sensoren (`L1, L2, R1, R2`) dasselbe **`z`-Vorzeichen** im Pico-Ruhefeld bzw. in der Pol-Anzeige von `pc/monitor.sh` zeigen (siehe [`../README.de.md`](../README.de.md), Abschnitte 5.2–5.3). Danach je einen Magneten mit einem Tropfen Sekundenkleber bündig in die beiden seitlichen Taschen (`Ø 4,24 × 2,12 mm`) des Magnet-Doms kleben – alle vier gleich herum, markierte flache Seite nach außen.
2. **Einsetzen & Verschrauben in `Basis_V1.8.1_PLA`:** Den Finger von oben mit seinem symmetrischen Fußschlitz über die beiden `2,0 mm` PLA-Mittelstege schieben und mit den **2 originalen Querschrauben** durch die `Ø 2,70 mm` Bohrungen sichern.
3. **Pflichtschritt – `DRUCKRICHTUNG` kalibrieren:** Nach jeder Umrüstung auf V2.0-A (und nach jedem Neukleben eines Magneten) einmalig in `pc/monitor.sh` eine kurze Aufnahme starten, jeden Finger mehrfach kräftig nach innen drücken, danach `.venv/bin/python pc/kontakt_vergleich.py <datei>.csv --richtung` ausführen, die ausgegebenen `DRUCKRICHTUNG`-Vektoren in `pico/kontakt.py` eintragen und mit `pc/pico_aufspielen.sh` auf den Pico spielen. *Warum nötig:* Der freistehende V2.0-A-Magnet-Dom dreht die Feldvektoren an `L2/R2` um ~17–26°, und ein versehentlich verkehrt herum geklebter Magnet kehrt das Vorzeichen komplett um – die einmalige Kalibrierung stellt eine saubere Erkennung auf jedem Aufbau sicher.
4. **Hand-Gegenprobe & Nullpunkt:** Einmal gegen die Greiffläche bis zum `1,90 mm`-Anschlag drücken (muss frei auf `0` zurückschnellen), im Monitor (`pc/monitor.sh`) neu nullen (`n`) und von Hand gegenprüfen: **Innen-Druck** (Finger zusammendrücken) meldet sauber alle vier Kanäle (`L1 L2 R1 R2`); **Außen-Druck** von außen/seitlich erzeugt **keinen** falschen Innen-Kontakt (starke Außen-/Seitenauslenkung löst das getrennte Flag `~seite` aus).

<!-- Touch-Sensing-Fin-Ray-Gripper  Copyright (C) 2026  Stefan Rohringer. SPDX-License-Identifier: CERN-OHL-S-2.0 (see LICENSE-HARDWARE) -->
