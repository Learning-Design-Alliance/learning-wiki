---
type: claim
title: School-year-level shocks make changes in prior test scores correlated with changes in current mean value-added across cohorts
description: School-year-level shocks make changes in prior test scores correlated with changes in current mean value-added across cohorts
id: school-year-shocks-correlate-prior-scores-va-changes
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

# School-year-level shocks make changes in prior test scores correlated with changes in current mean value-added across cohorts

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · theoretical `r3` · `q1`
> **Currency** · newest study 2017 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2020**: tool and model accuracy changes quickly

## Subclaims
`q1 i?` In a simulated quasi-experimental setting with school-by-year shocks (autocorrelation 0.35), changes in lagged scores are correlated with changes in current mean VA across cohorts, reproducing the pattern Rothstein identified. [→ Raj Chetty 2015](#raj-chetty-2015)

## Evidence

### Raj Chetty 2015

Chetty, R., Friedman, J. N., & Rockoff, J. E. (2017). Measuring the Impacts of Teachers: Reply. *American Economic Review*, 107(6), 1685-1717. https://doi.org/10.1257/aer.20170108

`q1 · i?` · `theoretical · r3`

Stata simulation in Online Appendix C simulating 10,000 schools, six grades and six years with teacher effects, class effects, student noise, and school-by-year shocks (sd .08, rho_sy 0.35), then running quasi-experimental regressions of score and lagged-score changes on leave-out VA estimates, including Rothstein (2016) leave-three-out shrinkage.

> "This simulation shows that prior test score changes with be correlated with changes in current mean VA across cohorts when there are school-year level shocks"

## Discussion


## Related Claims
- [Teacher followers can mechanically produce correlations between changes in current value-added and prior test scores across cohorts](followers-generate-va-prior-score-correlations.md) — related
- [Imputing zeros for missing value-added estimates downward-biases the coefficient in regressions of score changes on VA changes when VA is correlated across teachers in a cell](zero-imputation-biases-va-change-coefficient.md) — related
