---
type: claim
title: Imputing zeros for missing value-added estimates downward-biases the coefficient in regressions of score changes on VA changes when VA is correlated across teachers in a cell
description: Imputing zeros for missing value-added estimates downward-biases the coefficient in regressions of score changes on VA changes when VA is correlated across teachers in a cell
id: zero-imputation-biases-va-change-coefficient
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-24
evidence_strength: weak
newest_evidence: 2017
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

# Imputing zeros for missing value-added estimates downward-biases the coefficient in regressions of score changes on VA changes when VA is correlated across teachers in a cell

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · theoretical `r3` · `q1`
> **Currency** · newest study 2017 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q1 i?` In a simulation with correlated VA within school-year-teacher cells and 20% missing data, imputing zeros for missing VA reduces the coefficient in the regression of changes in scores on changes in mean VA. [→ Raj Chetty 2015](#raj-chetty-2015)

## Evidence

### Raj Chetty 2015

Chetty, R., Friedman, J. N., & Rockoff, J. E. (2017). Measuring the Impacts of Teachers: Reply. *American Economic Review*, 107(6), 1685-1717. https://doi.org/10.1257/aer.20170108

`q1 · i?` · `theoretical · r3`

Stata simulation in Online Appendix C generating one million teacher-year observations with VA autocorrelation of 0.2 across years and 20% missingness (rand<.2), then comparing full-sample, no-missing, and zero-imputed regression coefficients. The code comment states the imputed coefficient "is downward-biased".

> "This simulation shows that imputing zeros reduces the coefficient in the regression of changes in scores on changes in mean VA when VA is correlated across teachers in a cell"

## Discussion


## Related Claims
- [Teacher followers can mechanically produce correlations between changes in current value-added and prior test scores across cohorts](followers-generate-va-prior-score-correlations.md) — related
- [School-year-level shocks make changes in prior test scores correlated with changes in current mean value-added across cohorts](school-year-shocks-correlate-prior-scores-va-changes.md) — related
- [Imputing missing predictor values without conditioning on the outcome variable biases estimates toward zero even when data are missing completely at random](imputation-omitting-outcome-biases-toward-zero.md) — a broader claim this one bears on
