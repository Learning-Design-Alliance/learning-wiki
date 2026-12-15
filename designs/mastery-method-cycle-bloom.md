---
type: design
id: mastery-method-cycle-bloom
title: The mastery method of learning as a cycle of formative assessment and additional learning opportunities
description: "The article describes the mastery method, pioneered by Benjamin Bloom in the 1960s, as \"a cycle of formative assessment followed by additional learning opportunities\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-23
sources:
  - id: william-r-evans-and-mats-a-selen-2016
    resource: "https://arxiv.org/abs/1611.09377"
    title: "William R. Evans and Mats A. Selen. (2016). Investigating the Use of Mastery-Style Online Homework Exercises in Introductory Algebra-based Mechanics in a Controlled Clinical Study. https://arxiv.org/abs/1611.09377"
    author: William R. Evans and Mats A. Selen
---

# The mastery method of learning as a cycle of formative assessment and additional learning opportunities

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The article describes the mastery method, pioneered by Benjamin Bloom in the 1960s, as "a cycle of formative assessment followed by additional learning opportunities". Students complete a problem set, receive correctness feedback, and if they reach a correctness threshold (often 100%) they are considered to have mastered the material and may move on; otherwise they receive additional learning opportunities followed by a similar problem set on the same material, continuing until mastery is achieved.

## Design Implications

### Context
#### Requirements
- A correctness threshold on each problem set (often 100%) that gates progression to the next topic
- Additional learning opportunities, such as solution videos, available after feedback on a completed set
#### Constraints
- 

### Target Learners
- introductory physics students, including algebra-based life science majors

### Learning Goals
- mastery of introductory mechanics topics such as friction and Newton's laws

### Claims
- [Mastery Homework Outperformed Trial One](../claims/mastery-homework-outperformed-trial-one.md) [+M]

## Patterns Used
- [Mastery Learning](../patterns/mastery-learning.md): running its homework as a gate-correct-recheck cycle: each problem set elicits criterion-referenced responses, a correctness threshold gates progression, shortfalls trigger additional learning opportunities, and a parallel problem set rechecks the same material until mastery

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Problem set** (assess): [Formative Assessment](../elements/formative-assessment.md). Students complete a problem set on the current material.
2. **Correctness feedback** (inform): [Provide Feedback](../elements/provide-feedback.md). Learners receive correctness feedback on their completed set.
3. **Mastery gate** (gate): [Mastery Progression](../elements/mastery-progression.md). A correctness threshold (often 100%) gates progression to the next topic.
4. **Additional learning opportunities** (remediate): [Provide guidance](../elements/provide-guidance.md). Shortfalls trigger additional learning opportunities, such as solution videos.
5. **Parallel recheck** (recheck): [Formative Assessment](../elements/formative-assessment.md). A parallel problem set rechecks the same material until mastery is achieved.

## Principles Applied
- [Mastery Learning](../principles/mastery-learning.md)
- [Formative Assessment](../principles/formative-assessment.md)

## Related Designs
- 

## Examples
-

## Key Sources
- William R. Evans and Mats A. Selen. (2016). Investigating the Use of Mastery-Style Online Homework Exercises in Introductory Algebra-based Mechanics in a Controlled Clinical Study. https://arxiv.org/abs/1611.09377
