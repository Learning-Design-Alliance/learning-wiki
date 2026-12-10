---
type: claim
title: Direct MLE estimates are negatively biased for group SDs and do not exist when groups have sparse category counts
description: Direct MLE estimates are negatively biased for group SDs and do not exist when groups have sparse category counts
id: de-negative-bias-group-sds-mle-nonexistence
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
    kind: design
    rigour: 2
  - id: lockwood-2018-2
    resource: "https://doi.org/10.3102/1076998618795124"
    title: "Lockwood, J. R., Castellano, K. E., & Shear, B. R. (2018). Flexible Bayesian Models for Inferences From Coarsened, Group-Level Achievement Data. Journal of Educational and Behavioral Statistics, 43(6), 663-692. https://doi.org/10.3102/1076998618795124"
    author: "Lockwood, J. R., Castellano, K. E., & Shear, B. R."
    q: 2
    i: "?"
    kind: theoretical
    rigour: 3
---

# Direct MLE estimates are negatively biased for group SDs and do not exist when groups have sparse category counts

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q1`–`q2`
> **Currency** · newest study 2018 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q1 i?` In the simulation study, direct estimates showed negative bias across the range of true group SDs, while constrained Bayes and triple goal estimators showed somewhat less shrinkage bias than posterior means. [→ Lockwood 2018](#lockwood-2018)
`q2 i?` In the ECLS-K application, direct estimates computed by MLE did not exist because 117 of 569 schools had nonzero counts in only one or two of the five categories. [→ Lockwood 2018 (2)](#lockwood-2018-2)

## Evidence

### Lockwood 2018

Lockwood, J. R., Castellano, K. E., & Shear, B. R. (2018). Flexible Bayesian Models for Inferences From Coarsened, Group-Level Achievement Data. Journal of Educational and Behavioral Statistics, 43(6), 663-692. https://doi.org/10.3102/1076998618795124

`q1 · i?` · `design · r2`

Simulation study of group SD estimators (bottom half of Figure 1). The article reports negative bias for direct estimates and that constrained Bayes and triple goal estimators show "somewhat less such bias than PM".

> "DE has negative bias across the range of true parameters, whereas the other estimators again demonstrate the expected shrinkage bias, with CB and TG demonstrating somewhat less such bias than PM."

### Lockwood 2018 (2)

Lockwood, J. R., Castellano, K. E., & Shear, B. R. (2018). Flexible Bayesian Models for Inferences From Coarsened, Group-Level Achievement Data. Journal of Educational and Behavioral Statistics, 43(6), 663-692. https://doi.org/10.3102/1076998618795124

`q2 · i?` · `theoretical · r3`

Application of the FH-HETOP model to ECLS-K kindergarten math proficiency counts; "the preponderance of small schools makes this a prime data set for a FH-HETOP model application". Sparse category counts made maximum likelihood direct estimates nonexistent for these data.

> "Moreover, 117 of the 569 schools (20.6%) have nonzero counts for only one or two of the K ¼ 5 categories, so that the DE computed by MLE do not exist for these data."

## Discussion


## Related Claims
- [Constrained Bayes and triple goal estimators reproduce the spread of true group means while direct estimates overdisperse and posterior means underdisperse](cb-tg-estimators-match-true-group-mean-spread.md) — related
- [Including covariates directly in the FH-HETOP model eliminates the shrinkage bias that two-stage regression on derived estimates suffers](fh-hetop-direct-covariate-regression-eliminates-shrinkage-bias.md) — related
