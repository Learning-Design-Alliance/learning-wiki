---
type: design
id: integrated-robotics-course-framework-shared-artifact
title: Integrated robotics course framework organizing a complete research workflow around one shared robot artifact
description: The framework organizes mechanical assembly, electrical setup, simulation, policy learning, system identification, and physical deployment around a shared robotic artifact.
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

# Integrated robotics course framework organizing a complete research workflow around one shared robot artifact

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The framework organizes mechanical assembly, electrical setup, simulation, policy learning, system identification, and physical deployment around a shared robotic artifact. It combines "parallel disciplinary tracks, sequencing based on technical dependencies, progressive integration of simulation and hardware, layered performance checkpoints, and structures for balancing collaborative work with individual accountability." It was developed iteratively and refined through a five-expert formative review.

## Design Implications

### Context
#### Requirements
- A shared robotic artifact connecting disciplinary work to observable behavior
- Staged tasks and bounded customization adapted for high-school learners
#### Constraints
- The article states the framework "does not establish that a humanoid course teaches introductory RL more effectively than simpler alternatives"
- Effectiveness remains untested

### Target Learners
- High-school students in grades 9-12

### Learning Goals
- Understanding how systems acquire behavior through reinforcement learning
- Integrated STEM reasoning across mechanical, electrical, and computational work

### Claims
- 

## Patterns Used
- [Integrated-Discipline Project Curriculum](../patterns/integrated-discipline-project-curriculum.md): it runs separate mechanical, electrical, and computational tracks as discipline foundations that converge on one shared robot artifact learners integratively build and deploy

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Parallel disciplinary tracks** (Build foundations): no wiki element named. Work through separate mechanical, electrical, and computational tracks on one shared robot, balancing team collaboration with individual accountability.
2. **Dependency-gated progression** (Sequence work): no wiki element named. Advance through the tracks in an order set by technical dependencies rather than by topic difficulty alone.
3. **Simulation and policy learning** (Train in sim): [Simulation](../elements/simulation.md). Learn reinforcement-learning policies in simulation before touching hardware.
4. **System identification** (Bridge sim to real): no wiki element named. Measure the physical robot and identify its system parameters to connect simulated and real behavior.
5. **Physical deployment** (Integrate and perform): no wiki element named. Deploy the learned policy on the shared robot artifact learners have integratively built.
6. **Layered performance checkpoints** (Check progress): [Performance-Based Assessment](../elements/performance-based-assessment.md). Demonstrate observable robot behavior at layered checkpoints across the course.

## Related Designs

- [Five design principles: one artifact, dependency sequencing, progressive sim-hardware integration, scaffolded bounded choice, and paired collaboration with individual evidence](five-principles-robotics-course-framework.md)
- [Four coordinated disciplinary tracks (ME, Build, EE, CS+AI) with dependency-gated progression](four-track-dependency-gated-robotics-progression.md)
- [Three design tensions from expert feedback: authenticity versus cognitive load, integration versus visible progress, and team construction versus individual accountability](three-design-tensions-robotics-curriculum.md)
- [Intelligent Agent Framework for AI Curriculum Organization](intelligent-agent-framework-ai-curriculum.md)
- [Detector-as-common-thread course design: students progress through all stages of a real particle physics experiment](detector-common-thread-experiment-stages.md)

## Examples
-

## Key Sources
- Yuanzhe Dong, Jie Cao, Shuman Wang. (2026). Teaching Reinforcement Learning and Humanoid Robotics to High-School Students: An Expert-Validated Curriculum Design on a Low-Cost Open Platform. arXiv. https://arxiv.org/abs/2609.25674
