---
type: design
id: pbl-kap-ai-spiral-health-education-model
title: PBL-KAP-AI spiral health education model
description: "The model integrates Problem-Based Learning, the Knowledge–Attitude–Practice framework, and AI-driven dynamic feedback into a closed-loop iterative process of \"PBL-guided—KAP-deepened—AI-feedback\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-05
sources:
  - id: li-heyu-2025
    resource: "https://doi.org/10.3389/fpubh.2025.1687956"
    title: "Li Heyu, Lu Yang, Tian Yang, Zhou Li, Wang Danna. (2025). Mechanism of an integrated PBL-KAP-AI spiral health education model for breast cancer patients. Frontiers in Public Health. https://doi.org/10.3389/fpubh.2025.1687956"
    author: Li Heyu, Lu Yang, Tian Yang, Zhou Li, Wang Danna
---

# PBL-KAP-AI spiral health education model

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (3 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 3 claims rest on one study

## Description
The model integrates Problem-Based Learning, the Knowledge–Attitude–Practice framework, and AI-driven dynamic feedback into a closed-loop iterative process of "PBL-guided—KAP-deepened—AI-feedback". Unlike traditional linear health education models, its core is a nonlinear iterative process in which patients undergo multiple educational cycles, each encompassing PBL-guided learning, KAP-based knowledge and belief deepening, and dynamic AI feedback. Iteration initiation is determined by AI's assessment of learning progress, health behavior, and emotional state rather than fixed time points. The model was tested in a randomized trial with breast cancer patients.

## Design Implications

### Context
#### Requirements
- Requires an AI platform analyzing clinical, demographic, and behavioral data to deliver personalized tasks and dynamic feedback
- Requires nurse-facilitated PBL discussions and trained staff with consistency assessments
#### Constraints
- Implementation requires considerable organizational and facilitation capacity and may be constrained by disparities in educational resources and learner preparedness

### Target Learners
- female breast cancer patients in hospital care

### Learning Goals
- health behaviors
- health beliefs
- quality of life
- self-directed learning and self-management

### Claims
- [Pbl Kap Ai Improves Quality Of Life Breast Cancer](../claims/pbl-kap-ai-improves-quality-of-life-breast-cancer.md) [+M]
- [Pbl Kap Ai Improves Health Behaviors](../claims/pbl-kap-ai-improves-health-behaviors.md) [+M]
- [Pbl Kap Ai Improves Health Beliefs](../claims/pbl-kap-ai-improves-health-beliefs.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **PBL-guided learning** (launch inquiry): [Problem-Based Learning](../elements/problem-based-learning.md). Open each educational cycle with nurse-facilitated PBL discussions.
2. **KAP deepening** (deepen beliefs): no wiki element named. Deepen patients' knowledge and health beliefs on top of the PBL phase.
3. **AI feedback** (give feedback): [Learning Analytics-Driven Feedback](../elements/learning-analytics-feedback.md). Deliver personalized tasks and dynamic feedback from analyzed clinical, demographic, and behavioral data.
4. **Iteration decision** (decide iteration): [Assess performance](../elements/assess-performance.md). Assess learning progress, health behavior, and emotional state to trigger the next educational cycle.

## Principles Applied
- [Problem-based Learning](../principles/problem-based-learning.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Li Heyu, Lu Yang, Tian Yang, Zhou Li, Wang Danna. (2025). Mechanism of an integrated PBL-KAP-AI spiral health education model for breast cancer patients. Frontiers in Public Health. https://doi.org/10.3389/fpubh.2025.1687956
