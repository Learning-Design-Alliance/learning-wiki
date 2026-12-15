---
type: design
id: real-time-stress-detection-just-in-time-prompting
title: Real-time stress detection with just-in-time prompting of calming exercises
description: This design pattern pairs continuous wearable physiological monitoring with an ML algorithm that flags elevated stress and immediately offers a micro-intervention.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: ta-2025
    resource: "https://www.tamu.edu"
    title: "Ta, A.; Salgin, N.; Demir, M.; Reindel, K. P.; Mehta, R. K.; McDonald, A.; McCord, C.; Sasangohar, F. (2025). Real-Time Stress Monitoring, Detection, and Management in College Students: A Wearable Technology and Machine-Learning Approach. https://www.tamu.edu"
    author: Ta, A.; Salgin, N.; Demir, M.; Reindel, K. P.; Mehta, R. K.; McDonald, A.; McCord, C.; Sasangohar, F
---

# Real-time stress detection with just-in-time prompting of calming exercises

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
This design pattern pairs continuous wearable physiological monitoring with an ML algorithm that flags elevated stress and immediately offers a micro-intervention. As the article describes it, "During real-time stressful moments, the app detects high stress and then can prompt users to perform a breathing or focus exercise, pulling them out of a panicked or high anxiety state." Users confirm detected moments, which builds awareness of approaching high-stress periods and links detection to evidence-based calming strategies.

## Design Implications

### Context
#### Requirements
- A wearable sensor collecting continuous heart rate data and an algorithm detecting stress moments in real time
#### Constraints
- Detection relies on heart-rate fluctuations and user confirmation of detected moments

### Target Learners
- college students managing acute stress

### Learning Goals
- acute stress regulation and coping

### Claims
- [Mhelp Treatment Steeper Decline Moments Of Stress](../claims/mhelp-treatment-steeper-decline-moments-of-stress.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Wearable monitoring** (monitor): no wiki element named. A wearable sensor continuously collects the learner's heart rate data.
2. **Stress detection** (flag): no wiki element named. An ML algorithm flags elevated stress moments in real time.
3. **Confirm the moment** (confirm): [Check In](../elements/check-in.md). The user confirms the detected stress moment, building awareness of approaching high-stress periods.
4. **Calming exercise** (regulate): [Emotion Regulation](../elements/emotion-regulation.md). The app prompts a breathing or focus exercise to pull the learner out of a panicked or high anxiety state.

## Related Designs
- 

## Examples
-

## Key Sources
- Ta, A.; Salgin, N.; Demir, M.; Reindel, K. P.; Mehta, R. K.; McDonald, A.; McCord, C.; Sasangohar, F. (2025). Real-Time Stress Monitoring, Detection, and Management in College Students: A Wearable Technology and Machine-Learning Approach. https://www.tamu.edu. [doi:10.48550/arxiv.2505.15974](https://doi.org/10.48550/arxiv.2505.15974)
