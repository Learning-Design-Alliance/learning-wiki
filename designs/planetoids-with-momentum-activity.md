---
type: design
id: planetoids-with-momentum-activity
title: "STEMcoding Planetoids with Momentum! activity assessing CT through a buggy inelastic-collision code"
description: "A STEMcoding project activity in which \"students take an asteroids-like code and modify it until the ship can collide and stick to a circle which is like a blob of goo drifting through space,\" illustrating a 2D perfec..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-18
sources:
  - id: orban-2019
    resource: "https://arxiv.org/abs/1907.08079"
    title: "Orban, C. M. and Teeling-Smith, R. M. (2019). Computational Thinking in Introductory Physics. https://arxiv.org/abs/1907.08079"
    author: Orban, C. M. and Teeling-Smith, R. M
---

# STEMcoding Planetoids with Momentum! activity assessing CT through a buggy inelastic-collision code

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A STEMcoding project activity in which "students take an asteroids-like code and modify it until the ship can collide and stick to a circle which is like a blob of goo drifting through space," illustrating a 2D perfectly inelastic collision. Students implement the momentum-conservation final-velocity code, measure the final velocity, and check it against expectation. Near the end they are given a subtly wrong version that recomputes vx2 from the updated vx1, run it, and must explain why it gives a different, wrong answer, engaging sense making and code verification.

## Design Implications

### Context
#### Requirements
- Students need the provided starter code and directions including the correct final-velocity code
#### Constraints
- The buggy code looks essentially identical to the mathematical solution, so the assessment depends on students actually running and measuring the simulation output

### Target Learners
- high school physics students
- early college introductory physics students

### Learning Goals
- perfectly inelastic collisions
- momentum conservation
- debugging and code verification

### Claims
- Math World Vs Computer World Verification [+M]

## Patterns Used
- [Error-Embedded Simulation (Room of Horrors)](../patterns/error-embedded-simulation.md): planting a subtly buggy version of the collision code that students must run, detect, and explain, turning the wrong output into the verification assessment

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Starter code setup** (scaffold): [Provide guidance](../elements/provide-guidance.md). Receive the provided starter code and directions including the correct final-velocity code.
2. **Modify the collision code** (build): no wiki element named. Modify the asteroids-like code until the ship can collide and stick to the goo blob.
3. **Implement and verify** (verify): [Self-Assessment](../elements/self-assessment.md). Implement the momentum-conservation final-velocity code, measure the final velocity, and check it against expectation.
4. **Run the buggy version** (provoke): no wiki element named. Run a subtly wrong version that recomputes vx2 from the updated vx1 and see a different, wrong answer.
5. **Explain the wrong answer** (assess): [Eliciting Student Thinking](../elements/eliciting-student-thinking.md). Explain why the buggy version gives a different, wrong answer.

## Related Designs
- 

## Examples
-

## Key Sources
- Orban, C. M. and Teeling-Smith, R. M. (2019). Computational Thinking in Introductory Physics. https://arxiv.org/abs/1907.08079
