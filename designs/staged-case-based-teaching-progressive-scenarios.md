---
type: design
id: staged-case-based-teaching-progressive-scenarios
title: Staged case-based teaching that presents clinical information progressively to reduce cognitive load
description: "The intervention organized complex cardiovascular scenarios into sequential learning steps: an introductory module using problem-based learning principles with common scenarios (e.g., acute chest pain, postoperative l..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-04
sources:
  - id: yang-yuehang-2026
    resource: "https://doi.org/10.1186/s12909-026-09993-z"
    title: "Yang Yuehang, Sheng Li, Huang Liang, Guo Qiannan, Hu Yuting, Shi Jiawei. (2026). Application of an AI-enabled personalized medical education model for improving clinical thinking among cardiovascular surgery trainees. BMC Medical Education. https://doi.org/10.1186/s12909-026-09993-z"
    author: Yang Yuehang, Sheng Li, Huang Liang, Guo Qiannan, Hu Yuting, Shi Jiawei
---

# Staged case-based teaching that presents clinical information progressively to reduce cognitive load

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 1 claim rests on one study

## Description
The intervention organized complex cardiovascular scenarios into sequential learning steps: an introductory module using problem-based learning principles with common scenarios (e.g., acute chest pain, postoperative low cardiac output), and an advanced module with complex scenarios containing multiple clinical variables and distracting information. "By dividing complex cardiovascular surgery scenarios into sequential learning steps, this approach may reduce cognitive load and provide more opportunities for active reasoning." Interactive questions guided next-step examination choices, diagnosis identification, and management decisions.

## Design Implications

### Context
#### Requirements
- Case materials integrating history, examination, laboratory, and imaging data
- Embedded interactive questions and guideline-based explanatory notes
- Progression from common introductory scenarios to complex advanced scenarios
#### Constraints
- The authors state this may reduce cognitive load; the cognitive-load mechanism was not directly measured in the study

### Target Learners
- Cardiovascular surgery trainees in specialized training

### Learning Goals
- Clinical reasoning and diagnostic decision-making
- Synthesizing complex clinical information

### Claims
- [Ai Teaching Ctdi Cv Total Score Higher](../claims/ai-teaching-ctdi-cv-total-score-higher.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Introductory module** (Build foundations): [Problem Scenario](../elements/problem-scenario.md). Works through common cardiovascular scenarios, such as acute chest pain, in a problem-based introductory module.
2. **Interactive case decisions** (Practice decisions): [Decision-Making](../elements/decision-making.md). Answers embedded interactive questions that steer next-step examination choices, diagnosis identification, and management decisions.
3. **Advanced module** (Extend complexity): [Case-Based Learning](../elements/case-based-learning.md). Works through complex scenarios containing multiple clinical variables and distracting information.

## Principles Applied
- [Problem-based Learning](../principles/problem-based-learning.md)
- [Cognitive Load Management](../principles/cognitive-load-management.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Yang Yuehang, Sheng Li, Huang Liang, Guo Qiannan, Hu Yuting, Shi Jiawei. (2026). Application of an AI-enabled personalized medical education model for improving clinical thinking among cardiovascular surgery trainees. BMC Medical Education. https://doi.org/10.1186/s12909-026-09993-z
