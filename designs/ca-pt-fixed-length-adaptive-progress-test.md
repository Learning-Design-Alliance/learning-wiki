---
type: design
id: ca-pt-fixed-length-adaptive-progress-test
title: Fixed-length computer adaptive progress test (CA-PT) with Rasch-calibrated item bank
description: "A 135-MCQ digital progress test built from a bank of 3400 Rasch-calibrated questions drawn from 30 previous linear tests, delivering \"120 calibrated questions, and 15 non-adaptive pretest questions\" per student accord..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-07
sources:
  - id: van-wijk-ev-2024
    resource: "https://doi.org/10.5334/pme.1345"
    title: "Van Wijk EV, Donkers J, De Laat PCJ, Meiboom AA, Jacobs B, Ravesloot JH, Tio RA, Van Der Vleuten CPM, Langers AMJ, Bremers AJA. (2024). Computer Adaptive vs. Non-adaptive Medical Progress Testing: Feasibility, Test Performance, and Student Experiences. Perspectives on Medical Education. https://doi.org/10.5334/pme.1345"
    author: Van Wijk EV, Donkers J, De Laat PCJ, Meiboom AA, Jacobs B, Ravesloot JH, Tio RA, Van Der Vleuten CPM, Langers AMJ, Bremers AJA
---

# Fixed-length computer adaptive progress test (CA-PT) with Rasch-calibrated item bank

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 2 claims rest on one study

## Description
A 135-MCQ digital progress test built from a bank of 3400 Rasch-calibrated questions drawn from 30 previous linear tests, delivering "120 calibrated questions, and 15 non-adaptive pretest questions" per student according to the PT blueprint. Six non-adaptive starter questions give a first ability estimate, after which the algorithm adapts item difficulty; navigation is unidirectional and the score is the estimated ability level (theta). It was administered in TestVision in an authentic exam setting.

## Design Implications

### Context
#### Requirements
- A calibrated item bank with difficulty and discrimination parameters, blueprint labels for category and discipline, and enemy-item exclusion rules
- A pre-determined item-selection algorithm and digital delivery platform
#### Constraints
- Navigation is only unidirectional, unlike the conventional PT where students could review and change answers
- The question-mark option of the conventional PT is absent

### Target Learners
- medical students across all years of a six-year curriculum

### Learning Goals
- reliable assessment of end-of-curriculum medical functional knowledge at each student's ability level

### Claims
- [Ca Pt Strong Correlation Conventional Pt](../claims/ca-pt-strong-correlation-conventional-pt.md) [+M]
- [Ca Pt Feasible Administration](../claims/ca-pt-feasible-administration.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Authentic exam sitting** (administer test): no wiki element named. Sit the 135-MCQ digital progress test in TestVision under authentic exam conditions.
2. **Starter questions** (initial estimate): [Selected-Response Assessment Items](../elements/selected-response-assessment-items.md). Answer six non-adaptive starter questions that give a first ability estimate.
3. **Adaptive calibrated testing** (adapt difficulty): [Adaptive Difficulty](../elements/adaptive-difficulty.md). Answer 120 calibrated questions and 15 non-adaptive pretest questions while the algorithm adapts item difficulty to the running estimate.
4. **Forward-only navigation** (restrict review): no wiki element named. Move unidirectionally through the test without reviewing or changing earlier answers.
5. **Theta score** (score ability): [Assess performance](../elements/assess-performance.md). Receive the estimated ability level (theta) as the test score.

## Related Designs
- 

## Examples
-

## Key Sources
- Van Wijk EV, Donkers J, De Laat PCJ, Meiboom AA, Jacobs B, Ravesloot JH, Tio RA, Van Der Vleuten CPM, Langers AMJ, Bremers AJA. (2024). Computer Adaptive vs. Non-adaptive Medical Progress Testing: Feasibility, Test Performance, and Student Experiences. Perspectives on Medical Education. https://doi.org/10.5334/pme.1345
