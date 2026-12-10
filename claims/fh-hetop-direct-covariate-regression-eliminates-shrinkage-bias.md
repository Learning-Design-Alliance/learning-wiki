---
type: claim
title: Including covariates directly in the FH-HETOP model eliminates the shrinkage bias that two-stage regression on derived estimates suffers
description: Including covariates directly in the FH-HETOP model eliminates the shrinkage bias that two-stage regression on derived estimates suffers
id: fh-hetop-direct-covariate-regression-eliminates-shrinkage-bias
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
    q: 1
    i: "?"
    kind: design
    rigour: 2
---

# Including covariates directly in the FH-HETOP model eliminates the shrinkage bias that two-stage regression on derived estimates suffers

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q1`
> **Currency** · newest study 2018 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q1 i?` In second-stage regressions on a covariate omitted from estimation, direct estimates were approximately unbiased and most accurate, posterior means had a large negative shrinkage bias, and triple goal partially mitigated the problem. [→ Lockwood 2018](#lockwood-2018)
`q1 i?` Estimating regression coefficients directly from the FH-HETOP model with the covariate included eliminated the bias and improved accuracy compared with the two-stage procedure. [→ Lockwood 2018 (2)](#lockwood-2018-2)

## Evidence

### Lockwood 2018

Lockwood, J. R., Castellano, K. E., & Shear, B. R. (2018). Flexible Bayesian Models for Inferences From Coarsened, Group-Level Achievement Data. Journal of Educational and Behavioral Statistics, 43(6), 663-692. https://doi.org/10.3102/1076998618795124

`q1 · i?` · `design · r2`

Simulation study of second-stage regression of derived estimates on a covariate deliberately omitted from model fitting. The article reports direct-estimate regression was "approximately unbiased and is most accurate" while posterior mean regression had large negative shrinkage bias.

> "Second-stage regression using DE is approximately unbiased and is most accurate (fourth row of Table 1), while that using PM has a large negative bias due to shrinkage, which degrades accuracy."

### Lockwood 2018 (2)

Lockwood, J. R., Castellano, K. E., & Shear, B. R. (2018). Flexible Bayesian Models for Inferences From Coarsened, Group-Level Achievement Data. Journal of Educational and Behavioral Statistics, 43(6), 663-692. https://doi.org/10.3102/1076998618795124

`q1 · i?` · `design · r2`

Parallel simulations fitting the FH-HETOP model with the covariate included. Direct estimation of the regression coefficients "eliminates the bias" and improved accuracy relative to the two-stage procedure using direct estimates.

> "Estimating the regression coefficients directly from the FH-HETOP model eliminates the bias, and it also improves accuracy compared to estimating the regression coefficients using a two-stage procedure."

## Discussion


## Related Claims
- [Direct MLE estimates are negatively biased for group SDs and do not exist when groups have sparse category counts](de-negative-bias-group-sds-mle-nonexistence.md) — related
- [Models including covariates fit better than no-covariate models in the ECLS-K application by WAIC](waic-favors-covariate-models-ecls-k.md) — related
