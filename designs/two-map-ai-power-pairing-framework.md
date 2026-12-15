---
type: design
id: two-map-ai-power-pairing-framework
title: "Two-map pairing framework: coupling an AI knowledge map to a power-system knowledge map"
description: "The framework organizes teaching around two complementary knowledge maps: an AI map ordered by problem type (nonlinear regression, structured feature extraction, constrained decision making, sequential decision making..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-10
sources:
  - id: junjie-yin-2026
    resource: "https://arxiv.org/abs/2608.02599"
    title: "Junjie Yin, Buxin She, Xinyu Feng, Fangxing (Fran) Li. (2026). Bridging Artificial Intelligence and Power Systems Education Using a Hands-On Executable Framework. arXiv preprint. https://arxiv.org/abs/2608.02599"
    author: Junjie Yin, Buxin She, Xinyu Feng, Fangxing (Fran) Li
---

# Two-map pairing framework: coupling an AI knowledge map to a power-system knowledge map

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The framework organizes teaching around two complementary knowledge maps: an AI map ordered by problem type (nonlinear regression, structured feature extraction, constrained decision making, sequential decision making, physics-constrained learning) and a power-system map ordered by task function (forecasting, power-flow analysis, dispatch, storage control, dynamics). "The core idea of the framework is topairentries across the two maps rather than teach them in isolation." Each module keeps the same generic AI workflow but anchors it in a recognizable power-system problem, directly addressing the survey finding that image-classification exemplars feel disconnected from power engineering.

## Design Implications

### Context
#### Requirements
- Every module must deliberately couple a core AI concept to a representative power-system task so learners see why the method matters
#### Constraints
- Modules are arranged in three tiers of increasing conceptual and engineering complexity, from foundational supervised learning to research-edge methods

### Target Learners
- beginners, students, practitioners, and interdisciplinary learners in power and energy systems

### Learning Goals
- core AI concepts (regression, convolution, learned constraints, DRL, physics-informed learning) as applied to power-system tasks

### Claims
- [Demand For Power Specific Hands On Ai Examples](../claims/demand-for-power-specific-hands-on-ai-examples.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Concept-task pairing** (couple): no wiki element named. Meets each core AI concept deliberately coupled to a representative power-system task.
2. **Anchored AI workflow** (apply): [Application of Knowledge](../elements/application-of-knowledge.md). Works the same generic AI workflow anchored in a recognizable power-system problem.
3. **Tiered complexity climb** (ramp complexity): [Simple-to-complex sequencing](../elements/simple-to-complex-sequencing.md). Advances through three tiers of increasing conceptual and engineering complexity, from foundational supervised learning to research-edge methods.

## Related Designs
- 

## Examples
-

## Key Sources
- Junjie Yin, Buxin She, Xinyu Feng, Fangxing (Fran) Li. (2026). Bridging Artificial Intelligence and Power Systems Education Using a Hands-On Executable Framework. arXiv preprint. https://arxiv.org/abs/2608.02599
