---
type: claim
title: Simulation shows the proposed estimator recovers the true Q-matrix 98 times out of 100 at sample size 500 and never misses it with larger samples
description: Simulation shows the proposed estimator recovers the true Q-matrix 98 times out of 100 at sample size 500 and never misses it with larger samples
id: q-matrix-estimator-simulation-recovery
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2012
recheck_by: 2015
sources:
  - id: liu-jingchen-2012
    resource: "https://doi.org/10.1177/0146621612456591"
    title: "Liu Jingchen, Xu Gongjun, and Ying Zhiliang. (2012). Data-Driven Learning of Q-Matrix. Applied Psychological Measurement, 36(7), 548-564. https://doi.org/10.1177/0146621612456591"
    author: Liu Jingchen, Xu Gongjun, and Ying Zhiliang
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Simulation shows the proposed estimator recovers the true Q-matrix 98 times out of 100 at sample size 500 and never misses it with larger samples

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2012 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2015**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Under the DINA model, the estimator recovered the true Q-matrix 98 times out of 100 simulations at sample size 500 and never missed it at larger sample sizes. [→ Liu Jingchen 2012](#liu-jingchen-2012)

## Evidence

### Liu Jingchen 2012

Liu Jingchen, Xu Gongjun, and Ying Zhiliang. (2012). Data-Driven Learning of Q-Matrix. Applied Psychological Measurement, 36(7), 548-564. https://doi.org/10.1177/0146621612456591

`q2 · i?` · `design · r2`

Simulation study generating DINA-model response data and comparing the estimated with the true Q-matrix, with 100 data sets per sample-size condition and a starting matrix deliberately misspecified relative to the true one. The article reports that "Q̂ recovers the true Q-matrix 98 times when the sample size is 500" and that for larger samples the estimate "never misses the true Q-matrix."

> "Based on 100 independent simulations, Q̂ recovers the true Q-matrix 98 times when the sample size is 500. For larger samples, the estimate Q̂ never misses the true Q-matrix."

## Discussion


## Related Claims
- [An early stopping rule substantially improves small-sample Q-matrix recovery for the four- and five-attribute simulations](early-stopping-rule-improves-q-matrix-recovery.md) — related
- [In DINA simulations with independent attributes, the L1 and SCAD regularized estimators recover the Q-matrix almost without error at sample size 4000, with SCAD outperforming L1](simulation-independent-attributes-qmatrix-recovery.md) — related
- [With dependent attributes, Q-matrix estimation accuracy improves with sample size and with attribute correlation, and SCAD is nearly perfect even at sample size 500](simulation-dependent-attributes-qmatrix-recovery.md) — related
- [The truncated L1-penalized likelihood estimator consistently recovers the Q-matrix with an exponential convergence rate](tlp-q-matrix-estimator-consistency.md) — related
