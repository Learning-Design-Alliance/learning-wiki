---
type: design
id: mlme-pyramid-scaffolded-hierarchy
title: Five-level pyramid hierarchy for AI-integrated engineering curricula based on scaffolded instruction
description: The MLME course is organized as a pyramid representing scaffolded instruction, in which guidance is gradually reduced as students gain mastery.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-11
sources:
  - id: changgen-li-2025
    resource: "https://github.com/hanhuark/machine-learning-for-engineers"
    title: "Changgen Li, Han Hu, Christy Dunlap, Nathaniel House, and Jonathan Wai. (2025). Giving Mechanical Engineers Intelligent Tools: A Project-Based AI Education Curriculum in Thermal Engineering. https://github.com/hanhuark/machine-learning-for-engineers"
    author: Changgen Li, Han Hu, Christy Dunlap, Nathaniel House, and Jonathan Wai
---

# Five-level pyramid hierarchy for AI-integrated engineering curricula based on scaffolded instruction

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The MLME course is organized as a pyramid representing scaffolded instruction, in which guidance is gradually reduced as students gain mastery. The article states the course "is a project -based course designed according to the principles of scaffolded instruction [44], i.e., gradually reducing guidance as students gain mastery, which is represented as a pyramid in Fig. 2." The levels are, from the base: curiosity and self-motivation as the foundational attitude; foundational STEM knowledge provided just-in-time within each project; an introduction level teaching core ML theories and techniques; an application level practicing algorithms on publicly available datasets; and an advanced level covering thermal theory topics and the four integrative projects.

## Design Implications

### Context
#### Requirements
- Foundational STEM knowledge must be provided before more complex concepts, with basic matrix operations and programming syntax introduced in the first project and later material given just-in-time aligned with the problem at hand
#### Constraints
- 

### Target Learners
- mechanical engineering students with limited AI and programming background

### Learning Goals
- progressive mastery of ML concepts and their application to thermal engineering problems

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Curiosity foundation** (Motivate): no wiki element named. Establish curiosity and self-motivation as the base attitude of the pyramid.
2. **Foundational STEM knowledge** (Orient): [Procedural Information](../elements/procedural-information.md). Provide basic matrix operations and programming syntax in the first project, with later material given just-in-time.
3. **Introduction level** (Instruct): [Provide guidance](../elements/provide-guidance.md). Teach core ML theories and techniques with full guidance at the base of mastery.
4. **Application level** (Practice): [Practice](../elements/practice.md). Practice algorithms on publicly available datasets as guidance begins to reduce.
5. **Advanced level** (Integrate): no wiki element named. Cover thermal theory topics and complete the four integrative projects with reduced guidance.

## Principles Applied
- [Scaffolding and Fading](../principles/scaffolding-and-fading.md)

## Related Designs

- [Persona progression model: a four-stage AI-instructor persona (Guide→Collaborator→Peer→Launcher) operationalizing the Gradual Release of Responsibility framework for AI-mediated instruction](persona-progression-model-ai-instruction.md)
- [Scaffolded lab curriculum that staggers learning outcomes and gradually reduces instructional guidance](scaffolded-lab-curriculum-staggered-outcomes.md)

## Examples
-

## Key Sources
- Changgen Li, Han Hu, Christy Dunlap, Nathaniel House, and Jonathan Wai. (2025). Giving Mechanical Engineers Intelligent Tools: A Project-Based AI Education Curriculum in Thermal Engineering. https://github.com/hanhuark/machine-learning-for-engineers
