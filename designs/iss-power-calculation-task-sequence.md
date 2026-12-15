---
type: design
id: iss-power-calculation-task-sequence
title: Aufgabensequenz von Flächenberechnung über Solarkonstante und Wirkungsgrad zu momentaner Leistung und Auslastung
description: "Die Aktivität gliedert die Arbeit in eine festgelegte Schrittfolge: 'Die Aufgabe besteht aus folgenden Teilschritten: • Berechnung der Kollektorfläche der ISS • Berechnung der maximal zur Stromerzeugung vorhandenen St..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-23
sources:
  - id: nielbock-2019
    resource: "http://www.haus-der-astronomie.de/raum-fuer-bildung"
    title: "Nielbock, Markus. (2019). Unterrichtsmaterialien zur ISS-Horizons-Mission von Alexander Gerst: Handreichung für Lehrpersonen: Die Stromversorgung der ISS. http://www.haus-der-astronomie.de/raum-fuer-bildung"
    author: Nielbock, Markus
---

# Aufgabensequenz von Flächenberechnung über Solarkonstante und Wirkungsgrad zu momentaner Leistung und Auslastung

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
Die Aktivität gliedert die Arbeit in eine festgelegte Schrittfolge: 'Die Aufgabe besteht aus folgenden Teilschritten: • Berechnung der Kollektorfläche der ISS • Berechnung der maximal zur Stromerzeugung vorhandenen Strahlungsleistung der Sonne', gefolgt von der Ermittlung von Spannung und Stromstärke, der Berechnung der elektrischen Leistung und der Beantwortung von Fragen. Jeder Schritt baut auf dem vorherigen auf, von der Geometrie über die Physik der Solarkonstante bis zur Interpretation realer Messwerte.

## Design Implications

### Context
#### Requirements
- Hintergrundinformationen der Handreichung liefern die für die Flächen- und Leistungsberechnung benötigten Angaben wie Kollektorabmessungen und Solarkonstante
#### Constraints
- 

### Target Learners
- Schülerinnen und Schüler der Klassen 7/8

### Learning Goals
- Schrittweises physikalisches Modellieren eines realen Energiesystems
- Anwendung von Flächen-, Leistungs- und Wirkungsgradformeln

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Kollektorfläche berechnen** (anwenden): [Application](../elements/application.md). Die Lernenden berechnen die Kollektorfläche der ISS als geometrischen Ausgangspunkt der Aufgabe.
2. **Strahlungsleistung berechnen** (anwenden): [Application](../elements/application.md). Die Lernenden berechnen über die Solarkonstante die maximal zur Stromerzeugung vorhandene Strahlungsleistung der Sonne.
3. **Spannung und Stromstärke ermitteln** (ermitteln): no wiki element named. Die Lernenden ermitteln Spannung und Stromstärke als Zwischengrößen des realen Energiesystems.
4. **Elektrische Leistung berechnen** (berechnen): [Application](../elements/application.md). Die Lernenden berechnen aus den ermittelten Größen die elektrische Leistung.
5. **Fragen beantworten** (interpretieren): [Data Analysis](../elements/data-analysis.md). Die Lernenden beantworten Fragen und interpretieren reale Messwerte des Systems.

## Related Designs
- 

## Examples
-

## Key Sources
- Nielbock, Markus. (2019). Unterrichtsmaterialien zur ISS-Horizons-Mission von Alexander Gerst: Handreichung für Lehrpersonen: Die Stromversorgung der ISS. http://www.haus-der-astronomie.de/raum-fuer-bildung
