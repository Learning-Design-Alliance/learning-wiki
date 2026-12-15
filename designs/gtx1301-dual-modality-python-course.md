---
type: design
id: gtx1301-dual-modality-python-course
title: GTX1301 Introduction to Python dual-modality course on EdX
description: "Georgia Tech's GTX1301 Introduction to Python course offers both on-campus and online versions with the same lectures, assessments, and content delivered on the EdX platform."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: trask-2024
    resource: "https://arxiv.org/abs/2407.12153"
    title: "Trask, T., Lytle, N., Boyle, M., Joyner, D., & Mubarak, A. (2024). A Comparative Analysis of Student Performance Predictions in Online Courses using Heterogeneous Knowledge Graphs. arXiv. https://arxiv.org/abs/2407.12153"
    author: "Trask, T., Lytle, N., Boyle, M., Joyner, D., & Mubarak, A"
---

# GTX1301 Introduction to Python dual-modality course on EdX

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
Georgia Tech's GTX1301 Introduction to Python course offers both on-campus and online versions with the same lectures, assessments, and content delivered on the EdX platform. The course covers standard introductory computer science topics and is intended for students with zero or near-zero programming experience. It comprises 4 submodules (Fundamentals, Control structures, Data structures, Objects & Algorithms) with 442 videos, 216 ungraded exercises, 235 coding exercises, and 295 graded problems. On-campus students take it for a letter grade on a semester calendar; online learners are open-enrollment without fixed dates and pay a fee for graded assessments.

## Design Implications

### Context
#### Requirements
- EdX platform for content delivery
- Payment from online learners for graded assessments
#### Constraints
- Online learners must pay a fee for graded problem sets and final test
- Online instances divided into 4 submodules from which users could choose

### Target Learners
- Georgia Tech undergraduates with zero or near-zero programming experience
- Open-enrollment online learners

### Learning Goals
- Introductory Python programming
- Basic program construction

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Choose a submodule** (navigate): [Hypertext Navigation](../elements/hypertext-navigation.md). Online learners pick which of the four submodules to enter and move through them without fixed dates.
2. **Watch lecture videos** (instruct): [Lectures](../elements/lectures.md). Learners receive introductory Python instruction through the course's videos on the EdX platform.
3. **Work ungraded exercises** (practice): [Drill & Practice](../elements/drill-practice.md). Learners rehearse coding skills through ungraded exercises and coding exercises that carry no grade.
4. **Complete graded problems** (assess): [Assess performance](../elements/assess-performance.md). Learners work through graded problem sets that count toward their result in the course.
5. **Sit the final test** (certify): [Summative Assessment](../elements/summative-assessment.md). A final test at the end of the course determines the learner's grade.

## Related Designs
- 

## Examples
-

## Key Sources
- Trask, T., Lytle, N., Boyle, M., Joyner, D., & Mubarak, A. (2024). A Comparative Analysis of Student Performance Predictions in Online Courses using Heterogeneous Knowledge Graphs. arXiv. https://arxiv.org/abs/2407.12153. [doi:10.48550/arxiv.2407.12153](https://doi.org/10.48550/arxiv.2407.12153)
