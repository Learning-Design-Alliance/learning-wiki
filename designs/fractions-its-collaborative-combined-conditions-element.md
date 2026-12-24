---
type: design
id: fractions-its-collaborative-combined-conditions-element
title: Intelligent tutoring system for fractions used in individual, collaborative, and combined learning conditions
description: "An intelligent tutoring system for fractions served as the core learning environment in this study, deployed with \"382 4th and 5th grade students\" across three conditions: a combined condition and \"individual or colla..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-18
sources:
  - id: olsen-2019
    resource: "https://doi.org/10.1007/s11412-019-09307-0"
    title: "Olsen, J. K., Rummel, N., & Aleven, V. (2019). It is not either or: An initial investigation into combining collaborative and individual learning using an ITS. International Journal of Computer-Supported Collaborative Learning, 14, 353-381. https://doi.org/10.1007/s11412-019-09307-0"
    author: "Olsen, J. K., Rummel, N., & Aleven, V"
---

# Intelligent tutoring system for fractions used in individual, collaborative, and combined learning conditions

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (3 for) · 2 studies (1 causal, 1 theoretical), `q2`–`q3` · 0 of 2 report an effect size · 2 claims rest on one study

## Description
An intelligent tutoring system for fractions served as the core learning environment in this study, deployed with "382 4th and 5th grade students" across three conditions: a combined condition and "individual or collaborative-only learning conditions." The ITS logged process data on students' hints and errors over time, which the authors analyzed to compare conditions, and the activity supported reported situational interest measures.

## Design Implications

### Context
#### Requirements
- The ITS must support both individual and collaborative use so that conditions can be compared on the same content.
#### Constraints
- 

### Target Learners
- 4th and 5th grade students

### Learning Goals
- fraction problem-solving

### Claims

- [4th and 5th grade students learning fractions with an ITS show significant learning gains in individual, collaborative, and combined conditions](../claims/all-conditions-significant-fractions-its-gains.md) [+W]
- [The combined condition had higher learning gains than individual-only and collaborative-only conditions, but only among 4th grade students](../claims/combined-condition-higher-gains-grade-four-restricted.md) [+W]
- [Students who collaborated (in collaborative and combined conditions) reported higher situational interest in the fractions activity](../claims/collaborating-students-higher-situational-interest.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **ITS fraction practice** (practice): no wiki element named. Solve fraction problems in the intelligent tutoring system serving as the core learning environment.
2. **Hint and error loop** (feedback): no wiki element named. Request hints from the tutor while it logs students' errors over time.
3. **Peer collaboration** (collaboration): [Collaborative Learning](../elements/collaborative-learning.md). Work on the same fractions content with peers in the collaborative and combined conditions.

## Related Designs

- [A co-orchestration technology ecosystem combining intelligent tutoring systems, peer tutoring, and a teacher-facing orchestration tool.](element-dynamic-pairing-co-orchestration-ecosystem.md)

## Examples
-

## Key Sources
- Olsen, J. K., Rummel, N., & Aleven, V. (2019). It is not either or: An initial investigation into combining collaborative and individual learning using an ITS. International Journal of Computer-Supported Collaborative Learning, 14, 353-381. https://doi.org/10.1007/s11412-019-09307-0
