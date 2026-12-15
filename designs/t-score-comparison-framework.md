---
type: design
id: t-score-comparison-framework
title: "The t'-score framework: a continuous, set-paradigm measure of disagreement between two measurements relative to their combined uncertainty"
description: "The t'-score takes the difference between two measurements A and B and normalizes it by the combined uncertainty of the difference, defined as t'=A−B over the square root of δA²+δB²."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: ng-holmes-da-bonn-2015
    resource: "https://www.aapt.org"
    title: "N.G. Holmes & D.A. Bonn. (2015). Quantitative comparisons to promote inquiry in the introductory physics lab. The Physics Teacher. https://www.aapt.org"
    author: "N.G. Holmes & D.A. Bonn"
---

# The t'-score framework: a continuous, set-paradigm measure of disagreement between two measurements relative to their combined uncertainty

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The t'-score takes the difference between two measurements A and B and normalizes it by the combined uncertainty of the difference, defined as t'=A−B over the square root of δA²+δB². The article states that "the t'-score gives a quantitative measure of how different the two measurements are relative to their uncertainties", similar to sigma levels in particle physics. It replaces dichotomous overlapping-error-bar comparisons with a continuous scale and prescribes follow-up behaviours by score magnitude (Table 1).

## Design Implications

### Context
#### Requirements
- Students must first be instructed in standard deviation, standard uncertainty in the mean, and t'-scores before applying the framework
#### Constraints
- The article notes it is structurally similar to Student's t but "we do not make inferences from the statistic on the t distribution"

### Target Learners
- introductory college physics students

### Learning Goals
- measurement and uncertainty understanding
- autonomous experimental design
- reflection on data quality

### Claims
- [Sqilab Iterate Improve Measurement Quality](../claims/sqilab-iterate-improve-measurement-quality.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Prerequisite instruction** (instruct): [Provide guidance](../elements/provide-guidance.md). Students are first instructed in standard deviation, standard uncertainty in the mean, and t'-scores before applying the framework.
2. **Apply the t'-score** (apply): [Data Analysis](../elements/data-analysis.md). Learners compute t'=(A−B)/√(δA²+δB²) to quantify how different two measurements are relative to their combined uncertainty.
3. **Act on the score** (follow up): no wiki element named. Learners take the follow-up action the framework prescribes for their score's magnitude.

## Related Designs
- 

## Examples
-

## Key Sources
- N.G. Holmes & D.A. Bonn. (2015). Quantitative comparisons to promote inquiry in the introductory physics lab. The Physics Teacher. https://www.aapt.org
