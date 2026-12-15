---
type: design
id: adaptive-expert-mobile-tutor-architecture
title: Adaptive mobile expert-system tutor architecture with four functional levels and server-side expert knowledge base
description: "The article proposes an \"adaptive and intelligent tutor by expert system for mobile devices\" that estimates each learner's reading ability and \"recommends appropriate content to individual learners according to learne..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: hossein-movafegh-ghadirli-and-maryam-rastgarpour-2012
    resource: "https://doi.org/10.5121/ijmpict.2012.3102"
    title: "Hossein Movafegh Ghadirli and Maryam Rastgarpour. (2012). AN ADAPTIVE AND INTELLIGENT TUTOR BY EXPERT SYSTEMS FOR MOBILE DEVICES. International Journal of Managing Public Sector Information and Communication Technologies (IJMPICT). https://doi.org/10.5121/ijmpict.2012.3102"
    author: Hossein Movafegh Ghadirli and Maryam Rastgarpour
---

# Adaptive mobile expert-system tutor architecture with four functional levels and server-side expert knowledge base

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q1` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article proposes an "adaptive and intelligent tutor by expert system for mobile devices" that estimates each learner's reading ability and "recommends appropriate content to individual learners according to learner's simple feedback responses and difficulty parameters of the contents". Its expert knowledge splits into "course knowledge" and "learning technique"; the system is "based on SMS, MMS and so on" with the expert simulator and knowledge base at server side, aiming at every-time, everywhere low-cost learning. The system is described at four functional levels so different parties can address individual levels.

## Design Implications

### Context
#### Requirements
- Mobile devices and high-bandwidth wireless networks with connectivity, since "disconnection caused by handovers seriously affect the quality of information services"
#### Constraints
- The article states M-Learning implementation "is more complex than computer-based learning" and that wireless environments differ dramatically from wireline ones as learners move

### Target Learners
- mobile learners, with examples drawn from 5th and 6th grade students

### Learning Goals
- adaptive delivery of course content matched to learner level and learning style

### Claims
- [Mobile Expert Tutor Three Stage Pretest Posttest Cycle](../claims/mobile-expert-tutor-three-stage-pretest-posttest-cycle.md) [+W]
- [Jackson Learning Styles Profiler Learner Model](../claims/jackson-learning-styles-profiler-learner-model.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pretest** (diagnose): [Assess performance](../elements/assess-performance.md). Estimates each learner's reading ability before any content is recommended.
2. **Learner model** (profile): [Adaptive Learning](../elements/adaptive-learning.md). Profiles each learner's style so delivery can be matched to it.
3. **Adaptive delivery** (recommend): [Adaptive Learning](../elements/adaptive-learning.md). Recommends course content according to the learner's simple feedback responses and the difficulty parameters of the contents.
4. **Posttest** (verify): no wiki element named. Re-assesses the learner to close the three-stage cycle.

## Principles Applied
- [Adaptive Learning](../principles/adaptive-learning.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Hossein Movafegh Ghadirli and Maryam Rastgarpour. (2012). AN ADAPTIVE AND INTELLIGENT TUTOR BY EXPERT SYSTEMS FOR MOBILE DEVICES. International Journal of Managing Public Sector Information and Communication Technologies (IJMPICT). https://doi.org/10.5121/ijmpict.2012.3102
