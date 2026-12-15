---
type: design
id: scaffolding-adaptive-feedback-summary-assessment
title: Scaffolding-based pedagogical model with adaptive feedback grounded in Zone of Proximal Development
description: "The article's pedagogical model is \"a 'scaffolding' model which is able to give students adaptive feedbacks based on their previous learning experience\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-30
sources:
  - id: automatic-summary-assessment-for-intelligent-tutoring-systems-2009
    title: Automatic Summary Assessment for Intelligent Tutoring Systems. (2009). Preprint submitted to Elsevier February 26, 2009
    author: Automatic Summary Assessment for Intelligent Tutoring Systems
---

# Scaffolding-based pedagogical model with adaptive feedback grounded in Zone of Proximal Development

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article's pedagogical model is "a 'scaffolding' model which is able to give students adaptive feedbacks based on their previous learning experience". It draws on Vygotsky's socio-cultural theory and the Zone of Proximal Development, where scaffolding provides "individualized support based on the learner's ZPD". A dynamically updated student model stores knowledge skill levels and learning records, and the system adapts its interactivity based on performance in practice exercises. The authors argue that combining adaptive feedback with the scaffolding teaching strategy provides a better learning experience.

## Design Implications

### Context
#### Requirements
- A student model updated dynamically to reflect current learning capabilities, storing personal information and learning records
#### Constraints
- Assumes summary writing performance can be measured by assessment results

### Target Learners
- secondary school students learning English summary writing

### Learning Goals
- summary writing content skills

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Student model** (profile): no wiki element named. The system maintains a dynamically updated model of the learner's knowledge skill levels and learning records.
2. **Scaffolded support** (support): [Scaffolding: adjusting support to the child's level of development](../elements/scaffolding-adjusted-support-within-zpd.md). The learner receives individualized support calibrated to their current level of development.
3. **Practice exercises** (practice): no wiki element named. The learner works through summary-writing practice exercises while the system adapts its interactivity to their performance.
4. **Adaptive feedback** (feedback): [Provide Feedback](../elements/provide-feedback.md). The learner receives adaptive feedback shaped by their previous learning experience.

## Principles Applied
- [Scaffolding](../principles/scaffolding.md)
- [Adaptive Learning](../principles/adaptive-learning.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Automatic Summary Assessment for Intelligent Tutoring Systems. (2009). Preprint submitted to Elsevier February 26, 2009
