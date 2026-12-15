---
type: design
id: grade-task-environment
title: "GRADE: a controlled grid task environment for independently manipulating teacher expertise and teacher-student representational alignment"
description: GRADE (Grid Manipulation of Representational Alignment and Domain Expertise) is a modular student-teacher cognitive task where stimuli are arranged on a grid and labeled.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: ilia-sucholutsky-2024
    resource: "https://arxiv.org/abs/2406.04302"
    title: "Ilia Sucholutsky, Katherine M. Collins, Maya Malaviya, Nori Jacoby, Weiyang Liu, Theodore R. Sumers, Michalis Korakakis, Umang Bhatt, Mark Ho, Joshua B. Tenenbaum, Brad Love, Zachary A. Pardos, Adrian Weller, Thomas L. Griffiths. (2024). Representational Alignment Supports Effective Teaching. arXiv. https://arxiv.org/abs/2406.04302"
    author: Ilia Sucholutsky, Katherine M. Collins, Maya Malaviya, Nori Jacoby, Weiyang Liu, Theodore R. Sumers, Michalis Korakakis, Umang Bhatt, Mark Ho, Joshua B. Tenenbaum, Brad Love, Zachary A. Pardos, Adrian Weller, Thomas L. Griffiths
---

# GRADE: a controlled grid task environment for independently manipulating teacher expertise and teacher-student representational alignment

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
GRADE (Grid Manipulation of Representational Alignment and Domain Expertise) is a modular student-teacher cognitive task where stimuli are arranged on a grid and labeled. Teachers know all labels but their expertise is modulated by corrupting labels, while "the arrangement of the stimuli on the grid might vary between the student and teacher, allowing us to manipulate representational alignment." Teachers select labeled examples to reveal; students classify remaining stimuli. It supports any grid-arrangeable stimuli and can be extended to multi-turn interactions.

## Design Implications

### Context
#### Requirements
- Stimuli that can be arranged on a grid, such as pre-set features or amortized embeddings
#### Constraints
- The reported experiments focus on a one-shot case where the teacher makes one round of selections

### Target Learners
- human online experiment participants
- simulated 1-NN learner agents

### Learning Goals
- categorization of grid-arranged stimuli into underlying classes

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Grid setup** (arrange stimuli): no wiki element named. Stimuli are arranged on a grid and labeled, with the arrangement possibly differing between student and teacher.
2. **Teacher reveals examples** (demonstrate): [Worked Examples](../elements/worked-examples.md). The teacher selects labeled examples on the grid to reveal to the student.
3. **Student classification** (assess): no wiki element named. The student classifies the remaining unlabeled stimuli into the underlying classes.

## Related Designs
- 

## Examples
-

## Key Sources
- Ilia Sucholutsky, Katherine M. Collins, Maya Malaviya, Nori Jacoby, Weiyang Liu, Theodore R. Sumers, Michalis Korakakis, Umang Bhatt, Mark Ho, Joshua B. Tenenbaum, Brad Love, Zachary A. Pardos, Adrian Weller, Thomas L. Griffiths. (2024). Representational Alignment Supports Effective Teaching. arXiv. https://arxiv.org/abs/2406.04302
