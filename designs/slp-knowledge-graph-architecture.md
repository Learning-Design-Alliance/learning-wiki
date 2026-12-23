---
type: design
id: slp-knowledge-graph-architecture
title: Multimodal knowledge graph architecture with problem, competency and values-based graphs
description: "The SLP's foundational knowledge architecture comprises a main multimodal knowledge graph integrating \"core concepts, treatment protocols, and representative clinical cases\" plus three specialized graphs: \"A Problem (..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: xie-2026
    resource: "https://doi.org/10.1186/s12909-026-09077-y"
    title: "Xie, Q.-r., Jones, A. Y. M., Jiang, Z., Sheng, B., Wang, X.-l., Luo, J., Chen, Q.-q., Tao, J. & Huang, J. (2026). Enhancing cardiopulmonary physiotherapy education with an AI-driven Smart Learning Platform: a quasi-experimental study. BMC Medical Education. https://doi.org/10.1186/s12909-026-09077-y"
    author: "Xie, Q.-r., Jones, A. Y. M., Jiang, Z., Sheng, B., Wang, X.-l., Luo, J., Chen, Q.-q., Tao, J. & Huang, J"
---

# Multimodal knowledge graph architecture with problem, competency and values-based graphs

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The SLP's foundational knowledge architecture comprises a main multimodal knowledge graph integrating "core concepts, treatment protocols, and representative clinical cases" plus three specialized graphs: "A Problem (Questions) Graph" connecting clinical-scenario knowledge to foster critical thinking; "a Competency Graph designed to assess student understanding of the subject through outcome-based education principles"; and a Values-based Education Graph incorporating social, political and moral development and professional ethics. Students navigate the graphs to reach linked instructional videos, simulation cases and clinical case repositories.

## Design Implications

### Context
#### Requirements
- a rigorous knowledge-point framework informed by experienced clinicians and academic staff
- digitized textbook content linked directly to graph nodes
#### Constraints
- figures were originally in Chinese and translated for publication; construction effort described for one course only

### Target Learners
- undergraduate physiotherapy students

### Learning Goals
- structured curriculum navigation
- clinical reasoning practice
- outcome-aligned competency assessment

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Graph navigation** (navigate): [Hypertext Navigation](../elements/hypertext-navigation.md). Students navigate the multimodal knowledge graph and its specialized graphs to reach linked resources.
2. **Problem graph practice** (practice): [Problem Scenario](../elements/problem-scenario.md). Learners engage the Problem (Questions) Graph connecting clinical-scenario knowledge to foster critical thinking.
3. **Competency assessment** (assess): [Assess performance](../elements/assess-performance.md). The Competency Graph assesses student understanding of the subject through outcome-based education principles.
4. **Values development** (develop): no wiki element named. The Values-based Education Graph incorporates social, political and moral development and professional ethics.

## Principles Applied
- [Competency-Based Assessment](../principles/competency-based-assessment.md)

## Related Designs
- [Slp Chaoxing Cardiopulmonary Platform](slp-chaoxing-cardiopulmonary-platform.md)
- [Slp One Core Two Wings Framework](slp-one-core-two-wings-framework.md)

## Examples
-

## Key Sources
- Xie, Q.-r., Jones, A. Y. M., Jiang, Z., Sheng, B., Wang, X.-l., Luo, J., Chen, Q.-q., Tao, J. & Huang, J. (2026). Enhancing cardiopulmonary physiotherapy education with an AI-driven Smart Learning Platform: a quasi-experimental study. BMC Medical Education. https://doi.org/10.1186/s12909-026-09077-y
