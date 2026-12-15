---
type: design
id: project-based-hpc-scientific-computing-pattern
title: Project-based course structure pairing real science/engineering problems with algorithm implementation on shared HPC infrastructure
description: The course is organized around programming projects drawn from a textbook, where students identify and formulate engineering problems via mathematical modeling, solve them with numerical methods, and design computer p...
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

# Project-based course structure pairing real science/engineering problems with algorithm implementation on shared HPC infrastructure

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The course is organized around programming projects drawn from a textbook, where students identify and formulate engineering problems via mathematical modeling, solve them with numerical methods, and design computer programs. A "uniform computing environment for all students" on the Arkansas High Performance Computing Center removes installation burdens and lets students "easily switch between different compilers" and use third-party packages. Performance assessments are based on 60% assignments and 40% final project, with final projects chosen to match student research interests and presented visually, verbally, and in writing.

## Design Implications

### Context
#### Requirements
- Access to a shared high-performance computing environment with educational allocations; a project textbook with interdependent chapters sequenced by prerequisites
#### Constraints
- Content and pace adjusted to what typical undergraduate students can handle; Chapter 26 only briefly introduced at semester's end

### Target Learners
- advanced undergraduate students in science, engineering, and mathematics

### Learning Goals
- formulating problems as mathematical models
- implementing numerical algorithms in C
- scientific programming and presentation skills

### Claims
- [Math4343 Positive Student Evaluations](../claims/math4343-positive-student-evaluations.md) [+M]

## Patterns Used
- [Project-Based Learning](../patterns/project-based-learning.md): structuring the course around programming projects where students formulate authentic engineering problems, sustain inquiry through mathematical modeling and numerical methods, build working programs as tangible products, and present final projects for evaluation

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Problem formulation** (present problem): no wiki element named. Take up a programming project drawn from the textbook and formulate the engineering problem as a mathematical model.
2. **Numerical solution** (apply methods): [Application of Knowledge](../elements/application-of-knowledge.md). Solve the formulated problem using numerical methods.
3. **HPC implementation** (implement): no wiki element named. Design and run the C program on the shared Arkansas High Performance Computing Center environment.
4. **Graded assignments** (assess progress): [Assess performance](../elements/assess-performance.md). Complete assignments that count toward the course performance assessment.
5. **Final project** (demonstrate mastery): [Performance-Based Assessment](../elements/performance-based-assessment.md). Carry out a final project matched to their research interests and present it visually, verbally, and in writing.

## Related Designs
- [Math4343 Scientific Computing Course](math4343-scientific-computing-course.md)

## Examples
-

## Key Sources
- Tulin Kaman, Rouben Rostamian and Shannon W. Dingman. (2022). Training the next generation of computational scientists through a new undergraduate course. https://arxiv.org/abs/2204.01488
