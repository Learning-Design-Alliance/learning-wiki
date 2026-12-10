---
type: claim
title: With more latent attributes (K = 4, 5), item- and entry-level Q-matrix recovery remains accurate, and TLP still outperforms Lasso
description: With more latent attributes (K = 4, 5), item- and entry-level Q-matrix recovery remains accurate, and TLP still outperforms Lasso
id: q-matrix-recovery-accuracy-k4-k5
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2018
recheck_by: 2021
sources:
  - id: xu-and-shang-2018
    resource: "https://doi.org/10.1080/01621459.2017.1340889"
    title: "Gongjun Xu and Zhuoran Shang. (2018). Identifying Latent Structures in Restricted Latent Class Models. Journal of the American Statistical Association. https://doi.org/10.1080/01621459.2017.1340889"
    author: Gongjun Xu and Zhuoran Shang
    q: 2
    i: "?"
    kind: theoretical
    rigour: 3
---

# With more latent attributes (K = 4, 5), item- and entry-level Q-matrix recovery remains accurate, and TLP still outperforms Lasso

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · theoretical `r3` · `q2`
> **Currency** · newest study 2018 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2021**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` For K = 4 and K = 5, item-level and entry-level estimation remains accurate at larger sample sizes, with more than 98% of item Q-vectors correctly estimated when N = 2000, and TLP outperforming Lasso. [→ Xu and & Shang 2018](#xu-and-shang-2018)

## Evidence

### Xu and & Shang 2018

Gongjun Xu and Zhuoran Shang. (2018). Identifying Latent Structures in Restricted Latent Class Models. Journal of the American Statistical Association. https://doi.org/10.1080/01621459.2017.1340889

`q2 · i?` · `theoretical · r3`

Simulation extension to K = 4 and K = 5 (uncorrelated attributes, N = 1000 and 2000, 500 replications): "more than 98% of the item Q-vectors and almost all entries correctly estimated when N = 2000", and "the TLP outperforms the Lasso method".

> "However, the item-level (“Item”) and entry-level (“TPR” and “FPR”) estimation results are quite accurate with more than 98% of the item Q-vectors and almost all entries correctly estimated when N = 2000. Overall, the TLP outperforms the Lasso method."

## Discussion


## Related Claims
- [With partial Q-matrix information, items whose learned row requires more attributes are harder to estimate](partial-information-q-matrix-item-recovery.md) — related
- [In exploratory simulations, truncated L1 estimation outperforms L1-regularized (Lasso) estimation in recovering the Q-matrix in most cases](tlp-outperforms-lasso-exploratory-q-matrix-recovery.md) — a broader claim this one bears on
- [In DINA simulations with independent attributes, the L1 and SCAD regularized estimators recover the Q-matrix almost without error at sample size 4000, with SCAD outperforming L1](simulation-independent-attributes-qmatrix-recovery.md) — related
- [The truncated L1-penalized likelihood estimator consistently recovers the Q-matrix with an exponential convergence rate](tlp-q-matrix-estimator-consistency.md) — related
