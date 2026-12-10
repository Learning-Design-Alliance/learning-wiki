---
type: claim
title: Constrained Bayes and triple goal estimators reproduce the spread of true group means while direct estimates overdisperse and posterior means underdisperse
description: Constrained Bayes and triple goal estimators reproduce the spread of true group means while direct estimates overdisperse and posterior means underdisperse
id: cb-tg-estimators-match-true-group-mean-spread
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2018
sources:
  - id: lockwood-2018
    resource: "https://doi.org/10.3102/1076998618795124"
    title: "Lockwood, J. R., Castellano, K. E., & Shear, B. R. (2018). Flexible Bayesian Models for Inferences From Coarsened, Group-Level Achievement Data. Journal of Educational and Behavioral Statistics, 43(6), 663-692. https://doi.org/10.3102/1076998618795124"
    author: "Lockwood, J. R., Castellano, K. E., & Shear, B. R."
    q: 1
    i: "?"
    kind: theoretical
    rigour: 3
  - id: lockwood-2018-2
    resource: "https://doi.org/10.3102/1076998618795124"
    title: "Lockwood, J. R., Castellano, K. E., & Shear, B. R. (2018). Flexible Bayesian Models for Inferences From Coarsened, Group-Level Achievement Data. Journal of Educational and Behavioral Statistics, 43(6), 663-692. https://doi.org/10.3102/1076998618795124"
    author: "Lockwood, J. R., Castellano, K. E., & Shear, B. R."
    q: 1
    i: "?"
    kind: design
    rigour: 2
---

# Constrained Bayes and triple goal estimators reproduce the spread of true group means while direct estimates overdisperse and posterior means underdisperse

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q1`
> **Currency** · newest study 2018 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q1 i?` In the simulation study, the empirical distribution of direct estimates of group means was overdispersed (SD .53) relative to the true parameters, contributing to lower accuracy. [→ Lockwood 2018](#lockwood-2018)
`q1 i?` Posterior means were underdispersed (SD .45), while constrained Bayes and triple goal estimators had SD .48, matching the true distribution of group means. [→ Lockwood 2018 (2)](#lockwood-2018-2)

## Evidence

### Lockwood 2018

Lockwood, J. R., Castellano, K. E., & Shear, B. R. (2018). Flexible Bayesian Models for Inferences From Coarsened, Group-Level Achievement Data. Journal of Educational and Behavioral Statistics, 43(6), 663-692. https://doi.org/10.3102/1076998618795124

`q1 · i?` · `theoretical · r3`

Simulation study comparing direct maximum likelihood estimates with posterior mean, constrained Bayes, and triple goal estimators from the FH-HETOP model for group means. The article reports the direct estimates were overdispersed and that this "contributes to the lower accuracy of DE relative to the other estimators".

> "However, the empirical distribution of DE across groups and simulation replications has SD ¼ .53, which is overdispersed relative to the true parameters and contributes to the lower accuracy of DE relative to the other estimators"

### Lockwood 2018 (2)

Lockwood, J. R., Castellano, K. E., & Shear, B. R. (2018). Flexible Bayesian Models for Inferences From Coarsened, Group-Level Achievement Data. Journal of Educational and Behavioral Statistics, 43(6), 663-692. https://doi.org/10.3102/1076998618795124

`q1 · i?` · `design · r2`

Same simulation study of group mean estimators. Posterior means were underdispersed, while the article reports that constrained Bayes and triple goal estimators had SD of .48, "matching the truth".

> "The empirical distribution of PM is underdispersed, with SD of .45. Alternatively, both the TG and CB estimators have SD of .48, matching the truth."

## Discussion


## Related Claims
- [Direct MLE estimates are negatively biased for group SDs and do not exist when groups have sparse category counts](de-negative-bias-group-sds-mle-nonexistence.md) — related
- [Distributions of estimated intervention effects overstate the spread of true effects; adjusted empirical Bayes estimates reduce the spread by about 16% for cumulative semesters enrolled](estimated-effect-distributions-overstate-true-effect-spread.md) — related
