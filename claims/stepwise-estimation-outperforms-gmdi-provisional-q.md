---
type: claim
title: With a provisional Q-matrix, the stepwise estimation method outperforms the GMDI method across all simulated conditions
description: With a provisional Q-matrix, the stepwise estimation method outperforms the GMDI method across all simulated conditions
id: stepwise-estimation-outperforms-gmdi-provisional-q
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

# With a provisional Q-matrix, the stepwise estimation method outperforms the GMDI method across all simulated conditions

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · theoretical `r3` · `q2`
> **Currency** · newest study 2018 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2021**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` When a provisional Q-matrix is misspecified, the proposed stepwise method outperforms GMDI in all simulated conditions, with its true positive rate tending to 1 as sample size increases while GMDI's does not. [→ Xu and & Shang 2018](#xu-and-shang-2018)

## Evidence

### Xu and & Shang 2018

Gongjun Xu and Zhuoran Shang. (2018). Identifying Latent Structures in Restricted Latent Class Models. Journal of the American Statistical Association. https://doi.org/10.1080/01621459.2017.1340889

`q2 · i?` · `theoretical · r3`

Simulation in Section 5.2 with a provisional Q-matrix misspecified at 10% (and 20%) of items, K = 3, N = 500–2000, compared with the GMDI method: "the proposed method outperforms the GMDI method for all simulation conditions".

> "The results show that the proposed method outperforms the GMDI method for all simulation conditions. The TPR of proposed method tends to 1 as sample size increases while such trend is not significant for the GMDI."

## Discussion


## Related Claims
- [Fraction Subtraction Q Matrix Validation Bagging](fraction-subtraction-q-matrix-validation-bagging.md)
- [A discrimination index can empirically validate Q-matrix specifications by identifying and replacing misspecified entries in the Q-matrix](discrimination-index-identifies-replaces-misspecified-q-matrix-entries.md) — related
- [In exploratory simulations, truncated L1 estimation outperforms L1-regularized (Lasso) estimation in recovering the Q-matrix in most cases](tlp-outperforms-lasso-exploratory-q-matrix-recovery.md) — related
