---
type: design
id: studentresearcher-vle-quantum-mechanics
title: StudentResearcher virtual learning environment for advanced quantum mechanics
description: "StudentResearcher is a virtual learning environment incorporating \"simulations, multiple-choice quizzes, video lectures and gamiﬁcation into a learning path for quantum mechanics at the advanced university level\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: mads-kock-pedersen-2016
    resource: "https://arxiv.org/abs/1511.01714"
    title: "Mads Kock Pedersen, Birk Skyum, Robert Heck, Romain Müller, Mark Bason, Andreas Lieberoth and Jacob F. Sherson. (2016). Virtual learning environment for interactive engagement with advanced quantum mechanics. https://arxiv.org/abs/1511.01714"
    author: Mads Kock Pedersen, Birk Skyum, Robert Heck, Romain Müller, Mark Bason, Andreas Lieberoth and Jacob F. Sherson
---

# StudentResearcher virtual learning environment for advanced quantum mechanics

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 1 of 1 report an effect size · 2 claims rest on one study

## Description
StudentResearcher is a virtual learning environment incorporating "simulations, multiple-choice quizzes, video lectures and gamiﬁcation into a learning path for quantum mechanics at the advanced university level". It contained 192 slides, 7 video lectures, 4 SGE games, 1 quantum physics simulation tool, 24 reshuffling exercises, 162 multiple-choice questions, and 25 Peerwise-authored questions, with points, badges and leaderboards. It was deployed as an extensive supplement to traditional lectures and theoretical exercises in a 7-week graduate course.

## Design Implications

### Context
#### Requirements
- Students were encouraged, but not forced, to use it as part of their learning trajectory, framed as course material in preparation for an oral exam
#### Constraints
- Use was voluntary, so activity drop-off toward the exam was expected

### Target Learners
- advanced university (4th-year graduate-level) physics students

### Learning Goals
- advanced quantum mechanics, including proofs, change-of-basis calculations and the Stern-Gerlach experiment

### Claims
- [Studentresearcher 2014 Midterm Outperformed 2013](../claims/studentresearcher-2014-midterm-outperformed-2013.md) [+M]
- [Studentresearcher Activity Exam Grade Correlation](../claims/studentresearcher-activity-exam-grade-correlation.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Watch video lectures** (instruct): [Provide guidance](../elements/provide-guidance.md). Work through the lecture videos and slides that teach the quantum mechanics content.
2. **Explore the simulation** (explore): [Simulation](../elements/simulation.md). Interact with the quantum physics simulation tool to investigate the phenomena being taught.
3. **Play the SGE games** (play): [Learning Mechanic](../elements/learning-mechanic.md). Play the Stern-Gerlach experiment games embedded in the learning path.
4. **Answer multiple-choice questions** (assess): [Quizzes](../elements/quizzes.md). Answer the multiple-choice questions checking understanding of the material.
5. **Do reshuffling exercises** (practice): [Drill & Practice](../elements/drill-practice.md). Rework proofs and calculations through the reshuffling exercises.
6. **Use Peerwise questions** (peer-author): no wiki element named. Answer and work with questions authored by fellow students in Peerwise.
7. **Prepare for the oral exam** (certify): no wiki element named. Use the environment voluntarily as course material in preparation for the oral exam.

## Principles Applied
- [Gamification](../principles/gamification.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Mads Kock Pedersen, Birk Skyum, Robert Heck, Romain Müller, Mark Bason, Andreas Lieberoth and Jacob F. Sherson. (2016). Virtual learning environment for interactive engagement with advanced quantum mechanics. https://arxiv.org/abs/1511.01714
