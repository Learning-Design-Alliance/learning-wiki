---
type: design
id: two-forms-of-simulation-open-endedness
title: "Two forms of simulation open-endedness: alternative task pathways versus alternative interactions"
description: The article distinguishes two ways a training simulation can be open-ended.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: hing-lie-2023
    title: Hing Lie, Kachina Studer, Zhen Zhao, Ben Thomson, Dishita G Turakhia, John Liu. (2023). Training for Open-Ended Drilling through a Virtual Reality Simulation.
    author: Hing Lie, Kachina Studer, Zhen Zhao, Ben Thomson, Dishita G Turakhia, John Liu
---

# Two forms of simulation open-endedness: alternative task pathways versus alternative interactions

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article distinguishes two ways a training simulation can be open-ended. The first, which the authors implemented, allows learners different pathways through the same tasks performed in the same way. The second, which they did not implement, "requires development of alternative interactions. The interactions that need to be developed would not create new tasks but additional ways of completing the same tasks," such as installing an edge finder in hand before mounting the chuck, or deburring a block held by hand. This framework frames the cost-benefit trade-off designers face: some open-endedness is attainable through task mapping, while the rest demands new interaction development.

## Design Implications

### Context
#### Requirements
- Task analysis identifying where multiple task orders can legitimately complete the same goal
- Additional development effort for interaction-level open-endedness beyond pathway-level open-endedness
#### Constraints
- The implemented system achieved only pathway-level open-endedness, not interaction-level open-endedness

### Target Learners
- novice learners of psychomotor manufacturing skills

### Learning Goals
- flexible execution of machine-shop tasks through multiple valid approaches

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Enter the simulation** (situate): [Simulation](../elements/simulation.md). Practice psychomotor manufacturing skills inside a training simulation of machine-shop tasks.
2. **Take a pathway** (choose): [Learner Choice](../elements/learner-choice.md). Take one of the different pathways through the same tasks, since multiple task orders legitimately complete the same goal.
3. **Perform the tasks** (practice): no wiki element named. Execute each task the same way, such as installing an edge finder before mounting the chuck or deburring a block.
4. **Rerun via another order** (vary): no wiki element named. Complete the same goal again through a different valid task order to build flexible execution.

## Related Designs
- 

## Examples
-

## Key Sources
- Hing Lie, Kachina Studer, Zhen Zhao, Ben Thomson, Dishita G Turakhia, John Liu. (2023). Training for Open-Ended Drilling through a Virtual Reality Simulation.
