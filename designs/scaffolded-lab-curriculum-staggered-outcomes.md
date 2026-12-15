---
type: design
id: scaffolded-lab-curriculum-staggered-outcomes
title: Scaffolded lab curriculum that staggers learning outcomes and gradually reduces instructional guidance
description: The curriculum staggers the introduction of new learning outcomes in each lab activity (up to 11), so students encounter a manageable number per session, and sequences more complex cognitive tasks after foundational s...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: m-alemani-2024
    resource: "https://arxiv.org/abs/2409.16237"
    title: "M. Alemani. (2024). A scaffolded curriculum to foster experimental skills acquisition in an introductory physics lab course. https://arxiv.org/abs/2409.16237"
    author: M. Alemani
---

# Scaffolded lab curriculum that staggers learning outcomes and gradually reduces instructional guidance

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The curriculum staggers the introduction of new learning outcomes in each lab activity (up to 11), so students encounter a manageable number per session, and sequences more complex cognitive tasks after foundational skills are gained. Guidance is reduced over time: "While students receive substantial guidance through the use of probing questions at the onset of the course, this guidance gradually diminishes as students become proficient in several scientific skills and progress through the courses." The pattern culminates in student projects fostering independence and self-directed learning.

## Design Implications

### Context
#### Requirements
- Specific, measurable, fine-grained learning outcomes (about 30-40 skills per experimental activity) defined in advance so practice activities can be scaffolded
#### Constraints
- The scaffolding strategy decreased the variety of experiments and physics topics covered compared with the rotating pre-transformation structure

### Target Learners
- undergraduate physics major students in their first four semesters

### Learning Goals
- acquisition of scientific experimental skills
- progression toward independent experimental design

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Guided onset labs** (guided start): [Structured Questioning](../elements/structured-questioning.md). Students receive substantial guidance through probing questions while meeting a manageable number of new learning outcomes per lab.
2. **Staggered skill practice** (builds skills): [Practice](../elements/practice.md). Students practice foundational scientific skills in lab activities that stagger new learning outcomes.
3. **Rising complexity** (sequences complexity): [Simple-to-complex sequencing](../elements/simple-to-complex-sequencing.md). Students take on more complex cognitive tasks once foundational skills are gained.
4. **Fading guidance** (fades support): [Fading Scaffolding](../elements/fading-scaffolding.md). Instructor guidance through probing questions tapers as students become proficient and progress through the courses.
5. **Culminating projects** (independent work): [Independent Study](../elements/independent-study.md). Students carry out projects that foster independence and self-directed learning.

## Principles Applied
- [Scaffolding](../principles/scaffolding.md)

## Related Designs

- [Gradual-difficulty Jupyter Notebook curriculum combining in-person introductory sessions with asynchronous application notebooks](gradual-difficulty-jn-lab-curriculum.md)
- [Five-level pyramid hierarchy for AI-integrated engineering curricula based on scaffolded instruction](mlme-pyramid-scaffolded-hierarchy.md)
- [Scaffolded progressive notebook sequence moving from foundational physics to authentic data-analysis workflows](gw-explorer-scaffolded-notebook-progression.md)

## Examples
-

## Key Sources
- M. Alemani. (2024). A scaffolded curriculum to foster experimental skills acquisition in an introductory physics lab course. https://arxiv.org/abs/2409.16237
