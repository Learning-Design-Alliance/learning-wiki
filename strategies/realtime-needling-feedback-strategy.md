---
type: strategy
id: realtime-needling-feedback-strategy
title: Provide real-time automated feedback on insertion depth and target-point accuracy during simulated needling practice
description: "The article describes a specific implementable feedback strategy within VR needling practice: \"Based on predefined depth thresholds for the selected acupoint, the interface provides prompts indicating whether the inse..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-04
sources:
  - id: wu-lingyi-2026
    resource: "https://doi.org/10.3389/fpubh.2026.1922688"
    title: "Wu Lingyi, Chellappa Vigneshkumar, Xie Qi, Mao Xuan, Luximon Yan, Yu Riji. (2026). Immersive virtual reality for acupuncture knowledge and practical skills: a comparative educational study. Frontiers in Public Health. https://doi.org/10.3389/fpubh.2026.1922688"
    author: Wu Lingyi, Chellappa Vigneshkumar, Xie Qi, Mao Xuan, Luximon Yan, Yu Riji
---

# Provide real-time automated feedback on insertion depth and target-point accuracy during simulated needling practice

> **Strategy** · [All strategies](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 review), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The article describes a specific implementable feedback strategy within VR needling practice: "Based on predefined depth thresholds for the selected acupoint, the interface provides prompts indicating whether the insertion is too shallow, within the appropriate range, or too deep". Performance is evaluated automatically according to predefined rules based on target-point accuracy and insertion depth, combined with haptic feedback and a magnified close-up view of the insertion area.

## Design Implications

### Context
#### Requirements
- Predefined depth thresholds for each selected acupoint must be specified in advance.
#### Constraints
- The strategy was implemented within a VR simulation and evaluated only against a conventional-instruction control in a single two-week study.

### Target Learners
- novice acupuncture students
- healthcare trainees learning needle-based procedures

### Target Learning Goals
- needle insertion technique
- acupoint localization accuracy

## Claims

- [Feedback content matters: feedback on the procedural skill was superior to feedback on results, and light/buzzer feedback outperformed voice or no feedback](../claims/usra-feedback-content-matters.md) [+W]

## Related Patterns
- [Staged Skill Training: Learn–See–Practice–Prove–Do–Maintain](../patterns/staged-skill-training.md): carries out Practice

## Related Strategies

- [Use ANN-based adaptive feedback to provide scalable, process-oriented real-time feedback at scale in higher education](scalable-ann-feedback-strategy.md)

## Examples
-

## Key Sources
- Wu Lingyi, Chellappa Vigneshkumar, Xie Qi, Mao Xuan, Luximon Yan, Yu Riji. (2026). Immersive virtual reality for acupuncture knowledge and practical skills: a comparative educational study. Frontiers in Public Health. https://doi.org/10.3389/fpubh.2026.1922688
