---
type: design
id: three-level-four-module-ai-teaching-paradigm
title: Three-level–four-module AI teaching paradigm operationalizing cognitive-information theory
description: A cognitive informatics–driven teaching paradigm integrating a micro-meso-macro three-tier architecture with four closed-loop AI modules (cognitive diagnosis → case generation → explainable guidance → adaptive schedul...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-05
sources:
  - id: an-jie-2026
    resource: "https://doi.org/10.1186/s12909-026-09002-3"
    title: "An Jie, Leng Xi, Liu Yujie, Zhou Jie, Liang Yi, Chen Yuna, Qiu Shijun (2026). Rebuilding ability acquisition in medical imaging teaching: a multi-level AI-driven teaching paradigm based on cognitive-information theory. BMC Medical Education. https://doi.org/10.1186/s12909-026-09002-3"
    author: An Jie, Leng Xi, Liu Yujie, Zhou Jie, Liang Yi, Chen Yuna, Qiu Shijun
---

# Three-level–four-module AI teaching paradigm operationalizing cognitive-information theory

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A cognitive informatics–driven teaching paradigm integrating a micro-meso-macro three-tier architecture with four closed-loop AI modules (cognitive diagnosis → case generation → explainable guidance → adaptive scheduling). The micro level handles task-level real-time feedback, the meso level course-level scheduling via reinforcement learning, and the macro level longitudinal ability transfer tracking. The article states it 'operationalizes cognitive-information theory' and addresses fragmentation of existing single-module AI educational systems through closed-loop integration.

## Design Implications

### Context
#### Requirements
- Integration of cognitive diagnosis outputs directly into the RL reward function to achieve 'state-scheduling' synergy
- Unified data flow and feedback mechanism across all three levels with global parameter updates at the end of each weekly cycle
#### Constraints
- Developed and tested specifically for postgraduate medical imaging education

### Target Learners
- Postgraduate medical imaging students

### Learning Goals
- Diagnostic image interpretation accuracy
- Skill transfer across imaging modalities and disease types
- Cognitive load management

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Cognitive diagnosis** (Diagnose): [Assess performance](../elements/assess-performance.md). The system diagnoses the learner's cognitive state, with diagnosis outputs feeding directly into the RL reward function.
2. **Case generation** (Generate practice): no wiki element named. The system generates imaging cases matched to the diagnosed cognitive state for the learner to work through.
3. **Explainable guidance** (Guide): [Provide guidance](../elements/provide-guidance.md). The learner receives explainable guidance delivered as task-level real-time feedback while working cases.
4. **Adaptive scheduling** (Schedule): no wiki element named. Reinforcement learning schedules the learner's next course-level step based on diagnosis and performance.
5. **Transfer tracking** (Track transfer): no wiki element named. The learner's ability transfer across imaging modalities and disease types is tracked longitudinally.

## Principles Applied
- [Adaptive Learning](../principles/adaptive-learning.md)

## Related Designs
- 

## Examples
-

## Key Sources
- An Jie, Leng Xi, Liu Yujie, Zhou Jie, Liang Yi, Chen Yuna, Qiu Shijun (2026). Rebuilding ability acquisition in medical imaging teaching: a multi-level AI-driven teaching paradigm based on cognitive-information theory. BMC Medical Education. https://doi.org/10.1186/s12909-026-09002-3
