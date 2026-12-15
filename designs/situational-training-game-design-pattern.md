---
type: design
id: situational-training-game-design-pattern
title: "Situational training game design pattern: authentic scenarios plus progressive challenge and real-time feedback"
description: "A reusable lesson/game-level design pattern for cognitive training games: embed classic cognitive tasks in authentic real-life situations and layer motivational game elements."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-28
sources:
  - id: sora-chi-fang-huang-2026
    resource: "https://doi.org/10.1007/s11423-026-10593-3"
    title: "Sora Chi-Fang Huang, Zhi-Hong Chen, Yu-Tzu Lin. (2026). Enhancing inhibition ability through situational training games: effectiveness, motivation and experience. Education Tech Research Dev 74. https://doi.org/10.1007/s11423-026-10593-3"
    author: Sora Chi-Fang Huang, Zhi-Hong Chen, Yu-Tzu Lin
---

# Situational training game design pattern: authentic scenarios plus progressive challenge and real-time feedback

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A reusable lesson/game-level design pattern for cognitive training games: embed classic cognitive tasks in authentic real-life situations and layer motivational game elements. The article states that "the game integrated key design elements, including authentic scenarios, sound effects, animations, progressive difficulty stages, time limits, and scoring mechanisms". Progressive stages, timers and scoring serve achievement-oriented motives, while authentic contexts such as restaurants and apartments with animated transitions and sound effects foster presence, relatedness and autonomy.

## Design Implications

### Context
#### Requirements
- Tasks must target a specific EF sub-skill based on classic cognitive assessments
- Staged progression with selectable difficulty levels
- Immediate feedback via sound effects and animations
#### Constraints
- Evaluated in 15-minute single-session training; long-term effects unknown

### Target Learners
- university students

### Learning Goals
- inhibition ability
- training motivation

### Claims
- Situational Games Higher Confidence Motivation [+M]
- No Game Experience Difference Training Vs Casual [~M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Enter authentic scenario** (situates): [Problem Scenario](../elements/problem-scenario.md). Embeds the cognitive task in a real-life setting such as a restaurant or apartment.
2. **Select difficulty** (calibrates): no wiki element named. Learner picks a difficulty level within the staged progression.
3. **Perform EF task** (trains): [Learning Mechanic](../elements/learning-mechanic.md). Repeats a classic cognitive task targeting one EF sub-skill under a time limit.
4. **Immediate feedback** (reinforces): [Immediate Feedback](../elements/immediate-feedback.md). Sound effects and animations respond to each attempt.
5. **Score and advance** (motivates): [Gamification](../elements/gamification.md). Timers and scoring across progressive stages serve achievement-oriented motives.

## Related Designs

- [Situational cognitive training game framework](situational-cognitive-training-game-framework.md)

## Examples
-

## Key Sources
- Sora Chi-Fang Huang, Zhi-Hong Chen, Yu-Tzu Lin. (2026). Enhancing inhibition ability through situational training games: effectiveness, motivation and experience. Education Tech Research Dev 74. https://doi.org/10.1007/s11423-026-10593-3
