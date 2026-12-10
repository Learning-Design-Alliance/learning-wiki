---
type: claim
title: MCMC parameter recovery for the M2PL is consistently inferior to NOHARM, whose RMSEs are approximately half the size
description: MCMC parameter recovery for the M2PL is consistently inferior to NOHARM, whose RMSEs are approximately half the size
id: mcmc-m2pl-inferior-to-noharm
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2003
recheck_by: 2006
sources:
  - id: bolt-and-lall-2003
    resource: "https://doi.org/10.1177/0146621603258350"
    title: "Daniel M. Bolt and Venessa F. Lall (2003). Estimation of Compensatory and Noncompensatory Multidimensional Item Response Models Using Markov Chain Monte Carlo. Applied Psychological Measurement, 27(6), 395-414. https://doi.org/10.1177/0146621603258350"
    author: Daniel M. Bolt and Venessa F. Lall
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# MCMC parameter recovery for the M2PL is consistently inferior to NOHARM, whose RMSEs are approximately half the size

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2003 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2006**: tool and model accuracy changes quickly
> **Design limits** · Bolt and & Lall 2003: no comparison group (read from the study by two models, 2026-12-10)

## Subclaims
`q2 i?` Across the same simulation conditions, NOHARM root mean square errors for M2PL parameters were approximately half the size of those using MCMC, and MCMC with 3,000 examinees remained inferior to NOHARM with 1,000. [→ Bolt and & Lall 2003](#bolt-and-lall-2003)

## Evidence

### Bolt and & Lall 2003

Daniel M. Bolt and Venessa F. Lall (2003). Estimation of Compensatory and Noncompensatory Multidimensional Item Response Models Using Markov Chain Monte Carlo. Applied Psychological Measurement, 27(6), 395-414. https://doi.org/10.1177/0146621603258350

`q2 · i?` · `causal · r2`

Comparison of RMSEs from the simulation study, in which NOHARM fits a polynomial approximation of the multidimensional normal ogive model to item-pair frequencies; "the RMSEs for NOHARM appear to be approximately half the size of those using MCMC", and MCMC estimates with 3,000 examinees were still inferior to NOHARM with 1,000.

> "In general, the RMSEs for NOHARM appear to be approximately half the size of those using MCMC. Indeed, sample sizes of 3,000 in MCMC still appear to produce inferior estimates compared to NOHARM estimates with 1,000 examinees."

## Discussion


## Related Claims
- [Mcmc Recovers M2Pl Parameters Well](mcmc-recovers-m2pl-parameters-well.md)
