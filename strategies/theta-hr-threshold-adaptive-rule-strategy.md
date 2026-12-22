---
type: strategy
id: theta-hr-threshold-adaptive-rule-strategy
title: Adaptive rule using frontal theta and heart rate thresholds to modulate VR simulation difficulty in real time
description: "The authors translate their psychophysiological model into an implementable adaptive rule in the BL Engine: averaged physiological data from receiver blocks is compared against threshold values inferred from the model..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-22
sources:
  - id: muñoz-je-2020
    resource: "https://doi.org/10.3389/fpsyg.2020.00683"
    title: "Muñoz JE, Quintero L, Stephens CL and Pope AT (2020) A Psychophysiological Model of Firearms Training in Police Officers: A Virtual Reality Experiment for Biocybernetic Adaptation. Front. Psychol. 11:683. https://doi.org/10.3389/fpsyg.2020.00683"
    author: Muñoz JE, Quintero L, Stephens CL and Pope AT
---

# Adaptive rule using frontal theta and heart rate thresholds to modulate VR simulation difficulty in real time

> **Strategy** · [All strategies](index.md)
> **Evidence** · 3 claims (2 for, 1 mixed) · 2 studies (2 causal), `q2` · 0 of 2 report an effect size · 2 claims rest on one study

## Description
The authors translate their psychophysiological model into an implementable adaptive rule in the BL Engine: averaged physiological data from receiver blocks is compared against threshold values inferred from the model, and the simulation is modulated accordingly. The article states "we used frontal theta as concentration (mental focus) and HR as calmness (cardiovascular regulation) metrics to create an adaptive rule in the BL Engine". The rule increases simulation difficulty (e.g., increasing target speed and reducing target size) when officers are not reaching targeted engagement values, and can drive a biofeedback display for trainees.

## Design Implications

### Context
#### Requirements
- real-time EEG frontal theta and HR data streams
- threshold values inferred from the psychophysiological model
- the BL Engine drag-and-drop rule console
#### Constraints
- Controlled experiments to validate the real-time model have not been carried out yet
- Frontal theta only showed differences between easy and hard difficulties, limiting threshold granularity

### Target Learners
- police officers in VR firearms self-regulation training

### Target Learning Goals
- maintaining a calm, focused psychophysiological state while shooting
- using self-regulation strategies such as respiration and attentional control

### Affordances
- [Psychophysiological Model Biocybernetic Adaptation](../designs/psychophysiological-model-biocybernetic-adaptation.md)

## Claims

- [Frontal theta activity differed significantly between easy and hard VR shooting difficulty levels in trained police officers](../claims/frontal-theta-easy-hard-difficulty-vr-shooting.md) [+W]
- [Heart rate and HRV parameters (RMSSD, VLF) differed significantly between baseline resting and all active shooting difficulty levels](../claims/hr-hrv-baseline-versus-shooting-difficulties.md) [+W]
- [Theta/beta ratio showed a significant omnibus difficulty effect but no significant pairwise differences](../claims/theta-beta-ratio-omnibus-only-null-posthoc.md) [~W]

## Related Strategies

- [Real-time HRV monitoring with individual thresholds to trigger expert support and prevent work-overload events](realtime-hrv-threshold-monitoring-strategy.md)

## Examples
-

## Key Sources
- Muñoz JE, Quintero L, Stephens CL and Pope AT (2020) A Psychophysiological Model of Firearms Training in Police Officers: A Virtual Reality Experiment for Biocybernetic Adaptation. Front. Psychol. 11:683. https://doi.org/10.3389/fpsyg.2020.00683
