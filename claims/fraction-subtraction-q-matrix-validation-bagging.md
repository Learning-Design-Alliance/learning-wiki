---
type: claim
title: On fraction-subtraction data from 536 middle-school students, bagging validates the prespecified Q-matrix, supports two attribute corrections, and improves BIC fit
description: On fraction-subtraction data from 536 middle-school students, bagging validates the prespecified Q-matrix, supports two attribute corrections, and improves BIC fit
id: fraction-subtraction-q-matrix-validation-bagging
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
  - id: xu-and-shang-2018-2
    resource: "https://doi.org/10.1080/01621459.2017.1340889"
    title: "Gongjun Xu and Zhuoran Shang. (2018). Identifying Latent Structures in Restricted Latent Class Models. Journal of the American Statistical Association. https://doi.org/10.1080/01621459.2017.1340889"
    author: Gongjun Xu and Zhuoran Shang
    q: 2
    i: "?"
    kind: theoretical
    rigour: 3
---

# On fraction-subtraction data from 536 middle-school students, bagging validates the prespecified Q-matrix, supports two attribute corrections, and improves BIC fit

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · theoretical `r3` · `q2`
> **Currency** · newest study 2018 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2021**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` For the eight-attribute Q-matrix, bootstrap bagging indicates none of the four stepwise-detected entries should be changed, confirming the original Q-matrix. [→ Xu and & Shang 2018](#xu-and-shang-2018)
`q2 i?` Both the sequentially updated and exploratory Q-matrices achieve lower BIC than the initial prespecified Q-matrix. [→ Xu and & Shang 2018 (2)](#xu-and-shang-2018-2)

## Evidence

### Xu and & Shang 2018

Gongjun Xu and Zhuoran Shang. (2018). Identifying Latent Structures in Restricted Latent Class Models. Journal of the American Statistical Association. https://doi.org/10.1080/01621459.2017.1340889

`q2 · i?` · `theoretical · r3`

Stepwise estimation on 17 fraction-subtraction items (536 middle-school students, eight attributes from de la Torre and Douglas 2004) flagged four entries; after bootstrap bagging none were changed, and "The result confirms the validity of the original Q-matrix in de la Torre and Douglas (2004)".

> "The aggregated estimation, shown in Table 5,suggestsnoneofthefourdetectedentries should be changed. The result confirms the validity of the original Q-matrix in de la Torre and Douglas (2004)."

### Xu and & Shang 2018 (2)

Gongjun Xu and Zhuoran Shang. (2018). Identifying Latent Structures in Restricted Latent Class Models. Journal of the American Statistical Association. https://doi.org/10.1080/01621459.2017.1340889

`q2 · i?` · `theoretical · r3`

BIC comparison across three K = 3 Q-matrices: prespecified 7846, sequentially updated 7837, exploratory 7793 — "both proposed methods give better goodness of fit than the initial Q-matrix".

> "theBICoftheQ-matrix in Chen et al. (2015)is7846,theBICofthesequentialupdated one is 7837, and the exploratory one is 7793, which shows that both proposed methods give better goodness of fit than the initial Q-matrix."

## Discussion


## Related Claims
- [Stepwise Estimation Outperforms Gmdi Provisional Q](stepwise-estimation-outperforms-gmdi-provisional-q.md)
- [L1-regularized DINA estimation of the Q-matrix for fraction subtraction data yields interpretable attributes, while SCAD estimates are less interpretable, attributed to DINA model lack of fit](fraction-subtraction-estimated-qmatrix-interpretation.md) — related
