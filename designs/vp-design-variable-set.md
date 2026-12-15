---
type: design
id: vp-design-variable-set
title: VP design-variable set spanning narrative structure, navigation, scoring, question types, feedback and data-gathering techniques
description: The authors deliberately encoded a set of design variables into two 30-minute musculoskeletal VP cases, selected by consensus from a literature review and review of publicly available cases and restricted to features...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-10
sources:
  - id: bateman-j-2013
    resource: "https://doi.org/10.1111/medu.12151"
    title: "Bateman J, Allen M, Samani D, Kidd J, Davies D. (2013). Virtual patient design: exploring what works and why. A grounded theory study. Medical Education. https://doi.org/10.1111/medu.12151"
    author: Bateman J, Allen M, Samani D, Kidd J, Davies D
---

# VP design-variable set spanning narrative structure, navigation, scoring, question types, feedback and data-gathering techniques

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 qualitative), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The authors deliberately encoded a set of design variables into two 30-minute musculoskeletal VP cases, selected by consensus from a literature review and review of publicly available cases and restricted to features compatible with Medbiquitous interoperability standards. "These variables included: branching and linear case narratives; freedom of navigation through the case; visible scoring systems; different question types such as multiple-choice questions; key feature problems, and Bayesian reasoning." Learning strategies included worked examples, differential diagnosis listing, feedback mechanisms, and menu-driven history taking.

## Design Implications

### Context
#### Requirements
- Design features must be compatible with MedBiquitous virtual patient interoperability standards to support sharing and repurposing
#### Constraints
- Video and audio files, natural language input and free-text questioning were excluded from the study for cost, distribution and standards reasons

### Target Learners
- undergraduate medical students

### Learning Goals
- clinical reasoning
- musculoskeletal medicine knowledge

### Claims
- [Vp Learning Core Phenomenon Four Categories](../claims/vp-learning-core-phenomenon-four-categories.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Worked example** (model): [Worked Examples](../elements/worked-examples.md). Studies a worked example as one of the case's built-in learning strategies.
2. **Navigate the case** (explore): [Hypertext Navigation](../elements/hypertext-navigation.md). Moves through the musculoskeletal VP case under its branching or linear narrative with freedom of navigation.
3. **Menu-driven history taking** (inquire): no wiki element named. Takes the virtual patient's history by choosing which questions to ask from menus.
4. **Differential diagnosis listing** (hypothesize): no wiki element named. Lists candidate diagnoses for the case to apply clinical reasoning to musculoskeletal medicine.
5. **Answer embedded questions** (assess): [Assess performance](../elements/assess-performance.md). Answers the case's multiple-choice, key feature, and Bayesian reasoning questions.
6. **Feedback and score** (correct): [Provide Feedback](../elements/provide-feedback.md). Receives feedback from the case's feedback mechanisms and sees the visible scoring system.

## Related Designs
- 

## Examples
-

## Key Sources
- Bateman J, Allen M, Samani D, Kidd J, Davies D. (2013). Virtual patient design: exploring what works and why. A grounded theory study. Medical Education. https://doi.org/10.1111/medu.12151
