---
type: design
id: math4343-scientific-computing-course
title: "MATH 4343 Introduction to Scientific Computing: a project-based undergraduate CSE course using high-performance computing"
description: MATH 4343 is an interdisciplinary undergraduate course first taught in Spring 2021 at the University of Arkansas, aimed at preparing students as future computational scientists and engineers.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: tulin-kaman-2022
    resource: "https://arxiv.org/abs/2204.01488"
    title: "Tulin Kaman, Rouben Rostamian and Shannon W. Dingman. (2022). Training the next generation of computational scientists through a new undergraduate course. https://arxiv.org/abs/2204.01488"
    author: Tulin Kaman, Rouben Rostamian and Shannon W. Dingman
---

# MATH 4343 Introduction to Scientific Computing: a project-based undergraduate CSE course using high-performance computing

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
MATH 4343 is an interdisciplinary undergraduate course first taught in Spring 2021 at the University of Arkansas, aimed at preparing students as future computational scientists and engineers. Its learning objectives are divided into three parts: "understanding the problem with its mathematical model", "learning the algorithms needed for solving the mathematical models", and "the implementation of algorithms in the Linux environment". Students learn C programming and work on real-world projects (e.g., Nelder-Mead simplex, finite difference and finite element methods) on the university's high-performance computing system, with only linear algebra as prerequisite and no prior C experience required.

## Design Implications

### Context
#### Requirements
- Only linear algebra as prerequisite; time to teach C programming from basics is built into the course design
#### Constraints
- Originally designed for Applied Mathematics students; content and pace adjusted to what typical undergraduate students can handle

### Target Learners
- undergraduate juniors and seniors in mathematics, science, and engineering

### Learning Goals
- mathematical modeling of science and engineering problems
- numerical algorithms
- C programming in a Linux high-performance computing environment
- problem solving

### Claims
- [Math4343 Positive Student Evaluations](../claims/math4343-positive-student-evaluations.md) [+M]
- [Math4343 Enrollment Growth 70 Percent](../claims/math4343-enrollment-growth-70-percent.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Understand the problem** (frame problem): no wiki element named. Students take up a science or engineering problem and its mathematical model.
2. **Learn the algorithms** (instruct methods): no wiki element named. Students learn the algorithms needed to solve the mathematical models.
3. **Learn C from basics** (build coding skill): no wiki element named. The course builds in time to teach C programming from basics, requiring no prior C experience.
4. **Implement on HPC** (apply by producing): [Application of Knowledge](../elements/application-of-knowledge.md). Students implement the algorithms in C in the Linux environment through real-world projects on the university's high-performance computing system.

## Related Designs
- 

## Examples
-

## Key Sources
- Tulin Kaman, Rouben Rostamian and Shannon W. Dingman. (2022). Training the next generation of computational scientists through a new undergraduate course. https://arxiv.org/abs/2204.01488
