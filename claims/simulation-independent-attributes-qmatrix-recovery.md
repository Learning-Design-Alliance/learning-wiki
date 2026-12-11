---
type: claim
title: In DINA simulations with independent attributes, the L1 and SCAD regularized estimators recover the Q-matrix almost without error at sample size 4000, with SCAD outperforming L1
description: In DINA simulations with independent attributes, the L1 and SCAD regularized estimators recover the Q-matrix almost without error at sample size 4000, with SCAD outperforming L1
id: simulation-independent-attributes-qmatrix-recovery
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2014
recheck_by: 2017
sources:
  - id: chen-et-al-2014
    resource: "https://doi.org/10.1080/01621459.2014.934827"
    title: "Yunxiao Chen, Jingchen Liu, Gongjun Xu, Zhiliang Ying. (2014). Statistical Analysis of Q-matrix Based Diagnostic Classification Models. J Am Stat Assoc. https://doi.org/10.1080/01621459.2014.934827"
    author: Yunxiao Chen, Jingchen Liu, Gongjun Xu, Zhiliang Ying
    q: 1
    i: "?"
    kind: theoretical
    rigour: 3
  - id: chen-et-al-2014-2
    resource: "https://doi.org/10.1080/01621459.2014.934827"
    title: "Yunxiao Chen, Jingchen Liu, Gongjun Xu, Zhiliang Ying. (2014). Statistical Analysis of Q-matrix Based Diagnostic Classification Models. J Am Stat Assoc. https://doi.org/10.1080/01621459.2014.934827"
    author: Yunxiao Chen, Jingchen Liu, Gongjun Xu, Zhiliang Ying
    q: 1
    i: "?"
    kind: theoretical
    rigour: 3
  - id: chen-et-al-2014-3
    resource: "https://doi.org/10.1080/01621459.2014.934827"
    title: "Yunxiao Chen, Jingchen Liu, Gongjun Xu, Zhiliang Ying. (2014). Statistical Analysis of Q-matrix Based Diagnostic Classification Models. J Am Stat Assoc. https://doi.org/10.1080/01621459.2014.934827"
    author: Yunxiao Chen, Jingchen Liu, Gongjun Xu, Zhiliang Ying
    q: 1
    i: "?"
    kind: theoretical
    rigour: 3
---

# In DINA simulations with independent attributes, the L1 and SCAD regularized estimators recover the Q-matrix almost without error at sample size 4000, with SCAD outperforming L1

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (3 entries) · theoretical `r3` · `q1`
> **Currency** · newest study 2014 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2017**: tool and model accuracy changes quickly

## Subclaims
`q1 i?` With independent attributes, the L1 regularized estimator estimates the Q-matrix almost without error when the sample size reaches 4000, for both K = 3 and K = 4. [→ Chen et al. 2014](#chen-et-al-2014)
`q1 i?` The SCAD estimator performs better than the L1 regularized estimator in these simulations. [→ Chen et al. 2014 (2)](#chen-et-al-2014-2)
`q1 i?` Rows requiring three or four attributes are much more difficult to estimate than other rows. [→ Chen et al. 2014 (3)](#chen-et-al-2014-3)

## Evidence

### Chen et al. 2014

Yunxiao Chen, Jingchen Liu, Gongjun Xu, Zhiliang Ying. (2014). Statistical Analysis of Q-matrix Based Diagnostic Classification Models. J Am Stat Assoc. https://doi.org/10.1080/01621459.2014.934827

`q1 · i?` · `theoretical · r3`

Simulation study under the DINA model with independent attributes; the article reports the L1 estimator recovers the Q-matrix 'almost without error when the sample size is as large as 4000' for both K = 3 and 4.

> "According to Table 1 , for both K = 3 and 4, our method estimates the Q -matrix almost without error when the sample size is as large as 4000."

### Chen et al. 2014 (2)

Yunxiao Chen, Jingchen Liu, Gongjun Xu, Zhiliang Ying. (2014). Statistical Analysis of Q-matrix Based Diagnostic Classification Models. J Am Stat Assoc. https://doi.org/10.1080/01621459.2014.934827

`q1 · i?` · `theoretical · r3`

Numerical comparison of the two penalties under the same simulation settings; the article states 'The SCAD estimator performs better than the L 1 regularized estimator' upon comparing Tables 1 and 4.

> "The SCAD estimator performs better than the L 1 regularized estimator upon comparing Table 1 and Table 4 ."

### Chen et al. 2014 (3)

Yunxiao Chen, Jingchen Liu, Gongjun Xu, Zhiliang Ying. (2014). Statistical Analysis of Q-matrix Based Diagnostic Classification Models. J Am Stat Assoc. https://doi.org/10.1080/01621459.2014.934827

`q1 · i?` · `theoretical · r3`

Inspection of simulation misses; rows requiring 'three attributes or four attributes' 'are much more difficult to estimate than others', and most misspecifications occurred in those submatrices.

> "We empirically found that the row vectors of Q 1 and Q 2 that require three attributes or four attributes (rows 15 to 18 in Q 1 and rows 16 to 18 in Q 2 ) are much more difficult to estimate than others."

## Discussion


## Related Claims
- [An early stopping rule substantially improves small-sample Q-matrix recovery for the four- and five-attribute simulations](early-stopping-rule-improves-q-matrix-recovery.md) — related
- [L1-regularized DINA estimation of the Q-matrix for fraction subtraction data yields interpretable attributes, while SCAD estimates are less interpretable, attributed to DINA model lack of fit](fraction-subtraction-estimated-qmatrix-interpretation.md) — related
- [With partial Q-matrix information, items whose learned row requires more attributes are harder to estimate](partial-information-q-matrix-item-recovery.md) — related
- [Simulation shows the proposed estimator recovers the true Q-matrix 98 times out of 100 at sample size 500 and never misses it with larger samples](q-matrix-estimator-simulation-recovery.md) — related
- [With more latent attributes (K = 4, 5), item- and entry-level Q-matrix recovery remains accurate, and TLP still outperforms Lasso](q-matrix-recovery-accuracy-k4-k5.md) — related
- [With dependent attributes, Q-matrix estimation accuracy improves with sample size and with attribute correlation, and SCAD is nearly perfect even at sample size 500](simulation-dependent-attributes-qmatrix-recovery.md) — related
- [In exploratory simulations, truncated L1 estimation outperforms L1-regularized (Lasso) estimation in recovering the Q-matrix in most cases](tlp-outperforms-lasso-exploratory-q-matrix-recovery.md) — related
- [The truncated L1-penalized likelihood estimator consistently recovers the Q-matrix with an exponential convergence rate](tlp-q-matrix-estimator-consistency.md) — related
- [In simulation, the CMSE recovers the generating model at better-than-chance levels, with accuracies ranging from .72 to .95](cmse-simulation-recovers-generating-model.md) — related
