---
type: design
id: rule-based-dcbl-module-antibiotic-stewardship
title: Rule-based Digital Case-Based Learning (DCBL) module with algorithm-triggered formative feedback
description: "A digital learning module comprising three online micro-cases (URTI, UTI, acute watery diarrhoea) built on \"a rule-based branching logic architecture\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-04
sources:
  - id: sunil-kumar-d-2026
    resource: "https://doi.org/10.1186/s12909-026-09810-7"
    title: "Sunil Kumar D, Sucheta Dandekar, G. Hari Prakash. (2026). Dynamic CBME in action: rule-based digital case-based learning to evaluate antibiotic-stewardship reasoning in MBBS learners. BMC Medical Education. https://doi.org/10.1186/s12909-026-09810-7"
    author: Sunil Kumar D, Sucheta Dandekar, G. Hari Prakash
---

# Rule-based Digital Case-Based Learning (DCBL) module with algorithm-triggered formative feedback

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 1 of 1 report an effect size · 2 claims rest on one study

## Description
A digital learning module comprising three online micro-cases (URTI, UTI, acute watery diarrhoea) built on "a rule-based branching logic architecture". At each decision node, "pre-authored, expert-reviewed formative feedback" was automatically triggered based on the learner's selection. The platform deliberately used no generative AI or large language model. Cases were designed to activate illness-script formation consistent with script theory.

## Design Implications

### Context
#### Requirements
- Requires pre-authored, expert-reviewed feedback content at each decision node
- Requires branching clinical logic with predefined response options
#### Constraints
- The platform did not use generative artificial intelligence and did not generate de novo adaptive text

### Target Learners
- Third- and fourth-phase MBBS learners

### Learning Goals
- Antibiotic-stewardship clinical reasoning
- Clinical decision-making under uncertainty

### Claims
- [Uti Case Significant Sct Improvement](../claims/uti-case-significant-sct-improvement.md) [+M]
- [Single Session Dcbl No Significant Overall Sct Change](../claims/single-session-dcbl-no-significant-overall-sct-change.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Enter micro-case** (engage): [Case-Based Learning](../elements/case-based-learning.md). Work through one of three online clinical micro-cases.
2. **Choose at node** (decide): [Decision-Making](../elements/decision-making.md). Select a response option at each branching decision node.
3. **Triggered feedback** (correct): [Immediate Feedback](../elements/immediate-feedback.md). Receive pre-authored, expert-reviewed formative feedback triggered by the selection.
4. **Script formation** (refine): no wiki element named. Build and refine illness scripts through the case-feedback loop.

## Principles Applied
- [Formative Assessment](../principles/formative-assessment.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Sunil Kumar D, Sucheta Dandekar, G. Hari Prakash. (2026). Dynamic CBME in action: rule-based digital case-based learning to evaluate antibiotic-stewardship reasoning in MBBS learners. BMC Medical Education. https://doi.org/10.1186/s12909-026-09810-7
