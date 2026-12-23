---
type: design
id: fuzzy-logic-assessment-architecture
title: Fuzzy logic assessment (FLA) as a rule-based architecture representing competence as graded membership
description: FLA models competence as a matter of degree rather than discrete category membership, drawing on fuzzy set theory.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: naccache-h-and-hleiss-r-2026
    resource: "https://doi.org/10.3389/feduc.2026.1840093"
    title: "Naccache H and Hleiss R (2026) Reducing classification risk in developmental performance assessment using fuzzy logic: evidence from preservice mathematics teacher education. Front. Educ. https://doi.org/10.3389/feduc.2026.1840093"
    author: Naccache H and Hleiss R
---

# Fuzzy logic assessment (FLA) as a rule-based architecture representing competence as graded membership

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 1 claim rests on one study

## Description
FLA models competence as a matter of degree rather than discrete category membership, drawing on fuzzy set theory. In this study, a Mamdani-type system fuzzified 0–100 rubric scores for lesson plan quality and microteaching performance using trapezoidal membership functions, applied nine IF–THEN rules, and used centroid defuzzification to yield continuous competency scores. The article states that "Trapezoidal functions were selected to allow partial membership across adjacent performance categories, reflecting transitional competence states typical of early professional learning."

## Design Implications

### Context
#### Requirements
- Two scored input dimensions (lesson plan quality and microteaching performance) with linguistic categories defined by behavioral anchors
- A rule base developed and validated through expert consultation, here a Delphi process with five experts achieving consensus on all nine rules
#### Constraints
- The architecture was implemented with two core inputs rather than multiple subcomponents, a design choice the authors made for coherence and interpretability
- Parameter boundaries were informed by empirical distributions and expert review; minor boundary variations did not substantially alter classification patterns

### Target Learners
- preservice secondary mathematics teachers

### Learning Goals
- instructional readiness integrating lesson planning quality and microteaching performance

### Claims
- [Fla Greater Differentiation Than Aggregation](../claims/fla-greater-differentiation-than-aggregation.md) [+M]

## Related Designs
- 

## Examples
-

## Key Sources
- Naccache H and Hleiss R (2026) Reducing classification risk in developmental performance assessment using fuzzy logic: evidence from preservice mathematics teacher education. Front. Educ. https://doi.org/10.3389/feduc.2026.1840093
