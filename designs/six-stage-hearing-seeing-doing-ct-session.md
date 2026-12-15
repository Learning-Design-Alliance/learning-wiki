---
type: design
id: six-stage-hearing-seeing-doing-ct-session
title: Six-stage hearing–seeing–doing e-learning session with interleaved motivation questionnaires
description: "A lesson-level sequence that alternates motivational phases with measurement points: a hearing introduction, a dance-performance phase to arouse curiosity, an animation phase supporting abstracting, three doing phases..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-29
sources:
  - id: katai-2020
    resource: "https://doi.org/10.1007/s11423-020-09766-5"
    title: "Katai, Z. (2020). Promoting computational thinking of both sciences- and humanities-oriented students: an instructional and motivational design perspective. Education Tech Research Dev. https://doi.org/10.1007/s11423-020-09766-5"
    author: Katai, Z
---

# Six-stage hearing–seeing–doing e-learning session with interleaved motivation questionnaires

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A lesson-level sequence that alternates motivational phases with measurement points: a hearing introduction, a dance-performance phase to arouse curiosity, an animation phase supporting abstracting, three doing phases (reconstruction, white-box orchestration, black-box orchestration) implementing active involvement and progressive challenge, and a closing parallel simulation arousing aesthetic emotions. Nine questionnaires (Q1–9) are interleaved between stages to track emotions, challenge, and involvement. The article states that during the doing phases "students are invited to actively participate in the animations (Mayer and Chandler 2001) according to the principle of moderate-progressive challenge".

## Design Implications

### Context
#### Requirements
- Help-buttons indicating the next operation, and repeatable tasks on randomly generated inputs until solved correctly without help, to reduce anxiety and promote a sense of achievement
#### Constraints
- The article notes that if e-learning materials are interesting only because they are novel, they may lose their appeal as learners become accustomed to them

### Target Learners
- undergraduate students
- humanities-oriented students new to programming
- sciences-oriented students initiated in programming

### Learning Goals
- computational thinking
- understanding how sorting algorithms work

### Claims
- [Forecasted Involvement Significant Group Difference](../claims/forecasted-involvement-significant-group-difference.md) [+M]
- Perceived Challenge No Significant Group Difference [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Hearing introduction** (introducing): no wiki element named. Opens the session with a verbal introduction to the sorting-algorithm topic.
2. **Dance performance** (engaging): [Gain attention](../elements/gain-attention.md). Arouses curiosity through a dance performance of the algorithm.
3. **Animation viewing** (abstracting): [Demonstration](../elements/demonstration.md). Supports abstracting how the algorithm works by observing an animation.
4. **Reconstruction** (practicing): [Guided Practice](../elements/guided-practice.md). Has learners actively participate in the animations by reconstructing the algorithm, with help available.
5. **White-box orchestration** (practicing): [Practice](../elements/practice.md). Deepens active involvement as learners orchestrate the algorithm with its workings visible.
6. **Black-box orchestration** (practicing): [Practice](../elements/practice.md). Raises the challenge as learners orchestrate the algorithm treated as a black box.
7. **Parallel simulation** (closing): [Simulation](../elements/simulation.md). Closes the session with a parallel simulation arousing aesthetic emotions.

## Principles Applied
- [Active Learning](../principles/active-learning.md)

## Related Designs

- [Four-phase learning progression for onboarding novice science readers into text-based explanatory modeling](readi-four-phase-science-learning-progression.md)

## Examples
-

## Key Sources
- Katai, Z. (2020). Promoting computational thinking of both sciences- and humanities-oriented students: an instructional and motivational design perspective. Education Tech Research Dev. https://doi.org/10.1007/s11423-020-09766-5
