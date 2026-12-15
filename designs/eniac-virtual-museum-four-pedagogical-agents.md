---
type: design
id: eniac-virtual-museum-four-pedagogical-agents
title: ENIAC virtual museum learning environment with four specialised pedagogical agents
description: "The study's artifact is a learning environment representing \"a virtual museum dedicated to promoting learning on ENIAC, the world's ﬁrst electronic computer\", featuring a 3D replica of ENIAC and its components that pa..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: aimilios-hadjiliasi-2024
    resource: "https://arxiv.org/abs/2410.18048"
    title: "Aimilios Hadjiliasi, Louis Nisiotis, Irene Polycarpou. (2024). A Comparative Assessment of Technology Acceptance and Learning Outcomes in Computer-based versus VR-based Pedagogical Agents. https://arxiv.org/abs/2410.18048"
    author: Aimilios Hadjiliasi, Louis Nisiotis, Irene Polycarpou
---

# ENIAC virtual museum learning environment with four specialised pedagogical agents

> **Design** · [All designs](index.md)
> **Evidence** · 5 claims (5 for) · 3 studies (1 causal, 1 review, 1 theoretical), `q1`–`q3` · 0 of 3 report an effect size · 5 claims rest on one study

## Description
The study's artifact is a learning environment representing "a virtual museum dedicated to promoting learning on ENIAC, the world's ﬁrst electronic computer", featuring a 3D replica of ENIAC and its components that participants could closely examine and interact with. Four PAs were implemented, named Mathew, John, George, and Guy, acting as two instructors, a teaching assistant answering questions, and an evaluator assessing learning through four embedded Q&As with adaptive feedback. All agents communicated via pre-recorded human voice coordinated with gaze, gestures, body movements and facial expressions, and maintained contextual knowledge, episodic memory and spatial awareness.

## Design Implications

### Context
#### Requirements
- Each PA has its own specialisation and different teaching goals, with symbolic and game AI techniques used to reason actions and make informed decisions
- All PAs were in constant communication to monitor the environment state and learners' progress
#### Constraints
- The article notes these findings appear situational, as the study investigates one learning intervention and not long-term effects
- The environment targets computing machinery education about ENIAC specifically

### Target Learners
- Computing and Engineering undergraduate students

### Learning Goals
- Knowledge of ENIAC, its components, functionalities, uses, advancements and limitations

### Claims

- [Pa Vr Significant Learning Gains Both Modalities](../claims/pa-vr-significant-learning-gains-both-modalities.md) [+M]
- [Learning gains do not differ significantly between VR-based and computer-based pedagogical agents](../claims/no-significant-learning-gain-difference-vr-vs-desktop-pas.md) [+W]
- [Pedagogical agents enhance learning compared with learning environments that do not feature agents](../claims/pedagogical-agents-enhance-learning.md) [+W]
- [Immersive media environments enable higher visual and behavioral realism of pedagogical agents than non-immersive formats](../claims/xr-higher-agent-realism-than-non-immersive.md) [+W]
- [Focus-group participants report that VR-based pedagogical agents positively impacted their learning through engagement and deep understanding](../claims/vr-pas-focus-groups-positive-learning-experience.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Explore the virtual museum** (explore): [Simulation](../elements/simulation.md). Move through the virtual museum and closely examine and interact with the 3D replica of ENIAC and its components.
2. **Agent-led instruction** (instruct): [Provide guidance](../elements/provide-guidance.md). Be taught about ENIAC by the two instructor agents, Mathew and John.
3. **Ask the teaching assistant** (support): no wiki element named. Pose questions about ENIAC to the teaching-assistant agent and receive his answers.
4. **Embedded Q&As** (assess): [Assess performance](../elements/assess-performance.md). Answer the evaluator agent's four embedded Q&As, which assess learning and deliver adaptive feedback.

## Related Designs
- 

## Examples
-

## Key Sources
- Aimilios Hadjiliasi, Louis Nisiotis, Irene Polycarpou. (2024). A Comparative Assessment of Technology Acceptance and Learning Outcomes in Computer-based versus VR-based Pedagogical Agents. https://arxiv.org/abs/2410.18048
