---
type: design
id: self-contained-learning-paths-mooc-curriculum
title: A modular MOOC curriculum structured as self-contained learning paths lets participants set their own priorities.
description: The nine-course quantum curriculum is organized into three pillars (introduction, cryptography, algorithms) and offered as self-contained learning paths following prerequisite arrows, so participants can customize the...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: gerhard-hellstern-2024
    resource: "https://arxiv.org/abs/2404.07241"
    title: "Gerhard Hellstern, Jörg Hettel, Bettina Just. (2024). Introducing Quantum Information and Computation to a Broader Audience with MOOCs at OpenHPI. arXiv preprint. https://arxiv.org/abs/2404.07241"
    author: Gerhard Hellstern, Jörg Hettel, Bettina Just
---

# A modular MOOC curriculum structured as self-contained learning paths lets participants set their own priorities.

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 associational), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The nine-course quantum curriculum is organized into three pillars (introduction, cryptography, algorithms) and offered as self-contained learning paths following prerequisite arrows, so participants can customize their learning based on interests and prior knowledge. The article states that "a series of self-contained learning paths is offered, so that participants can set their own priorities and not have to deal with topics outside their area of interest". Information on the structure is given in the first video of each course, and repetitions of topics from different perspectives are intentionally included.

## Design Implications

### Context
#### Requirements
- Courses must be thematically coordinated so each course can be understood with the knowledge of its predecessors in the path structure.
#### Constraints
- Course learners could only attend subsets in the order of the courses' timeframes; self-learners can choose any order.

### Target Learners
- Adult professionals and lifelong learners without prior knowledge of quantum physics or mathematics

### Learning Goals
- Sound introductory understanding of quantum information, quantum cryptography, and quantum algorithms

### Claims
- [Openhpi Quantum Mooc Recommended Learning Paths Followed](../claims/openhpi-quantum-mooc-recommended-learning-paths-followed.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Choose a learning path** (choose): [Learner Choice](../elements/learner-choice.md). Participants pick the self-contained path that matches their interests and prior knowledge.
2. **Orient to the structure** (orient): [Conceptual Overviews](../elements/conceptual-overviews.md). Learners watch the first video of each course for information on the structure.
3. **Follow the prerequisite path** (progress): no wiki element named. Learners take courses in an order where each builds on the knowledge of its predecessors.
4. **Revisit topics from new perspectives** (reinforce): no wiki element named. Learners meet key topics again from different perspectives across the courses.

## Related Designs
- 

## Examples
-

## Key Sources
- Gerhard Hellstern, Jörg Hettel, Bettina Just. (2024). Introducing Quantum Information and Computation to a Broader Audience with MOOCs at OpenHPI. arXiv preprint. https://arxiv.org/abs/2404.07241
