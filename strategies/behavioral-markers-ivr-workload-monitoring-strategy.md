---
type: strategy
id: behavioral-markers-ivr-workload-monitoring-strategy
title: Monitor workload in IVR via gaze- and head-movement-based behavioral markers to support adaptive task difficulty adjustment
description: The authors propose using spontaneously adopted behavioral strategies under cognitive load — task serialization, increased shopping-list checking, and finger pointing — as observable markers of user workload detectabl...
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
sources:
  - id: salvatore-luca-cucinella-2026
    resource: "https://doi.org/10.2196/84893"
    title: "Salvatore Luca Cucinella, Job LA Mulder, Joost CF de Winter, Laura Marchal-Crespo. (2026). Behavioral and Physiological Responses to Sensory and Cognitive Demands in an Immersive Virtual Reality Shopping Task in Unimpaired Young Adults: Within-Subjects Experimental Study. JMIR Serious Games. https://doi.org/10.2196/84893"
    author: Salvatore Luca Cucinella, Job LA Mulder, Joost CF de Winter, Laura Marchal-Crespo
---

# Monitor workload in IVR via gaze- and head-movement-based behavioral markers to support adaptive task difficulty adjustment

> **Strategy** · [All strategies](index.md)
> **Evidence** · 5 claims (5 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 5 claims rest on one study

## Description
The authors propose using spontaneously adopted behavioral strategies under cognitive load — task serialization, increased shopping-list checking, and finger pointing — as observable markers of user workload detectable from gaze and head-movement data alone. As the article states, "These behavioral adaptations, detectable from gaze and head movement data without physiological sensors, may offer a more practical approach to workload monitoring in IVR." Such markers could let IVR systems adapt task complexity in real time to user capacity, complementing physiological measures that show large individual differences.

## Design Implications

### Context
#### Requirements
- IVR system must log gaze and head-movement data (integrated eye tracking and HMD tracking), as behavioral markers were detected from these data without physiological sensors.
#### Constraints
- Findings were obtained with unimpaired young adults; generalizability to clinical populations remains to be established.
- Alternative explanations for increased list-checking (forgetting, losing place on the list, task-switch pauses) cannot be excluded.
- The article's own design had limited power to detect small effects.

### Target Learners
- unimpaired young adults in IVR task training
- future neurorehabilitation and training users, pending clinical validation

### Target Learning Goals
- workload monitoring during IVR task practice
- dynamic adjustment of task difficulty and environmental complexity to individual capacity

## Claims

- [Under high cognitive load, unimpaired adults serialize the IVR shopping and 2-back tasks, recheck the shopping list more, and sometimes use finger-pointing strategies](../claims/task-serialization-and-list-rechecking-under-cognitive-load.md) [+W]
- [Eye-tracking loss, putatively reflecting spontaneous blinking, increases significantly under high cognitive load in IVR](../claims/eye-tracking-loss-elevated-under-mental-high.md) [+W]
- [High visual demand shifts gaze away from task-relevant shelves toward distracting elements in immersive VR shopping, with no significant drop in performance](../claims/visual-high-redistributes-gaze-without-performance-cost.md) [+W]
- [A demanding second task (2-back) during immersive VR shopping sharply raises self-reported mental demand and effort and reduces shopping performance in unimpaired young adults](../claims/mental-high-2back-increases-mde-and-reduces-ivr-shopping-performance.md) [+W]
- [High auditory demand raises perceived workload without significantly affecting IVR shopping performance in unimpaired young adults](../claims/auditory-high-raises-mde-without-performance-cost.md) [+W]

## Related Strategies

- [Use EEG-based real-time monitoring to inform personalized educational interventions](eeg-based-real-time-personalized-interventions.md)

## Examples
-

## Key Sources
- Salvatore Luca Cucinella, Job LA Mulder, Joost CF de Winter, Laura Marchal-Crespo. (2026). Behavioral and Physiological Responses to Sensory and Cognitive Demands in an Immersive Virtual Reality Shopping Task in Unimpaired Young Adults: Within-Subjects Experimental Study. JMIR Serious Games. https://doi.org/10.2196/84893
