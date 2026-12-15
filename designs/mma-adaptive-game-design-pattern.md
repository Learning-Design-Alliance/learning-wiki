---
type: design
id: mma-adaptive-game-design-pattern
title: Adaptive game-based design combining scaffolding, embedded assessment, and narrative engagement
description: "The program's design pattern combines a math curriculum with adaptive game-based learning: each game activity maps to a learning objective with \"an interactive instruction level, as well as several layers of scaffoldi..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-07
sources:
  - id: my-math-academy-evidence-summary-2022
    resource: "https://www.ageoflearning.com/schools/systemcheck/"
    title: "My Math Academy evidence summary. (2022). Age of Learning. https://www.ageoflearning.com/schools/systemcheck/"
    author: My Math Academy evidence summary
---

# Adaptive game-based design combining scaffolding, embedded assessment, and narrative engagement

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The program's design pattern combines a math curriculum with adaptive game-based learning: each game activity maps to a learning objective with "an interactive instruction level, as well as several layers of scaffolding and feedback." Adaptivity operates within games, between games, and across the system to give "a customized pathway between skills based on prior performance," with cohesive narrative and interactive characters supporting engagement.

## Design Implications

### Context
#### Requirements
- Device compatibility with the program's minimum technical requirements
#### Constraints
- Designed for pre-kindergarten through second grade number sense and operations content

### Target Learners
- Young children in pre-K through 2nd grade

### Learning Goals
- Fundamental number sense and operations

### Claims

## Patterns Used
- [Game-Based Mastery Learning](../patterns/game-based-mastery-learning.md): each game maps to one learning objective, with instruction, scaffolding and feedback layers and a pathway between skills based on prior performance

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Interactive instruction** (teaches): [Provide guidance](../elements/provide-guidance.md). Delivers an interactive instruction level for the learning objective each game maps to.
2. **Scaffolded play with feedback** (supports): [Provide Feedback](../elements/provide-feedback.md). Wraps the game activity in layers of scaffolding and feedback as the child practices the skill.
3. **Adaptive pathway** (routes): [Adaptive Learning](../elements/adaptive-learning.md). Moves the learner between skills based on prior performance, within games, between games, and across the system.
4. **Narrative engagement** (motivates): no wiki element named. Sustains engagement through a cohesive story and interactive characters across the pathway.

## Principles Applied
- [Game-based Learning](../principles/game-based-learning.md)
- [Adaptive Learning](../principles/adaptive-learning.md)

## Related Designs
- [My Math Academy](../products/my-math-academy.md) — the programme whose design this is
- [My Math Academy implementation and PD strategy](../strategies/mma-implementation-pd-strategy.md)

## Examples
-

## Key Sources
- My Math Academy evidence summary. (2022). Age of Learning. https://www.ageoflearning.com/schools/systemcheck/
