---
type: design
id: vr-tablet-cognitive-training-dosing-protocol
title: "VR-and-tablet cognitive training dosing protocol: 24 sessions over 10 weeks with pre/post performance assessment"
description: "A dosing and assessment structure for supplementing sport training with cognitive training: participants complete \"24 program sessions over the course of 10 weeks\", each combining \"15 minutes of VR exercises and 20 mi..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-12
sources:
  - id: mavragani-amaryllis-2025
    resource: "https://doi.org/10.2196/66979"
    title: "Mavragani Amaryllis, Runswick Oliver R, Anguera Joaquin A, Choudhry Aleem, Seaman Michael, Fedele Dominick. (2025). Assessing the Impact of a Virtual Reality Cognitive Intervention on Tennis Performance in Junior Tennis Players: Pilot Study. JMIR Formative Research. https://doi.org/10.2196/66979"
    author: Mavragani Amaryllis, Runswick Oliver R, Anguera Joaquin A, Choudhry Aleem, Seaman Michael, Fedele Dominick
---

# VR-and-tablet cognitive training dosing protocol: 24 sessions over 10 weeks with pre/post performance assessment

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A dosing and assessment structure for supplementing sport training with cognitive training: participants complete "24 program sessions over the course of 10 weeks", each combining "15 minutes of VR exercises and 20 minutes of tablet-based exercises, totaling approximately 14 hours of training", with the outcome measure collected before training and after the 24-session period, an "interassessment interval of approximately 4 months".

## Design Implications

### Context
#### Requirements
- Completion of 24 sessions over 10 weeks alongside regular training
- Pretraining and posttraining outcome assessment approximately 4 months apart
#### Constraints
- 15 invited players "failed to complete the stipulated training schedule and posttraining assessments due to scheduling conflicts with travel and academic commitments"

### Target Learners
- adolescent athletes (junior tennis players)

### Learning Goals
- cognitive control abilities
- sporting performance improvement

### Claims
- [Vr Cognitive Training Greater Utr Improvement Ancova](../claims/vr-cognitive-training-greater-utr-improvement-ancova.md) [+M]

## Patterns Used
- [Spaced Learning](../patterns/spaced-learning.md): distributing the 24 VR-and-tablet cognitive training sessions across 10 weeks as a fixed ~14-hour total dose, with the pre/post assessment gap of ~4 months serving as the assessment horizon

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pre-training assessment** (baseline): [Assess performance](../elements/assess-performance.md). Complete the outcome measure before starting the 24-session training dose.
2. **Dosed training sessions** (training): [Drill & Practice](../elements/drill-practice.md). Complete 24 sessions over 10 weeks, each mixing 15 minutes of VR exercises with 20 minutes of tablet-based exercises.
3. **Post-training assessment** (measure): [Summative Assessment](../elements/summative-assessment.md). Repeat the outcome assessment after the 24-session period, roughly 4 months after the pretest.

## Principles Applied
- [Spaced Learning](../principles/spaced-learning.md)

## Related Designs
- Mastermind Cognitive Training Program

## Examples
-

## Key Sources
- Mavragani Amaryllis, Runswick Oliver R, Anguera Joaquin A, Choudhry Aleem, Seaman Michael, Fedele Dominick. (2025). Assessing the Impact of a Virtual Reality Cognitive Intervention on Tennis Performance in Junior Tennis Players: Pilot Study. JMIR Formative Research. https://doi.org/10.2196/66979
