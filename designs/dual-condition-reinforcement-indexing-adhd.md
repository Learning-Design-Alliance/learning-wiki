---
type: design
id: dual-condition-reinforcement-indexing-adhd
title: Dual-condition reinforcement-sensitivity indexing of visuospatial WM and STM in ADHD subtypes
description: "The study operationalizes reinforcement sensitivity by administering the same visuospatial WM and STM tasks under two conditions: a standard feedback-only condition and a high-reinforcement condition adding a monetary..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-17
sources:
  - id: s-dovis-2015
    resource: "https://doi.org/10.1007/s00787-014-0612-1"
    title: "S. Dovis, S. van der Oord, H.M. Huizenga, R.W. Wiers, P.J.M. Prins. (2015). Prevalence and diagnostic validity of motivational impairments and deficits in visuospatial short-term memory and working memory in ADHD subtypes. European Child & Adolescent Psychiatry, 24(5), 575-590. https://doi.org/10.1007/s00787-014-0612-1"
    author: S. Dovis, S. van der Oord, H.M. Huizenga, R.W. Wiers, P.J.M. Prins
---

# Dual-condition reinforcement-sensitivity indexing of visuospatial WM and STM in ADHD subtypes

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The study operationalizes reinforcement sensitivity by administering the same visuospatial WM and STM tasks under two conditions: a standard feedback-only condition and a high-reinforcement condition adding a monetary reward. Reinforcement sensitivity is then indexed as the difference in performance between the reinforcement conditions, allowing motivational impairment to be measured separately from baseline memory capacity. This design also permits subtype comparisons (ADHD-C vs ADHD-I vs controls) while controlling for the interaction between motivational impairments and cognitive performance.

## Design Implications

### Context
#### Requirements
- Administration of identical visuospatial WM and STM tasks under both a standard feedback-only condition and a high-reinforcement condition
#### Constraints
- Reinforcement sensitivity is operationalized only as the performance difference between the two conditions, not as a broader motivational construct

### Target Learners
- children aged 8-12 with ADHD-C or ADHD-I
- typically developing children aged 8-12

### Learning Goals
- measuring visuospatial working memory and short-term memory capacity
- indexing sensitivity to reinforcement

### Claims
- [Motivational Impairments Uncommon 22 Percent Equal Subtypes](../claims/motivational-impairments-uncommon-22-percent-equal-subtypes.md) [+M]
- [Memory Motivation Independent Neuropsychological Domains](../claims/memory-motivation-independent-neuropsychological-domains.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Standard feedback-only condition** (Baseline measurement): [Provide Feedback](../elements/provide-feedback.md). Administer identical visuospatial WM and STM tasks under a standard feedback-only condition.
2. **High-reinforcement condition** (Motivated measurement): [Reinforcement](../elements/reinforcement.md). Administer the same tasks again with a monetary reward added to heighten reinforcement.
3. **Indexing reinforcement sensitivity** (Difference scoring): no wiki element named. Compute each learner's reinforcement sensitivity as the performance difference between the two conditions.
4. **Subtype comparison** (Group comparison): no wiki element named. Compare ADHD-C, ADHD-I, and control learners while controlling for motivation-performance interaction.

## Related Designs
- 

## Examples
-

## Key Sources
- S. Dovis, S. van der Oord, H.M. Huizenga, R.W. Wiers, P.J.M. Prins. (2015). Prevalence and diagnostic validity of motivational impairments and deficits in visuospatial short-term memory and working memory in ADHD subtypes. European Child & Adolescent Psychiatry, 24(5), 575-590. https://doi.org/10.1007/s00787-014-0612-1
