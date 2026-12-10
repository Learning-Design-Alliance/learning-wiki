---
type: claim
title: The truncated L1-penalized likelihood estimator consistently recovers the Q-matrix with an exponential convergence rate
description: The truncated L1-penalized likelihood estimator consistently recovers the Q-matrix with an exponential convergence rate
id: tlp-q-matrix-estimator-consistency
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: weak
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

# The truncated L1-penalized likelihood estimator consistently recovers the Q-matrix with an exponential convergence rate

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · theoretical `r3` · `q2`
> **Currency** · newest study 2018 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2021**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Under the identifiability conditions and condition C3, the proposed truncated L1 estimation procedure is consistent for the Q-matrix, with exponential-order convergence. [→ Xu and & Shang 2018](#xu-and-shang-2018)

## Evidence

### Xu and & Shang 2018

Gongjun Xu and Zhuoran Shang. (2018). Identifying Latent Structures in Restricted Latent Class Models. Journal of the American Statistical Association. https://doi.org/10.1080/01621459.2017.1340889

`q2 · i?` · `theoretical · r3`

Asymptotic analysis in Section 4.1: under Theorem 1 conditions plus C3, the constrained truncated-L1 optimization yields a consistent Q-matrix estimator with convergence rate of "exponential order exp{−c1N + c2}", and the estimated parameters achieve the oracle limiting distribution.

> "Proposition 1 shows the consistency of the estimated Q matrix and the convergence rate is of exponential order exp{−c1N + c2}."

## Discussion


## Related Claims
- [When the joint strict identifiability conditions hold, finite-sample estimation error of the Q-matrix and model parameters is exponentially bounded in the sample size](finite-sample-exponential-error-bound.md) — possibly the same claim (merge candidate)
- [Under conditions C1 and C2, the Q-matrix of restricted latent class models is identifiable from response data](q-matrix-identifiable-under-c1-c2.md) — related
- [With more latent attributes (K = 4, 5), item- and entry-level Q-matrix recovery remains accurate, and TLP still outperforms Lasso](q-matrix-recovery-accuracy-k4-k5.md) — related
- [In DINA simulations with independent attributes, the L1 and SCAD regularized estimators recover the Q-matrix almost without error at sample size 4000, with SCAD outperforming L1](simulation-independent-attributes-qmatrix-recovery.md) — related
- [In exploratory simulations, truncated L1 estimation outperforms L1-regularized (Lasso) estimation in recovering the Q-matrix in most cases](tlp-outperforms-lasso-exploratory-q-matrix-recovery.md) — related
- [Simulation shows the proposed estimator recovers the true Q-matrix 98 times out of 100 at sample size 500 and never misses it with larger samples](q-matrix-estimator-simulation-recovery.md) — related
