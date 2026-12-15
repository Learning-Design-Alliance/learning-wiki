---
type: design
id: mobile-sensor-error-analysis-lab-activities
title: Mobile-device sensor laboratory activities for teaching error analysis and uncertainties
description: A set of laboratory activities in which students record accelerometer time series with apps such as Physics Toolbox Suite, Androsensor and PhyPhox, and analyse mean values, standard deviations, histograms and σ interv...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-18
sources:
  - id: martín-monteiro-2020
    resource: "https://arxiv.org/abs/2005.13617"
    title: "Martín Monteiro, Cecilia Stari, Cecilia Cabeza, and Arturo C. Martí. (2020). A student experiment on error analysis and uncertainties based on mobile–device sensors. https://arxiv.org/abs/2005.13617"
    author: Martín Monteiro, Cecilia Stari, Cecilia Cabeza, and Arturo C. Martí
---

# Mobile-device sensor laboratory activities for teaching error analysis and uncertainties

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A set of laboratory activities in which students record accelerometer time series with apps such as Physics Toolbox Suite, Androsensor and PhyPhox, and analyse mean values, standard deviations, histograms and σ intervals. The article states that "the lengthy and laborious manipulations necessary in traditional approaches based on repetitive measurements, are avoided allowing teaching to focus on the fundamental concepts." Activities span fluctuation recording, sensor resolution, noise intensities, interval counts, optimal measurement number, photograph steadiness and road quality.

## Design Implications

### Context
#### Requirements
- Smartphones or tablets with built-in triaxial accelerometers
- A sensor-reading app (Physics Toolbox Suite, Androsensor or PhyPhox) with configurable sampling frequency and delayed execution to avoid touching the device when recording starts
#### Constraints
- Experiments described are based on the z direction perpendicular to the screen for clarity
- In the case of the iPhone the manufacturer does not provide sensor range and resolution information

### Target Learners
- first-year engineering and science students

### Learning Goals
- understanding statistical (type A) errors and uncertainties
- interpreting mean values, standard deviations, histograms and normal distributions
- distinguishing precision from accuracy

### Claims
- Smartphone Accelerometer Fluctuations Gaussian [+M]
- Hand Held Smartphone Noise Larger Than Table [+M]
- Sigma Interval Percentages Match Normal [+M]
- Standard Error Decreases Optimal N Observations [+M]
- Smartphone Holding Position Stability [+M]
- Smartphone Accelerometer Road Quality [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Record sensor data** (collect data): [Experimentation](../elements/experimentation.md). Record accelerometer time series with a sensor-reading app, using delayed execution so the device is not touched when recording starts.
2. **Analyse statistics** (analyse): [Data Analysis](../elements/data-analysis.md). Analyse mean values, standard deviations, histograms and σ intervals from the recordings.
3. **Varied lab activities** (apply): no wiki element named. Work through activities on fluctuation recording, sensor resolution, noise intensities, interval counts, optimal measurement number, photograph steadiness and road quality.

## Related Designs
- 

## Examples
-

## Key Sources
- Martín Monteiro, Cecilia Stari, Cecilia Cabeza, and Arturo C. Martí. (2020). A student experiment on error analysis and uncertainties based on mobile–device sensors. https://arxiv.org/abs/2005.13617
