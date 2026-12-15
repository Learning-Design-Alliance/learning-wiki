---
type: design
id: ml-for-physics-astronomy-course-materials
title: "ML for Physics and Astronomy course materials: a multi-year course, a textbook draft, and a photometric-redshift ensemble-methods teaching unit with published-paper target performance."
description: "The article's named artifacts are the author's five-year \"ML for Physics and Astronomy\" course, taught at both undergraduate and graduate levels; the first draft of a textbook on the same subject; and an exemplar teac..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: viviana-acquaviva-2021
    resource: "https://arxiv.org/abs/2108.08313"
    title: "Viviana Acquaviva. (2021). Teaching Machine Learning for the Physical Sciences: A summary of lessons learned and challenges. Proceedings of the 2nd Teaching in Machine Learning Workshop, PMLR. https://arxiv.org/abs/2108.08313"
    author: Viviana Acquaviva
---

# ML for Physics and Astronomy course materials: a multi-year course, a textbook draft, and a photometric-redshift ensemble-methods teaching unit with published-paper target performance.

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article's named artifacts are the author's five-year "ML for Physics and Astronomy" course, taught at both undergraduate and graduate levels; the first draft of a textbook on the same subject; and an exemplar teaching unit that "discuss and use ensemble methods (in particular, bagging and boosting algorithms) to solve the problem of determining distance (parameterized by redshift, z) to faraway galaxies", benchmarked against the published performance of Zhou et al. (2019). Materials from the most recent iteration are shared on request.

## Design Implications

### Context
#### Requirements
- Users must send a sharing request for the most recent course materials so the author can track who has access.
#### Constraints
- The teaching unit is designed for introductory ML courses at the advanced undergraduate/early graduate level in grade-bearing classes.

### Target Learners
- Advanced undergraduate and early graduate physics and astronomy students

### Learning Goals
- Applying ensemble methods to a real astronomy data problem

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Discuss ensemble methods** (introduce): [Class Discussion](../elements/class-discussion.md). Learners discuss ensemble methods, in particular bagging and boosting algorithms.
2. **Solve the redshift problem** (apply): [Problem Scenario](../elements/problem-scenario.md). Learners use bagging and boosting to determine distance (parameterized by redshift, z) to faraway galaxies.
3. **Benchmark against published performance** (assess): [Assess performance](../elements/assess-performance.md). Learner solutions are benchmarked against the published performance of Zhou et al. (2019).

## Related Designs
- 

## Examples
-

## Key Sources
- Viviana Acquaviva. (2021). Teaching Machine Learning for the Physical Sciences: A summary of lessons learned and challenges. Proceedings of the 2nd Teaching in Machine Learning Workshop, PMLR. https://arxiv.org/abs/2108.08313
