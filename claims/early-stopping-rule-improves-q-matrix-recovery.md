---
type: claim
title: An early stopping rule substantially improves small-sample Q-matrix recovery for the four- and five-attribute simulations
description: An early stopping rule substantially improves small-sample Q-matrix recovery for the four- and five-attribute simulations
id: early-stopping-rule-improves-q-matrix-recovery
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

# An early stopping rule substantially improves small-sample Q-matrix recovery for the four- and five-attribute simulations

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2012 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2015**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Stopping the algorithm when the reduction of the S-function value falls below a threshold improved recovery of the true matrices Q2 and Q3 at the smallest sample size studied. [→ Liu Jingchen 2012](#liu-jingchen-2012)

## Evidence

### Liu Jingchen 2012

Liu Jingchen, Xu Gongjun, and Ying Zhiliang. (2012). Data-Driven Learning of Q-Matrix. Applied Psychological Measurement, 36(7), 548-564. https://doi.org/10.1177/0146621612456591

`q2 · i?` · `design · r2`

Simulation reanalysis of the same data sets on which the unmodified algorithm performed worst at the smallest sample size; the modified algorithm stops when the reduction of the S-function value is below a threshold set as a percentage of the previous iteration's value, and Table 2 "shows much high frequency of recovering the true Q-matrix."

> "With this early stopping rule, the estimator for Q2 and Q3 can be improved substantially. The results based on the same samples as in Table 1 are shown in Table 2 which shows much high frequency of recovering the true Q-matrix."

## Discussion


## Related Claims
- [With dependent attributes, Q-matrix estimation accuracy improves with sample size and with attribute correlation, and SCAD is nearly perfect even at sample size 500](simulation-dependent-attributes-qmatrix-recovery.md) — related
- [Simulation shows the proposed estimator recovers the true Q-matrix 98 times out of 100 at sample size 500 and never misses it with larger samples](q-matrix-estimator-simulation-recovery.md) — related
- [Correlated attributes make the Q-matrix harder to estimate in simulation](attribute-correlation-hinders-q-matrix-estimation.md) — related
- [In exploratory simulations, truncated L1 estimation outperforms L1-regularized (Lasso) estimation in recovering the Q-matrix in most cases](tlp-outperforms-lasso-exploratory-q-matrix-recovery.md) — related
- [In DINA simulations with independent attributes, the L1 and SCAD regularized estimators recover the Q-matrix almost without error at sample size 4000, with SCAD outperforming L1](simulation-independent-attributes-qmatrix-recovery.md) — related
- [With partial Q-matrix information, items whose learned row requires more attributes are harder to estimate](partial-information-q-matrix-item-recovery.md) — related
