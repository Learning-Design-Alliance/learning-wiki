---
type: strategy
id: hierarchical-skills-structures-reduce-em-computational-demand
title: Using theoretically based hierarchical skills structures to constrain the number of permissible skills patterns reduces the computational demand of the EM algorithm.
description: When theoretically based hierarchical skills structures, such as those described by Leighton, Gierl, and Hunka (2004), are applicable, the computational demand in the expectation cycle of the EM algorithm can be reduc...
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-29
sources:
  - id: jimmy-de-la-torre-2009
    resource: "https://doi.org/10.3102/1076998607309474"
    title: "Jimmy de la Torre. (2009). DINA Model and Parameter Estimation: A Didactic. Journal of Educational and Behavioral Statistics, 34(1), 115-130. https://doi.org/10.3102/1076998607309474"
    author: Jimmy de la Torre
---

# Using theoretically based hierarchical skills structures to constrain the number of permissible skills patterns reduces the computational demand of the EM algorithm.

> **Strategy** · [All strategies](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 theoretical), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
When theoretically based hierarchical skills structures, such as those described by Leighton, Gierl, and Hunka (2004), are applicable, the computational demand in the expectation cycle of the EM algorithm can be reduced dramatically by properly modifying the algorithm described in the article's appendix. This is offered as another solution, in addition to the HO-DINA model, to the computational expense of the EM algorithm with relatively large K.

## Design Implications

### Context
#### Requirements
- The hierarchical skills structures must be applicable to the domain being assessed.
#### Constraints
- This addresses the EM algorithm's computational expense with relatively large K; the article notes the algorithm may become computationally expensive to implement with relatively large K.

### Target Learners
- examinees in cognitive diagnosis settings

### Target Learning Goals
- reducing computational demand of the EM algorithm for the DINA model

## Claims

- [For the fraction subtraction data, the EM and MCMC algorithms for the DINA and HO-DINA models provide remarkably similar estimates, indicating the higher-order constraint is reasonable for these data.](../claims/em-mcmc-similar-estimates-fraction-subtraction.md) [+W]

## Related Strategies

- [Update the fixed prior distribution over skills patterns with empirical Bayes methods at each EM iteration to better reflect the observed data.](empirical-bayes-updating-of-skills-prior.md)

## Examples
-

## Key Sources
- Jimmy de la Torre. (2009). DINA Model and Parameter Estimation: A Didactic. Journal of Educational and Behavioral Statistics, 34(1), 115-130. https://doi.org/10.3102/1076998607309474
