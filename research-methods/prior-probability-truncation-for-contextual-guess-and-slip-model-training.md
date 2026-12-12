---
type: research-method
id: prior-probability-truncation-for-contextual-guess-and-slip-model-training
title: Prior-probability truncation for contextual guess-and-slip model training
description: "When training contextual models of guessing and slipping, remove actions where the student's prior probability of knowing the skill is below 0.1 or above 0.9, because labels at the extremes reflect the prior rather than the evidence in successive actions."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-12
---

# Prior-probability truncation for contextual guess-and-slip model training

> **Research Method** · [All research methods](index.md)
> **Evidence** · 3 claims (3 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 3 claims rest on one study

## Description
When training contextual models of guessing and slipping, remove actions where the student's prior probability of knowing the skill is below 0.1 or above 0.9, because labels at the extremes reflect the prior rather than the evidence in successive actions. In this article "only cases where 0.1 \< P(**Ln-1**) \< 0.9 are included in the training set for the models of guessing and slipping", and the resulting model significantly outperformed prior methods across three tutors.

## Accounts
<!-- How each source describes or uses the method -->
- **Truncate knowledge-model training sets to actions whose prior knowledge probability lies between 0.1 and 0.9**: When training contextual models of guessing and slipping, remove actions where the student's prior probability of knowing the skill is below 0.1 or above 0.9, because labels at the extremes reflect the prior rather than the evidence in successive actions. In this article "only cases where 0.1 \< P(**Ln-1**) \< 0.9 are included in the training set for the models of guessing and slipping", and the resulting model significantly outperformed prior methods across three tutors. (Ryan S.J.d. Baker et al. (2008))

### Claims
- [Truncating the contextual guess-and-slip training set yields significantly better prediction of future performance than the Dirichlet Priors approach in all three Cognitive Tutor data sets](../claims/contextual-trunc-beats-dirichlet-priors-three-tutors.md) [+M]
- [Without truncation, the contextual guess-and-slip model significantly underperforms Dirichlet Priors in the Algebra data set because it estimates degenerate slip probabilities](../claims/contextual-guess-slip-algebra-degenerate-slip-failure.md) [+M]
- [Truncation significantly improves prediction over the non-truncated contextual model in the Middle School and Algebra data sets but not in Geometry](../claims/truncation-beats-non-truncated-contextual-ms-algebra.md) [+M]

## Related Research Methods
-

## Key Sources
- Ryan S.J.d. Baker, Albert T. Corbett, Vincent Aleven. (2008). Improving Contextual Models of Guessing and Slipping with a Truncated Training Set. https://learnlab.web.cmu.edu/datashop/
