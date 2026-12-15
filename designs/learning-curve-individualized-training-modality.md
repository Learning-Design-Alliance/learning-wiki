---
type: design
id: learning-curve-individualized-training-modality
title: Learning curve-based individualized training modality for simulator skill acquisition
description: "The article introduces a competency-based training modality in which each trainee's individualized learning curve is generated from their first 16 simulator procedures using a previously validated exponential equation..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-07
sources:
  - id: jiang-luyang-2023
    resource: "https://doi.org/10.1097/SIH.0000000000000739"
    title: "Jiang Luyang, Yang Qingyue, Li Qingyue, Jiang Bailin, Laba Ciren, Feng Yi. (2023). Optimal Duration of High-Fidelity Simulator Training for Bronchoscope-Guided Intubation: A Noninferiority Randomized Trial. Simulation in Healthcare. https://doi.org/10.1097/SIH.0000000000000739"
    author: Jiang Luyang, Yang Qingyue, Li Qingyue, Jiang Bailin, Laba Ciren, Feng Yi
---

# Learning curve-based individualized training modality for simulator skill acquisition

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article introduces a competency-based training modality in which each trainee's individualized learning curve is generated from their first 16 simulator procedures using a previously validated exponential equation, and training continues until the individualized end point is achieved. The trainees stop when "the following procedure time fell into the 95% CI of the asymptote 3 consecutive times," meaning performance has reached the curve's plateau. This replaces time-based training with skill-acquisition-based training, addressing variable learning pace among trainees.

## Design Implications

### Context
#### Requirements
- A simulator that automatically records procedure time and performance scores so individual learning curves can be fitted
- At least 16 initial training procedures to generate the individualized learning curve before end-point assessment
#### Constraints
- Some simulation training may not be construed by a learning curve, per the authors
- Whether the method detects trainees who require more time was not investigated in this study

### Target Learners
- Anesthesiology residents and interns who are novices at FOB intubation

### Learning Goals
- Acquisition of basic flexible optical bronchoscopic intubation skill

### Claims
- [Learning Curve Training Noninferior Fob Intubation](../claims/learning-curve-training-noninferior-fob-intubation.md) [+M]
- [Individualized Training Shorter Duration Fewer Procedures](../claims/individualized-training-shorter-duration-fewer-procedures.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Initial simulator practice** (Practice): [Practice](../elements/practice.md). Performs repeated simulator procedures so that enough performance data exists to fit a personal learning curve.
2. **Learning curve generation** (Assess): [Assess performance](../elements/assess-performance.md). Has an individual learning curve fitted from the recorded procedure times and scores of the first 16 procedures.
3. **Train to individual end point** (Master): [Competency-Based Learning](../elements/competency-based-learning.md). Continues simulator training until performance reaches the curve's plateau, defined as three consecutive procedures within the asymptote's confidence interval.

## Principles Applied
- [Competency-Based Assessment](../principles/competency-based-assessment.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Jiang Luyang, Yang Qingyue, Li Qingyue, Jiang Bailin, Laba Ciren, Feng Yi. (2023). Optimal Duration of High-Fidelity Simulator Training for Bronchoscope-Guided Intubation: A Noninferiority Randomized Trial. Simulation in Healthcare. https://doi.org/10.1097/SIH.0000000000000739
