---
type: design
id: authentic-mission-data-measurement-series-pattern
title: "Muster: Authentische Missionsdaten + statistische Messreihenauswertung als Unterrichtsdesign"
description: "Das Unterrichtsmuster verbindet authentische historische Daten mit formaler Statistik: Aus mehreren Signal-Echo-Paaren wird eine Messreihe gebildet, deren arithmetischer Mittelwert als Näherung für den wahren Wert die..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-18
sources:
  - id: markus-nielbock-2019
    resource: "https://arxiv.org/abs/1912.05455"
    title: "Markus Nielbock. (2019). Unterrichtsmaterialien zum 50-jährigen Jubiläum von Apollo 11: Handreichung für Lehrpersonen: Wo ist Apollo 11?. arXiv preprint. https://arxiv.org/abs/1912.05455"
    author: Markus Nielbock
---

# Muster: Authentische Missionsdaten + statistische Messreihenauswertung als Unterrichtsdesign

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
Das Unterrichtsmuster verbindet authentische historische Daten mit formaler Statistik: Aus mehreren Signal-Echo-Paaren wird eine Messreihe gebildet, deren arithmetischer Mittelwert als Näherung für den wahren Wert dient, ergänzt um Standardabweichung und Standardfehler des Mittelwerts (SEM). 'Um dem wahren Wert x möglichst nahe zu kommen, bedient man sich statistischer Verfahren, die auf einer möglichst großen Anzahl von Messungen beruhen.' Der Abschluss ist ein Vergleich des Messergebnisses mit dem wahren Wert inklusive prozentualer Abweichung.

## Design Implications

### Context
#### Requirements
- Mehrere Messungen derselben Größe (Messreihe); optional Tabellenkalkulation mit Funktionen MITTELWERT, STABW.S, ANZAHL
#### Constraints
- Der Mittelwert einer Stichprobe ist nur eine Näherung für den wahren Wert; systematische Unsicherheiten bleiben zunächst unberücksichtigt

### Target Learners
- Sekundarschülerinnen und -schüler (Klassen 10–13)

### Learning Goals
- Umgang mit Messunsicherheiten
- Mittelwert, Standardabweichung und SEM anwenden
- kritische Diskussion von Messergebnissen

### Claims
- Apollo11 Echo Ranging Solution Example 2 4 Percent [+M]
- Apollo11 Systematic Uncertainty Acceptable School Experiment [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Messreihe bilden** (Daten erfassen): [Data Analysis](../elements/data-analysis.md). Aus mehreren Signal-Echo-Paaren der authentischen Missionsdaten bilden die Lernenden eine Messreihe derselben Größe.
2. **Statistische Auswertung** (Kennwerte anwenden): [Application](../elements/application.md). Lernende berechnen arithmetischen Mittelwert, Standardabweichung und Standardfehler des Mittelwerts, optional per Tabellenkalkulation.
3. **Ergebnisvergleich** (Bewerten): no wiki element named. Abschließend vergleichen die Lernenden ihr Messergebnis mit dem wahren Wert und bestimmen die prozentuale Abweichung.

## Related Designs
- Apollo11 Audio Echo Ranging Activity

## Examples
-

## Key Sources
- Markus Nielbock. (2019). Unterrichtsmaterialien zum 50-jährigen Jubiläum von Apollo 11: Handreichung für Lehrpersonen: Wo ist Apollo 11?. arXiv preprint. https://arxiv.org/abs/1912.05455
