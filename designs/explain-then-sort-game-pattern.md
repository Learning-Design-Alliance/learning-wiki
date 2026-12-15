---
type: design
id: explain-then-sort-game-pattern
title: "Two-activity gamified session: scene-based explanation followed by a step-sorting game with feedback"
description: "The module's first activity explains the procedure through a succession of scenes, each describing one step; the second is a game in which the four steps are shown in the wrong order and the child assigns the correct..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: laura-montalbano-2023
    resource: "https://arxiv.org/abs/2306.04422"
    title: "Laura Montalbano, Agnese Augello, Giovanni Pilato, Stefania La Grutta. (2023). A Gamified Interaction with a Humanoid Robot to Explain Therapeutic Procedures in Pediatric Asthma. arXiv preprint arXiv:2306.04422v2 [cs.AI]. https://arxiv.org/abs/2306.04422"
    author: Laura Montalbano, Agnese Augello, Giovanni Pilato, Stefania La Grutta
---

# Two-activity gamified session: scene-based explanation followed by a step-sorting game with feedback

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The module's first activity explains the procedure through a succession of scenes, each describing one step; the second is a game in which the four steps are shown in the wrong order and the child assigns the correct figure to each number. "For each step, the robot gives feedback to the child, inviting him or her to try again if he or she has made a mistake," and the game ends with a score shown to the child.

## Design Implications

### Context
#### Requirements
- A tablet interface showing step images and numbers
- Voice and touch interaction with the robot
#### Constraints
- 

### Target Learners
- children aged 6-11 with asthma

### Learning Goals
- memorizing and sequencing the steps of the inhalation procedure

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Scene-based explanation** (explain): [Procedural Information](../elements/procedural-information.md). Walks the child through the inhalation procedure via a succession of scenes, each describing one step.
2. **Step-sorting game** (practice): [Learning Mechanic](../elements/learning-mechanic.md). Has the child assign the correct figure to each number for the four steps shown in the wrong order.
3. **Robot feedback** (correct): [Provide Feedback](../elements/provide-feedback.md). Gives the child per-step feedback from the robot, inviting a retry after a mistake.
4. **Score** (assess): [Assess performance](../elements/assess-performance.md). Ends the game with a score shown to the child.

## Related Designs
- 

## Examples
-

## Key Sources
- Laura Montalbano, Agnese Augello, Giovanni Pilato, Stefania La Grutta. (2023). A Gamified Interaction with a Humanoid Robot to Explain Therapeutic Procedures in Pediatric Asthma. arXiv preprint arXiv:2306.04422v2 [cs.AI]. https://arxiv.org/abs/2306.04422
