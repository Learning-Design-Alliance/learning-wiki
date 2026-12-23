---
type: design
id: livelier-prediction-then-test-design
title: "Commit-then-test design: pairing each student's committed prediction with the simulation or live measurement that tests it, on the same slide"
description: "Livelier's organizing design is that a simulation or experimental measurement means the most just after the prediction it tests: each student first commits to an answer on their device, and only then a click sends the..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: larry-engelhardt-2026
    resource: "https://arxiv.org/abs/2612.09064"
    title: "Larry Engelhardt, Francis Marion University, Florence, SC. (2026). Livelier: Presentation Slides, Simulations, Experimental Measurements, and Class Polls—All in One App and on Student Devices. Submitted to The Physics Teacher. https://arxiv.org/abs/2612.09064"
    author: Larry Engelhardt, Francis Marion University, Florence, SC
---

# Commit-then-test design: pairing each student's committed prediction with the simulation or live measurement that tests it, on the same slide

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
Livelier's organizing design is that a simulation or experimental measurement means the most just after the prediction it tests: each student first commits to an answer on their device, and only then a click sends the slide's simulation to each device, displayed under that student's own prediction. The article states that "Predict–observe–explain, Peer Instruction, and think–pair–share come as ready-made sequences", and that simulations can be faded in only after the class has predicted the plotted result. This is the design rationale for the tool rather than a tested mechanism in this article.

## Design Implications

### Context
#### Requirements
- Students must commit to an answer first, which puts the misconceptions where they can be tested; the simulation or measurement should follow on the same slide
#### Constraints
- Technology alone does not do the teaching: the article notes Rensselaer's studio physics course taught Newtonian concepts no better than lectures until active methods were added

### Target Learners
- undergraduate physics students
- introductory physics class audiences

### Learning Goals
- confronting persistent misconceptions about force and motion
- learning more from demonstrations by predicting outcomes

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Commit to an answer** (elicit commitment): [Prediction](../elements/prediction.md). Each student first commits to an answer on their device, before any simulation appears, putting misconceptions where they can be tested.
2. **See the prediction tested** (test prediction): [Hypothesis Testing](../elements/hypothesis-testing.md). Only then a click sends the slide's simulation or live measurement to each device, displayed under that student's own prediction.

## Principles Applied
- [Technology should augment, not supplant, learning processes in student-centered environments](../principles/technology-augments-not-supplants-processes.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Larry Engelhardt, Francis Marion University, Florence, SC. (2026). Livelier: Presentation Slides, Simulations, Experimental Measurements, and Class Polls—All in One App and on Student Devices. Submitted to The Physics Teacher. https://arxiv.org/abs/2612.09064
