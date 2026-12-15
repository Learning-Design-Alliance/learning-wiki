---
type: design
id: bloom-mapped-exercise-difficulty-generation
title: Bloom-level mapping of exercise difficulty levels in AI exercise generation
description: "The exercise-generation tool maps its three difficulty levels directly onto Bloom's Taxonomy cognitive levels within the system prompt: easy prompts tasks focused on remembering and understanding, medium on applying a..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-11
sources:
  - id: gabelmann-2026
    resource: "https://arxiv.org/abs/2605.30187"
    title: "Gabelmann, J., Jahn, F., Baum, K., van Rossum, S., Wuenscher, E., Gros, T. P., Wolf, V. (2026). Modularizing Educational LLM-Agency for Fostering Responsible Learning Assistance. https://arxiv.org/abs/2605.30187"
    author: Gabelmann, J., Jahn, F., Baum, K., van Rossum, S., Wuenscher, E., Gros, T. P., Wolf, V
---

# Bloom-level mapping of exercise difficulty levels in AI exercise generation

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The exercise-generation tool maps its three difficulty levels directly onto Bloom's Taxonomy cognitive levels within the system prompt: easy prompts tasks focused on remembering and understanding, medium on applying and analyzing, and hard on evaluating and creating. The authors state this 'ensures that the task's complexity is grounded in established theory', aligning generated exercises with the pedagogical goal of challenging students across cognitive levels.

## Design Implications

### Context
#### Requirements
- Users configure topic, exercise type, and difficulty parameters
#### Constraints
- 

### Target Learners
- students generating practice exercises

### Learning Goals
- exercising across all six Bloom taxonomy cognitive levels

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Configure parameters** (set up): no wiki element named. The user sets topic, exercise type, and difficulty for the practice exercise.
2. **Bloom-mapped generation** (generate): no wiki element named. The tool generates an exercise whose difficulty level maps onto the chosen Bloom cognitive levels.
3. **Practice exercise** (practice): [Practice](../elements/practice.md). The student works the generated exercise to practice at the targeted cognitive level.

## Related Designs

- [Hybrid micro-level personalization framework combining learner-driven preferences with system-driven Bloom's Taxonomy cognitive assessment](hybrid-micro-personalization-framework.md)
- [Six-phase assignment process mapped to BRT cognitive steps](brt-six-phase-assignment-process.md)

## Examples
-

## Key Sources
- Gabelmann, J., Jahn, F., Baum, K., van Rossum, S., Wuenscher, E., Gros, T. P., Wolf, V. (2026). Modularizing Educational LLM-Agency for Fostering Responsible Learning Assistance. https://arxiv.org/abs/2605.30187. [doi:10.48550/arxiv.2605.30187](https://doi.org/10.48550/arxiv.2605.30187)
