---
type: design
id: reversi-training-conditions-varying-intrinsic-and-extraneous-load
title: Jointly varying intrinsic and extraneous load in a Reversi game to isolate germane load effects
description: This design pattern uses a computer-based Reversi game with three conditions crossing a display factor affecting extraneous load (Black and White vs.
status: review
generated:
  by: claude/unspecified
  at: 2026-09-25
sources:
  - id: relations-between-cognitive-resources-and-two-types-of-germane-load-for-learning-2015
    resource: "https://eric.ed.gov/?id=ED579478"
    title: "Miwa, K., Terai, H., & Mizuno, Y. (2017). Relations between cognitive resources and two types of germane load for learning. In D. G. Sampson, J. M. Spector, D. Ifenthaler, & P. Isaías (Eds.), *Proceedings of the IADIS International Conference on Cognition and Exploratory Learning in Digital Age (CELDA 2017)*. International Association for Development of the Information Society. https://eric.ed.gov/?id=ED579478"
    author: Relations between cognitive resources and two types of germane load for learning
---

# Jointly varying intrinsic and extraneous load in a Reversi game to isolate germane load effects

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 mixed) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
This design pattern uses a computer-based Reversi game with three conditions crossing a display factor affecting extraneous load (Black and White vs. L and rL disc arrangements) with a hint factor affecting intrinsic load. Participants were "divided into three groups: 21 for the no hint and Black and White condition; 19 for the hint presentation and" the other conditions, totalling 61. Learning gains from pre- to post-test across identical, near-transfer, and far-transfer problem categories index germane load assigned during training games.

## Design Implications

### Context
#### Requirements
- A pre-test and post-test with identical, near-transfer, and far-transfer problem categories to measure score increases
- Condition manipulations that vary extraneous load (disc displays) and intrinsic load (hint availability)
#### Constraints
- 

### Target Learners
- novice game learners

### Target Goals
- game strategy learning in Reversi

### Claims
- [Germane Load Gains Limited To Identical And Near Transfer Problems](../claims/germane-load-gains-limited-to-identical-and-near-transfer-problems.md) [~M]

## Related Patterns
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pre-test** (baseline assessment): [Assess performance](../elements/assess-performance.md). Take a pre-test covering identical, near-transfer, and far-transfer problem categories to establish a baseline score.
2. **Training games** (load-varied practice): [Learning Mechanic](../elements/learning-mechanic.md). Play computer-based Reversi games under an assigned condition that varies disc display (extraneous load) and hint availability (intrinsic load).
3. **Post-test** (measure gains): [Assess performance](../elements/assess-performance.md). Take a post-test on the same problem categories so pre- to post-test score gains index the germane load assigned during training.

## Principles Applied
- [Cognitive Load Theory](../principles/cognitive-load-theory.md)

## Examples
-

## Key Sources
- Miwa, K., Terai, H., & Mizuno, Y. (2017). Relations between cognitive resources and two types of germane load for learning. In D. G. Sampson, J. M. Spector, D. Ifenthaler, & P. Isaías (Eds.), *Proceedings of the IADIS International Conference on Cognition and Exploratory Learning in Digital Age (CELDA 2017)*. International Association for Development of the Information Society. https://eric.ed.gov/?id=ED579478
