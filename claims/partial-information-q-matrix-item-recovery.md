---
type: claim
title: With partial Q-matrix information, items whose learned row requires more attributes are harder to estimate
description: With partial Q-matrix information, items whose learned row requires more attributes are harder to estimate
id: partial-information-q-matrix-item-recovery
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

# With partial Q-matrix information, items whose learned row requires more attributes are harder to estimate

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2012 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2015**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` When the attribute requirements of all but one item are known, recovery of the unknown row becomes more difficult the more attributes that row contains. [→ Liu Jingchen 2012](#liu-jingchen-2012)

## Evidence

### Liu Jingchen 2012

Liu Jingchen, Xu Gongjun, and Ying Zhiliang. (2012). Data-Driven Learning of Q-Matrix. Applied Psychological Measurement, 36(7), 548-564. https://doi.org/10.1177/0146621612456591

`q2 · i?` · `design · r2`

Simulation in which the attribute requirements of all but one item are known and the remaining row is learned by minimizing the S-function over that row only; across attribute dimensions and sample sizes, the article's empirical finding is that the more "1"s VJ contains, the more difficult it is to estimate VJ.

> "One empirical finding is that the more "1"s VJ contains, the more difficult it is to estimate VJ."

## Discussion


## Related Claims
- [An early stopping rule substantially improves small-sample Q-matrix recovery for the four- and five-attribute simulations](early-stopping-rule-improves-q-matrix-recovery.md) — related
- [Correlated attributes make the Q-matrix harder to estimate in simulation](attribute-correlation-hinders-q-matrix-estimation.md) — related
- [In DINA simulations with independent attributes, the L1 and SCAD regularized estimators recover the Q-matrix almost without error at sample size 4000, with SCAD outperforming L1](simulation-independent-attributes-qmatrix-recovery.md) — related
- [With more latent attributes (K = 4, 5), item- and entry-level Q-matrix recovery remains accurate, and TLP still outperforms Lasso](q-matrix-recovery-accuracy-k4-k5.md) — related
- [Q-matrix identifiability weakens without a complete matrix or known guessing parameters, and some Q-matrices cannot be distinguished from alternatives](q-matrix-identifiability-weaker-conditions.md) — related
- [Under general RLCMs, each attribute being required by at least three items is necessary for generic identifiability of the Q-matrix and model parameters](general-rlcm-repetition-necessary-generic.md) — related
