---
type: strategy
id: empirical-bayes-updating-of-skills-prior
title: Update the fixed prior distribution over skills patterns with empirical Bayes methods at each EM iteration to better reflect the observed data.
description: "The article notes that the EM algorithm uses a fixed distribution for p(α), so \"the same multinomial probabilities are used for all the expectation cycles of the algorithm.\" As an improvement, it recommends that \"usin..."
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

# Update the fixed prior distribution over skills patterns with empirical Bayes methods at each EM iteration to better reflect the observed data.

> **Strategy** · [All strategies](index.md)
> **Evidence** · no claims cited

## Description
The article notes that the EM algorithm uses a fixed distribution for p(α), so "the same multinomial probabilities are used for all the expectation cycles of the algorithm." As an improvement, it recommends that "using empirical Bayes methods (Bradley & Louis, 2000), these probabilities can be updated in each iteration to more closely reﬂect the characteristics of the observed data," an option found in calibration software for traditional IRMs and one the article's EM algorithm can easily accommodate.

## Design Implications

### Context
#### Requirements
- The EM algorithm in the article must be updated to recompute the prior probabilities in each iteration.
#### Constraints
- The article states this option provides more accurate estimates in situations where the assumed examinee distribution is markedly different from that of the examinee population in consideration.

### Target Learners
- examinee populations whose distribution differs from the assumed prior

### Target Learning Goals
- more accurate DINA parameter estimation when the assumed examinee distribution is misspecified

## Related Strategies

- [Using theoretically based hierarchical skills structures to constrain the number of permissible skills patterns reduces the computational demand of the EM algorithm.](hierarchical-skills-structures-reduce-em-computational-demand.md)

## Examples
-

## Key Sources
- Jimmy de la Torre. (2009). DINA Model and Parameter Estimation: A Didactic. Journal of Educational and Behavioral Statistics, 34(1), 115-130. https://doi.org/10.3102/1076998607309474
