---
type: design
id: five-principles-robotics-course-framework
title: "Five design principles: one artifact, dependency sequencing, progressive sim-hardware integration, scaffolded bounded choice, and paired collaboration with individual evidence"
description: "The article states five principles (P1-P5) describing the framework: coordinate disciplines through one artifact; sequence by technical dependencies with observable gates; integrate simulation and hardware progressive..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-12
sources:
  - id: yuanzhe-dong-2026
    resource: "https://arxiv.org/abs/2609.25674"
    title: "Yuanzhe Dong, Jie Cao, Shuman Wang. (2026). Teaching Reinforcement Learning and Humanoid Robotics to High-School Students: An Expert-Validated Curriculum Design on a Low-Cost Open Platform. arXiv. https://arxiv.org/abs/2609.25674"
    author: Yuanzhe Dong, Jie Cao, Shuman Wang
---

# Five design principles: one artifact, dependency sequencing, progressive sim-hardware integration, scaffolded bounded choice, and paired collaboration with individual evidence

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article states five principles (P1-P5) describing the framework: coordinate disciplines through one artifact; sequence by technical dependencies with observable gates; integrate simulation and hardware progressively; combine scaffolded checkpoints with bounded choice; and pair collaboration with individual evidence. As the article puts it, "Progress from a worked example to a controlled modification and an independent decision." Teachers elicit cross-disciplinary explanations explicitly.

## Design Implications

### Context
#### Requirements
- Observable gates such as safety induction, power-on, standing, and walking
- Instructor-set limits on customization choices
- Rotation of operating and checking roles with separately recorded individual reasoning
#### Constraints
- Independent algorithm implementation is positioned as an extension, not a core requirement

### Target Learners
- Novice high-school learners in grades 9-12

### Learning Goals
- Explaining robot behavior across disciplines
- Distinguishing equipment faults, simulation errors, and learning failures

### Claims
- 

## Patterns Used
- [Use-Modify-Create Progression](../patterns/use-modify-create-progression.md): Sequencing learner activity from running a worked example to controlled modification to independent decisions/creation, as stated in the design's progression principle

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Shared artifact orientation** (Coordinate): no wiki element named. Work across disciplines around one shared robot artifact.
2. **Simulated exploration** (Simulate): [Simulation](../elements/simulation.md). Act in simulation before moving to physical hardware.
3. **Gated hardware milestones** (Demonstrate): no wiki element named. Pass observable checkpoints as robot skills progress.
4. **Worked example** (Model): [Worked Examples](../elements/worked-examples.md). Study a complete worked example of robot behavior.
5. **Controlled modification** (Guide): no wiki element named. Modify the example within instructor-set customization limits.
6. **Paired roles with individual evidence** (Collaborate): [Differentiated Team Roles](../elements/differentiated-team-roles.md). Rotate operating and checking roles while recording individual reasoning.
7. **Independent decision** (Extend): [Decision-Making](../elements/decision-making.md). Make an independent decision, with algorithm implementation as an optional extension.

## Principles Applied
- [Sequencing](../principles/sequencing.md)

## Related Designs

- [Integrated robotics course framework organizing a complete research workflow around one shared robot artifact](integrated-robotics-course-framework-shared-artifact.md)

## Examples
-

## Key Sources
- Yuanzhe Dong, Jie Cao, Shuman Wang. (2026). Teaching Reinforcement Learning and Humanoid Robotics to High-School Students: An Expert-Validated Curriculum Design on a Low-Cost Open Platform. arXiv. https://arxiv.org/abs/2609.25674
