---
type: design
id: toddlerbot-high-school-rl-curriculum
title: ToddlerBot-based humanoid curriculum instantiation for grades 9-12 with eight CS+AI sessions
description: "The curriculum targets grades 9-12 with four students in two pairs, one ToddlerBot per pair, a recommended mentor-to-student ratio of 1:4, and \"Eight three-hour computer science and AI (CS+AI) sessions (24 contact hou..."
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

# ToddlerBot-based humanoid curriculum instantiation for grades 9-12 with eight CS+AI sessions

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The curriculum targets grades 9-12 with four students in two pairs, one ToddlerBot per pair, a recommended mentor-to-student ratio of 1:4, and "Eight three-hour computer science and AI (CS+AI) sessions (24 contact hours)" accompanying assembly, electrical checks, and a closing demonstration. ToddlerBot provides open hardware and software with a reported parts cost under USD 6,000. Five intended learning outcomes (LO1-LO5) span safe startup, explaining reward-based learning, simulation-physical comparison, failure diagnosis, and collaboration.

## Design Implications

### Context
#### Requirements
- A revised prerequisite of running and modifying a short Python program before RL labs
- Shared computers for training runs
- Mentor supervision for all physical trials
#### Constraints
- Additional build, preparation, and training time is not quantified
- If hardware is unavailable, simulation work preserves conceptual tasks but does not substitute for the safe startup outcome

### Target Learners
- High-school students in grades 9-12, paired with one robot per pair

### Learning Goals
- Assembling and safely starting a robot
- Explaining how rewards and trying different actions guide learning
- Comparing simulation with physical measurements

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Python prerequisite** (prepare): no wiki element named. Run and modify a short Python program before entering the RL labs.
2. **Build and check** (construct): no wiki element named. Assemble the open-hardware ToddlerBot and complete electrical checks before any physical trials.
3. **Safe startup** (launch): no wiki element named. Start the physical robot safely under mentor supervision.
4. **RL labs** (train): [Experimentation](../elements/experimentation.md). Run reward-based training on shared computers to see how trying different actions guides learning.
5. **Sim-physical comparison** (compare): [Simulation](../elements/simulation.md). Compare simulation results with physical measurements on the assembled robot.
6. **Failure diagnosis** (diagnose): no wiki element named. Diagnose failures observed in the robot or its training.
7. **Closing demonstration** (showcase): no wiki element named. Demonstrate the finished robot's behavior in a closing demonstration.

## Related Designs

- [Project-based robotics + AI curriculum structured by P3 Task Taxonomy with backward design](p3-taxonomy-robotics-ai-curriculum.md)
- [Four coordinated disciplinary tracks (ME, Build, EE, CS+AI) with dependency-gated progression](four-track-dependency-gated-robotics-progression.md)
- [Embedded high-dosage tutoring pattern: small ratios, in-schedule sessions, and classroom-aligned sequencing](embedded-high-dosage-tutoring-pattern.md)

## Examples
-

## Key Sources
- Yuanzhe Dong, Jie Cao, Shuman Wang. (2026). Teaching Reinforcement Learning and Humanoid Robotics to High-School Students: An Expert-Validated Curriculum Design on a Low-Cost Open Platform. arXiv. https://arxiv.org/abs/2609.25674
