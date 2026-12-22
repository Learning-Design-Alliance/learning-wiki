---
type: strategy
id: arousal-performance-data-adaptive-vr-training
title: Use arousal and training performance data to design adaptive VR training systems
description: The article proposes that physiological arousal measures collected during VR training can be combined with performance data to drive adaptive training systems.
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-22
sources:
  - id: radhakrishnan-2023
    resource: "https://doi.org/10.1007/s10055-022-00699-3"
    title: "Radhakrishnan, U., Chinello, F. & Koumaditis, K. (2023). Investigating the effectiveness of immersive VR skill training and its link to physiological arousal. Virtual Reality 27, 1091–1115. https://doi.org/10.1007/s10055-022-00699-3"
    author: "Radhakrishnan, U., Chinello, F. & Koumaditis, K"
---

# Use arousal and training performance data to design adaptive VR training systems

> **Strategy** · [All strategies](index.md)
> **Evidence** · 3 claims (1 for, 2 mixed) · 2 studies (1 causal, 1 review), `q2`–`q3` · 0 of 2 report an effect size · 3 claims rest on one study

## Description
The article proposes that physiological arousal measures collected during VR training can be combined with performance data to drive adaptive training systems. It states that its findings demonstrate "the potential of using arousal and training performance data for designing adaptive VR training systems", building on the observed pattern that lower-arousal trainees improved more. This is a forward-looking design recommendation grounded in descriptive EDA patterns rather than a tested adaptation loop.

## Design Implications

### Context
#### Requirements
- Physiological sensors (EDA and ECG) must be collected during VR training alongside performance metrics
#### Constraints
- The arousal–performance link was not statistically significant in correlation analyses, so the adaptive rule rests on a descriptive EDA pattern

### Target Learners
- adults training fine motor skills in VR

### Target Learning Goals
- fine motor skill acquisition in immersive VR

## Claims

- [Correlations between performance metrics and arousal were not statistically significant, though participants with lower EDA arousal showed better performance improvements](../claims/lower-arousal-better-motor-improvement.md) [~W]
- [Participants in the VR condition showed on average less physiological arousal during training than those in the physical condition](../claims/vr-training-lower-physiological-arousal.md) [~W]
- [Nine of fourteen studies found a significant relationship between physiological arousal as measured by EDA and learning outcomes, while three reported no significant relations.](../claims/nine-of-fourteen-eda-learning-outcome-significant.md) [+W]

## Related Strategies

- [Use biometric mood sensing with machine learning to adaptively personalize the learning experience](biometric-mood-adaptive-personalization.md)
- [Use physiological synchrony and arousal data in simulation debriefs with group-level presentation, positive framing, and educator preparation](physiological-data-debrief-group-level-positive-framing.md)

## Examples
-

## Key Sources
- Radhakrishnan, U., Chinello, F. & Koumaditis, K. (2023). Investigating the effectiveness of immersive VR skill training and its link to physiological arousal. Virtual Reality 27, 1091–1115. https://doi.org/10.1007/s10055-022-00699-3
