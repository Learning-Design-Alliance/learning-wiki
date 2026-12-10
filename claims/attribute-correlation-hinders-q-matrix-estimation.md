---
type: claim
title: Correlated attributes make the Q-matrix harder to estimate in simulation
description: Correlated attributes make the Q-matrix harder to estimate in simulation
id: attribute-correlation-hinders-q-matrix-estimation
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

# Correlated attributes make the Q-matrix harder to estimate in simulation

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2012 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2015**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` As the correlation among attributes increases, recovery of the true Q-matrix becomes more difficult because attribute profiles are unevenly represented in the sample. [→ Liu Jingchen 2012](#liu-jingchen-2012)

## Evidence

### Liu Jingchen 2012

Liu Jingchen, Xu Gongjun, and Ying Zhiliang. (2012). Data-Driven Learning of Q-Matrix. Applied Psychological Measurement, 36(7), 548-564. https://doi.org/10.1177/0146621612456591

`q2 · i?` · `design · r2`

Simulation adopting a setting with correlated, unequally prevalent attributes generated through a multivariate probit model; recovery of the true matrix declined as the common attribute correlation increased, which the article attributes to uneven sampling over attribute profiles and a smaller "effective sample size."

> "The more correlated the attributes are, the more difficult it is to estimate a Q-matrix. This is mostly because the samples are unevenly distributed over the 2K possible attribute profiles, and thus, the "effective sample size" becomes smaller."

## Discussion


## Related Claims
- [With dependent attributes, Q-matrix estimation accuracy improves with sample size and with attribute correlation, and SCAD is nearly perfect even at sample size 500](simulation-dependent-attributes-qmatrix-recovery.md) — reports the opposite
- [In exploratory simulations, truncated L1 estimation outperforms L1-regularized (Lasso) estimation in recovering the Q-matrix in most cases](tlp-outperforms-lasso-exploratory-q-matrix-recovery.md) — related
- [An early stopping rule substantially improves small-sample Q-matrix recovery for the four- and five-attribute simulations](early-stopping-rule-improves-q-matrix-recovery.md) — related
- [With partial Q-matrix information, items whose learned row requires more attributes are harder to estimate](partial-information-q-matrix-item-recovery.md) — related
