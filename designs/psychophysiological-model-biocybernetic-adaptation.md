---
type: design
id: psychophysiological-model-biocybernetic-adaptation
title: Psychophysiological model of firearms training for biocybernetic adaptation
description: The article proposes a psychophysiological model characterizing the difference between resting states and active shooting states in VR, in both brain responses and sympathetic signatures, as the basis for a biocyberne...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-22
sources:
  - id: muñoz-je-2020
    resource: "https://doi.org/10.3389/fpsyg.2020.00683"
    title: "Muñoz JE, Quintero L, Stephens CL and Pope AT (2020) A Psychophysiological Model of Firearms Training in Police Officers: A Virtual Reality Experiment for Biocybernetic Adaptation. Front. Psychol. 11:683. https://doi.org/10.3389/fpsyg.2020.00683"
    author: Muñoz JE, Quintero L, Stephens CL and Pope AT
---

# Psychophysiological model of firearms training for biocybernetic adaptation

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 2 studies (2 causal), `q2` · 0 of 2 report an effect size · 1 claim rests on one study

## Description
The article proposes a psychophysiological model characterizing the difference between resting states and active shooting states in VR, in both brain responses and sympathetic signatures, as the basis for a biocybernetic adaptation layer. The article states that "A psychophysiological model based on empirical ﬁndings under various levels of challenge is an integral part of the design of a biocybernetic adaptation layer that creates real-time modulations in simulation diﬃculty based on targeted physiological responses". The model identifies frontal theta as a concentration (mental focus) metric and HR as a calmness (cardiovascular regulation) metric, and specifies the physiological variable values to be targeted by the adaptive system.

## Design Implications

### Context
#### Requirements
- empirical characterization of physiological responses across difficulty levels in the target population
- the BL Engine to translate model thresholds into real-time simulation modulations
#### Constraints
- The model was derived for the trained police officer population in this study (n = 10) and has not been validated in a controlled experiment
- HR differences were largely the same across all simulation difficulties, a data-variability challenge for real-time implementation

### Target Learners
- trained police officers in VR firearms training

### Learning Goals
- cognitive readiness and physiological self-regulation (calmness and concentration) while shooting

### Claims
- [Frontal Theta Easy Hard Difficulty Vr Shooting](../claims/frontal-theta-easy-hard-difficulty-vr-shooting.md) [+M]
- [Hr Hrv Baseline Versus Shooting Difficulties](../claims/hr-hrv-baseline-versus-shooting-difficulties.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Baseline rest** (calibrate): no wiki element named. Establishes the learner's resting-state physiological values that the model contrasts with shooting states.
2. **VR shooting under challenge** (practice): [Simulation](../elements/simulation.md). Shoots in the VR firearms simulation across difficulty levels while brain and cardiovascular responses are recorded.

## Related Designs
- Bl Engine Biocybernetic Loop Tool

## Examples
-

## Key Sources
- Muñoz JE, Quintero L, Stephens CL and Pope AT (2020) A Psychophysiological Model of Firearms Training in Police Officers: A Virtual Reality Experiment for Biocybernetic Adaptation. Front. Psychol. 11:683. https://doi.org/10.3389/fpsyg.2020.00683
