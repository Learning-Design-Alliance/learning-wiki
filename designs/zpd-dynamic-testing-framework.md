---
type: design
id: zpd-dynamic-testing-framework
title: "Dynamic testing grounded in Vygotsky's zone of proximal development, with IRT modelling of change"
description: "The article presents dynamic testing as an assessment approach drawing \"upon Vygotsky's theory of the zone of proximal development (ZPD)\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-08
sources:
  - id: touw-2020
    resource: "https://doi.org/10.1111/bjep.12272"
    title: "Touw, K. W. J., Vogelaar, B., Thissen, F., Rovers, S., & Resing, W. C. M. (2020). Progression and individual differences in children's series completion after dynamic testing. The British Journal of Educational Psychology, 90(1), 184-205. https://doi.org/10.1111/bjep.12272"
    author: "Touw, K. W. J., Vogelaar, B., Thissen, F., Rovers, S., & Resing, W. C. M"
---

# Dynamic testing grounded in Vygotsky's zone of proximal development, with IRT modelling of change

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The article presents dynamic testing as an assessment approach drawing "upon Vygotsky's theory of the zone of proximal development (ZPD)". Dynamic tests "examine the changes that occur during an assessment by incorporating feedback and training into the testing phases, providing information about the individual's ZPD". Because classical gain scores are criticized for ceiling effects and regression to the mean, the study uses item response theory models that "enable estimating the probability of solving an item correctly, based on the child's ability and the item difficulties", giving a more favourable reliability of gain scores in dynamic testing contexts.

## Design Implications

### Context
#### Requirements
- A pre-test-training-post-test design with parallel item structures; IRT modelling (here Embretson's MRMLC) with condition as a covariate
#### Constraints
- Gain-score interpretation depends on item difficulty range; the authors note four-point gains from 1 to 5 items can mean something different than gains from 13 to 18 points on a 20-item test

### Target Learners
- school-age children undergoing cognitive assessment

### Learning Goals
- measuring learning processes, modifiability, and potential for change

### Claims
- [Dynamic Training Larger Irt Gain Scores](../claims/dynamic-training-larger-irt-gain-scores.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pre-test** (Baseline assessment): [Assess performance](../elements/assess-performance.md). Administer an initial test with parallel item structures to establish the child's starting ability.
2. **Training with feedback** (Guided improvement): [Provide Feedback](../elements/provide-feedback.md). Incorporate feedback and training into the testing phases to reveal the child's modifiability.
3. **Post-test** (Change assessment): [Assess performance](../elements/assess-performance.md). Re-administer the parallel test to examine the changes that occurred during assessment.
4. **IRT modelling of gains** (Measure learning): [Data Analysis](../elements/data-analysis.md). Model change with item response theory to estimate the probability of solving items correctly from ability and item difficulty.

## Related Designs
- 

## Examples
-

## Key Sources
- Touw, K. W. J., Vogelaar, B., Thissen, F., Rovers, S., & Resing, W. C. M. (2020). Progression and individual differences in children's series completion after dynamic testing. The British Journal of Educational Psychology, 90(1), 184-205. https://doi.org/10.1111/bjep.12272
