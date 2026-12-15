---
type: design
id: smartphone-sensor-home-lab-uncertainty-activity
title: Home-lab activity using smartphone sensors and Phyphox to teach error analysis and uncertainties
description: A home-lab experimental activity in which students use the built-in sensors of their own smartphones, accessed through the Phyphox app, to record hundreds or thousands of repeated measurements in seconds and analyse f...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: martín-monteiro-2024
    resource: "https://arxiv.org/abs/2212.00590"
    title: "Martín Monteiro, Cecilia Stari and Arturo C. Martí (2024). A home-lab to study uncertainties using smartphone sensors and determine the optimal number of measurements. https://arxiv.org/abs/2212.00590"
    author: Martín Monteiro, Cecilia Stari and Arturo C. Martí
---

# Home-lab activity using smartphone sensors and Phyphox to teach error analysis and uncertainties

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q1` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A home-lab experimental activity in which students use the built-in sensors of their own smartphones, accessed through the Phyphox app, to record hundreds or thousands of repeated measurements in seconds and analyse fluctuations, histograms and Gaussian fits. The article proposes these experiments, performable at home, "to teach error and uncertainties", and reports the activity can be "carried out in an agile way, without waiting times", leaving more time for discussion.

## Design Implications

### Context
#### Requirements
- Students need access to a smartphone with built-in sensors and an app (the article uses Phyphox) to record and analyse the repeated measurements.
#### Constraints
- The optimal-number estimate "is optimistic and must be examined in case of having other sources of systematic errors".

### Target Learners
- first-year science and engineering students in introductory laboratory courses

### Learning Goals
- statistical treatment of errors and uncertainties
- interpreting histograms, mean values and standard deviations

### Claims
- Optimal Number Of Measurements Matches Digital Resolution [+M]
- [Didactic Advantages Smartphone Uncertainty Home Lab](../claims/didactic-advantages-smartphone-uncertainty-home-lab.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Record measurements** (collect data): [Experimentation](../elements/experimentation.md). Use the built-in sensors of their own smartphones through Phyphox to record hundreds or thousands of repeated measurements in seconds.
2. **Analyse fluctuations** (analyse data): [Data Analysis](../elements/data-analysis.md). Analyse fluctuations, histograms and Gaussian fits of the recorded measurements to learn the statistical treatment of errors and uncertainties.
3. **Discuss results** (discuss): no wiki element named. Use the time freed by the agile, wait-free measurements for discussion of the error analysis.

## Related Designs
- 

## Examples
-

## Key Sources
- Martín Monteiro, Cecilia Stari and Arturo C. Martí (2024). A home-lab to study uncertainties using smartphone sensors and determine the optimal number of measurements. https://arxiv.org/abs/2212.00590
