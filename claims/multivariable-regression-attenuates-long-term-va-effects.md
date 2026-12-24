---
type: claim
title: "Estimates of teachers' long-term impacts are downward-biased in multivariable regressions when VA is measured with error and correlated with covariates, while two-step within-teacher residualization recovers the true effect"
description: "Estimates of teachers' long-term impacts are downward-biased in multivariable regressions when VA is measured with error and correlated with covariates, while two-step within-teacher residualization recovers the true..."
id: multivariable-regression-attenuates-long-term-va-effects
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-24
evidence_strength: weak
newest_evidence: 2017
recheck_by: 2020
sources:
  - id: raj-chetty-2015
    resource: "https://doi.org/10.1257/aer.20170108"
    title: "Chetty, R., Friedman, J. N., & Rockoff, J. E. (2017). Measuring the Impacts of Teachers: Reply. *American Economic Review*, 107(6), 1685-1717. https://doi.org/10.1257/aer.20170108"
    author: "Chetty, R., Friedman, J. N., & Rockoff, J. E."
    q: 1
    i: "?"
    kind: theoretical
    rigour: 3
---

# Estimates of teachers' long-term impacts are downward-biased in multivariable regressions when VA is measured with error and correlated with covariates, while two-step within-teacher residualization recovers the true effect

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · theoretical `r3` · `q1`
> **Currency** · newest study 2017 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2020**: tool and model accuracy changes quickly

## Subclaims
`q1 i?` In a simulation with a true earnings effect of 100 per unit of VA and covariate correlation 0.33, the two-step residualization estimator yields the correct long-run effect while the multivariable regression yields an attenuated coefficient. [→ Raj Chetty 2015](#raj-chetty-2015)

## Evidence

### Raj Chetty 2015

Chetty, R., Friedman, J. N., & Rockoff, J. E. (2017). Measuring the Impacts of Teachers: Reply. *American Economic Review*, 107(6), 1685-1717. https://doi.org/10.1257/aer.20170108

`q1 · i?` · `theoretical · r3`

Stata simulation in Online Appendix C (seed 7817806) generating test-score VA, pure earnings VA, and a covariate X correlated 0.33 with total earnings VA, with true_coeff set to 100. Code comments state the two-step within-teacher approach "Yields correct estimate of long-run effects as expected" while the multivariable regression "Yields attenuated coefficient as expected".

> "This simulation shows that estimates of long-term impacts are downward-biased in a multi-variable regression because VA is estimated with error and is correlated with X"

## Discussion


## Related Claims
- [When covariate effects on long-term outcomes are estimated using within-teacher variation, residualizing teacher value-added with respect to covariates yields an inconsistent estimate of the value-added effect](within-teacher-residualization-do-not-residualize-va.md) — related
- [Imputing missing predictor values without conditioning on the outcome variable biases estimates toward zero even when data are missing completely at random](imputation-omitting-outcome-biases-toward-zero.md) — related
