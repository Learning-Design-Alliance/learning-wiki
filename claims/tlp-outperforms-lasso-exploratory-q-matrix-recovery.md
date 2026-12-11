---
type: claim
title: In exploratory simulations, truncated L1 estimation outperforms L1-regularized (Lasso) estimation in recovering the Q-matrix in most cases
description: In exploratory simulations, truncated L1 estimation outperforms L1-regularized (Lasso) estimation in recovering the Q-matrix in most cases
id: tlp-outperforms-lasso-exploratory-q-matrix-recovery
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

# In exploratory simulations, truncated L1 estimation outperforms L1-regularized (Lasso) estimation in recovering the Q-matrix in most cases

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · theoretical `r3` · `q2`
> **Currency** · newest study 2018 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2021**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In exploratory estimation of the whole Q-matrix, the truncated L1 method outperforms L1-regularized estimation in most simulated conditions, with both improving as sample size grows and attribute correlation falls. [→ Xu and & Shang 2018](#xu-and-shang-2018)

## Evidence

### Xu and & Shang 2018

Gongjun Xu and Zhuoran Shang. (2018). Identifying Latent Structures in Restricted Latent Class Models. Journal of the American Statistical Association. https://doi.org/10.1080/01621459.2017.1340889

`q2 · i?` · `theoretical · r3`

Simulation study in Section 5.1 (K = 3, J = 20, N = 500–2000, ρ = 0–0.25, 500 replications under DINA and saturated LCDM): "the proposed truncated L1 method outperforms the L1 regularized estimation in most cases".

> "Table 1 shows that the proposed truncated L1 method outperforms the L1 regularized estimation in most cases. Both methods perform better when sample size increases and attributes are less correlated."

## Discussion


## Related Claims
- [Tlp Q Matrix Estimator Consistency](tlp-q-matrix-estimator-consistency.md)
- [Correlated attributes make the Q-matrix harder to estimate in simulation](attribute-correlation-hinders-q-matrix-estimation.md) — related
- [An early stopping rule substantially improves small-sample Q-matrix recovery for the four- and five-attribute simulations](early-stopping-rule-improves-q-matrix-recovery.md) — related
- [L1-regularized DINA estimation of the Q-matrix for fraction subtraction data yields interpretable attributes, while SCAD estimates are less interpretable, attributed to DINA model lack of fit](fraction-subtraction-estimated-qmatrix-interpretation.md) — related
- [With more latent attributes (K = 4, 5), item- and entry-level Q-matrix recovery remains accurate, and TLP still outperforms Lasso](q-matrix-recovery-accuracy-k4-k5.md) — a narrower finding that bears on this claim
- [With dependent attributes, Q-matrix estimation accuracy improves with sample size and with attribute correlation, and SCAD is nearly perfect even at sample size 500](simulation-dependent-attributes-qmatrix-recovery.md) — related
- [In DINA simulations with independent attributes, the L1 and SCAD regularized estimators recover the Q-matrix almost without error at sample size 4000, with SCAD outperforming L1](simulation-independent-attributes-qmatrix-recovery.md) — related
- [With a provisional Q-matrix, the stepwise estimation method outperforms the GMDI method across all simulated conditions](stepwise-estimation-outperforms-gmdi-provisional-q.md) — related
- [In simulation, the CMSE recovers the generating model at better-than-chance levels, with accuracies ranging from .72 to .95](cmse-simulation-recovers-generating-model.md) — related
