---
type: design
id: four-dimensional-personalization-goals-time-pace-path
title: "Four-dimensional personalization framework for study planning: goals, time, pace, and path"
description: The four-dimensional personalization framework structures personalized study planning along four dimensions adapted from prior work on personalization in online learning.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-11
sources:
  - id: xinyu-jessica-wang-christine-p
    resource: "https://doi.org/10.1145/3800645.3812972"
    title: "Xinyu Jessica Wang, Christine P Lee, and Bilge Mutlu. 2026. LearnMate2: Design and Evaluation of an LLM-powered Personalized and Adaptive Support System for Online Learning. In Designing Interactive Systems Conference (DIS '26), June 13–17, 2026, Singapore, Singapore. ACM, New York, NY, USA. https://doi.org/10.1145/3800645.3812972"
---

# Four-dimensional personalization framework for study planning: goals, time, pace, and path

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The four-dimensional personalization framework structures personalized study planning along four dimensions adapted from prior work on personalization in online learning. PlanMate "creates customized learning plans based on the four-dimensional personalization framework (goals, time, pace, and path) established in existing literature on personalization in online learning [33] and recent work on AI-based personalization [79]." Users explicitly provide these preferences through dedicated interface controls and natural-language inputs, which the system uses to generate an individualized study plan. The same four dimensions are also used by AdaptMate when determining plan modifications.

## Design Implications

### Context
#### Requirements
- Users must explicitly provide preferences across all four dimensions through interface controls or natural-language inputs
#### Constraints
- Framework covers planning-level personalization; in-session and adaptive personalization operate through different mechanisms in LearnMate2

### Target Learners
- online learners in self-directed settings

### Learning Goals
- personalized study scheduling
- structured learning planning

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Specify preferences** (capture preferences): no wiki element named. Learners state their goals, time, pace, and path preferences through interface controls or natural-language input.
2. **Generate study plan** (generate plan): no wiki element named. The system turns the stated four-dimension preferences into an individualized study plan.
3. **Adapt the plan** (adapt plan): [Adaptive Learning](../elements/adaptive-learning.md). AdaptMate reuses the same four dimensions when determining modifications to the learner's plan.

## Principles Applied
- [Personalization](../principles/personalization.md)

## Related Designs

- [Dual tailoring: simultaneous individualization of readings along interest and comprehension-level dimensions within an AI-mediated workflow](dual-tailoring-ai-readings-framework.md)

## Examples
-

## Key Sources
- Xinyu Jessica Wang, Christine P Lee, and Bilge Mutlu. 2026. LearnMate2: Design and Evaluation of an LLM-powered Personalized and Adaptive Support System for Online Learning. In Designing Interactive Systems Conference (DIS '26), June 13–17, 2026, Singapore, Singapore. ACM, New York, NY, USA. https://doi.org/10.1145/3800645.3812972
