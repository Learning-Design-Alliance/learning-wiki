---
type: design
id: apollo11-audio-echo-ranging-activity
title: "Lehrmaterial 'Wo ist Apollo 11?': Echo-Analyse von Apollo-11-Funkverkehr zur Bestimmung der Mondentfernung"
description: Ein Unterrichtsmaterial für die Klassen 10–13, in dem Lernende Audiodateien des Funkkontakts zwischen der NASA-Bodenstation in Houston und der Apollo-11-Crew auswerten.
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

# Lehrmaterial 'Wo ist Apollo 11?': Echo-Analyse von Apollo-11-Funkverkehr zur Bestimmung der Mondentfernung

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
Ein Unterrichtsmaterial für die Klassen 10–13, in dem Lernende Audiodateien des Funkkontakts zwischen der NASA-Bodenstation in Houston und der Apollo-11-Crew auswerten. 'Durch Echos in der Funkübertragung ermitteln sie die Signallaufzeit und somit die Entfernung zwischen Erde und Mond.' Die Analyse erfolgt mit der kostenlosen Software Audacity anhand der Datei 175-AAA.mp3 aus dem Internet Archive; Dauer 90 bis 150 Minuten. Lernziele umfassen das Auswerten des Original-Funkverkehrs, das Errechnen der Signallaufzeit und den Vergleich mit dem tatsächlichen Wert.

## Design Implications

### Context
#### Requirements
- Computer mit Kopfhörer je Gruppe und die Software Audacity; 'Für die Auswertung werden zwingend Computer benötigt. Tablets sind ungeeignet.'
- Arbeitsblätter, Taschenrechner, optional Tabellenkalkulationssoftware und für eine Teilaufgabe optional Internetzugang
#### Constraints
- Systematische Verzögerungen durch Funk- und Kabelstrecken sowie Signalverarbeitung auf der Erde werden zunächst vernachlässigt und erst am Ende abgeschätzt

### Target Learners
- Schülerinnen und Schüler der Klassen 10–13

### Learning Goals
- Signallaufzeit und Lichtgeschwindigkeit
- Entfernungsbestimmung durch Ranging
- Statistische Auswertung von Messreihen (Mittelwert, Standardabweichung, SEM)

### Claims
- Apollo11 Echo Ranging Solution Example 2 4 Percent [+M]
- Apollo11 Systematic Uncertainty Acceptable School Experiment [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Echo analysis** (Analyze): [Data Analysis](../elements/data-analysis.md). Evaluate the original Apollo 11 radio-traffic audio files with Audacity to locate the echoes.
2. **Signal timing** (Measure): no wiki element named. Determine the signal travel time from the echoes in the radio transmission.
3. **Measurement statistics** (Compute): [Data Analysis](../elements/data-analysis.md). Statistically evaluate the measurement series using mean, standard deviation, and SEM.
4. **Distance check** (Compare): no wiki element named. Compare the calculated Earth–Moon distance with the actual value.
5. **Error estimate** (Estimate): no wiki element named. Estimate the systematic delays from radio and cable routes and ground signal processing that were initially neglected.

## Related Designs
- 

## Examples
-

## Key Sources
- Markus Nielbock. (2019). Unterrichtsmaterialien zum 50-jährigen Jubiläum von Apollo 11: Handreichung für Lehrpersonen: Wo ist Apollo 11?. arXiv preprint. https://arxiv.org/abs/1912.05455
