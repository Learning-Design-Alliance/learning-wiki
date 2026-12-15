---
type: design
id: four-track-dependency-gated-robotics-progression
title: Four coordinated disciplinary tracks (ME, Build, EE, CS+AI) with dependency-gated progression
description: "The curriculum organizes content into four coordinated tracks connecting disciplinary ideas to practical decisions: Mechanical Engineering connects geometry, balance, and motion to predictions; Build turns assembly in..."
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

# Four coordinated disciplinary tracks (ME, Build, EE, CS+AI) with dependency-gated progression

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The curriculum organizes content into four coordinated tracks connecting disciplinary ideas to practical decisions: Mechanical Engineering connects geometry, balance, and motion to predictions; Build turns assembly into practice in interpreting instructions and diagnosing faults; Electrical Engineering develops safe working practices before power-on; and CS+AI uses simulation, learning, and physical comparison. "On-robot control requires the electrical power-on gate, and walking requires a standing test," while simulation can begin independently for early conceptual progress.

## Design Implications

### Context
#### Requirements
- Safety checks that constrain hardware work
- Concepts introduced immediately before their application and revisited in debriefs
#### Constraints
- The progression figure is explicitly not a synchronized timetable

### Target Learners
- High-school students working in pairs on a shared robot

### Learning Goals
- Connecting geometry, balance, motion, and reward-based learning to robot behavior

### Claims
- 

## Patterns Used
- [Integrated-Discipline Project Curriculum](../patterns/integrated-discipline-project-curriculum.md): running the four discipline tracks (ME, Build, EE, CS+AI) as separate focused instruction that converges on one shared robot artifact, with dependency gates like the power-on check and standing test serving as the points where the disciplines combine

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Mechanical concepts** (introduce): [Prediction](../elements/prediction.md). Connect geometry, balance, and motion to predictions about robot behavior.
2. **Assembly practice** (practice): [Practice](../elements/practice.md). Turn assembly into practice in interpreting instructions and diagnosing faults.
3. **Electrical safety** (prepare): no wiki element named. Develop safe working practices before any power-on of the robot.
4. **Dependency gate** (gate): [Mastery Progression](../elements/mastery-progression.md). Pass the electrical power-on gate and standing test before advancing to hardware control.
5. **Simulation work** (explore): [Simulation](../elements/simulation.md). Begin simulation independently for early conceptual progress.
6. **On-robot integration** (combine): no wiki element named. Bring the four disciplines together on the shared robot at the dependency gates.
7. **Debrief** (consolidate): no wiki element named. Revisit concepts introduced immediately before their application in debriefs.

## Related Designs

- [MLME: an open-access, project-based AI curriculum for thermal engineering totaling 39.1 hours with four core projects and three optional projects](mlme-course-thermal-ai-curriculum.md)
- [Integrated robotics course framework organizing a complete research workflow around one shared robot artifact](integrated-robotics-course-framework-shared-artifact.md)
- [Project-based robotics + AI curriculum structured by P3 Task Taxonomy with backward design](p3-taxonomy-robotics-ai-curriculum.md)
- [ToddlerBot-based humanoid curriculum instantiation for grades 9-12 with eight CS+AI sessions](toddlerbot-high-school-rl-curriculum.md)

## Examples
-

## Key Sources
- Yuanzhe Dong, Jie Cao, Shuman Wang. (2026). Teaching Reinforcement Learning and Humanoid Robotics to High-School Students: An Expert-Validated Curriculum Design on a Low-Cost Open Platform. arXiv. https://arxiv.org/abs/2609.25674
