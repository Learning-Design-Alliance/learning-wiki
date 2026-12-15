---
type: design
id: ml-teaching-unit-component-pattern
title: A teaching unit combines a theoretical presentation, a fillable Jupyter notebook lecture with mini assignments, ungraded quizzes, varied reading material, and homework with coding and non-coding tasks.
description: "The author's teaching units pair each machine learning theme, such as a new algorithm or a concept like cross-validation, with a Physics or Astronomy problem."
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

# A teaching unit combines a theoretical presentation, a fillable Jupyter notebook lecture with mini assignments, ungraded quizzes, varied reading material, and homework with coding and non-coding tasks.

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The author's teaching units pair each machine learning theme, such as a new algorithm or a concept like cross-validation, with a Physics or Astronomy problem. Each unit combines "traditional coursework elements (for example, slides and review questions) with more hands-on content", including a fillable Jupyter notebook lecture with 10-15 minute mini assignments, ungraded multiple-choice quizzes usable as think/pair/share, mixed reading resources, and homework with coding and non-coding tasks such as writing pseudocode.

## Design Implications

### Context
#### Requirements
- Lecture notebooks, slides, quizzes, reading materials, and assignments must be developed so the traditional and hands-on components talk to each other.
#### Constraints
- Tailored to introductory courses at the advanced undergraduate/early graduate level in grade-bearing classes; for informal settings such as summer schools the author skips assignments and makes each unit self-contained.

### Target Learners
- Advanced undergraduate and early graduate STEM students

### Learning Goals
- Foundational ML methods and discipline-wide concepts in a physics context

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Theoretical presentation** (present theory): [Conceptual Overviews](../elements/conceptual-overviews.md). Presents each machine learning theme's theory, paired with a Physics or Astronomy problem.
2. **Notebook lecture** (guide practice): [In-Class Activities](../elements/in-class-activities.md). Has learners complete 10-15 minute mini assignments inside a fillable Jupyter notebook lecture.
3. **Ungraded quizzes** (check understanding): [ConcepTest](../elements/conceptest.md). Poses ungraded multiple-choice quizzes in a think/pair/share format.
4. **Reading** (build background): [Assigned Readings](../elements/assigned-readings.md). Has learners work through mixed reading resources on the theme.
5. **Homework** (apply independently): [Learning Tasks](../elements/learning-tasks.md). Assigns homework mixing coding and non-coding tasks such as writing pseudocode.

## Related Designs

- [Computational thinking tasks using Jupyter Notebooks in the physics laboratory](ct-jupyter-notebook-physics-lab-element.md)

## Examples
-

## Key Sources
- Viviana Acquaviva. (2021). Teaching Machine Learning for the Physical Sciences: A summary of lessons learned and challenges. Proceedings of the 2nd Teaching in Machine Learning Workshop, PMLR. https://arxiv.org/abs/2108.08313
