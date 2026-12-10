---
type: claim
title: With dependent attributes, Q-matrix estimation accuracy improves with sample size and with attribute correlation, and SCAD is nearly perfect even at sample size 500
description: With dependent attributes, Q-matrix estimation accuracy improves with sample size and with attribute correlation, and SCAD is nearly perfect even at sample size 500
id: simulation-dependent-attributes-qmatrix-recovery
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
---

# With dependent attributes, Q-matrix estimation accuracy improves with sample size and with attribute correlation, and SCAD is nearly perfect even at sample size 500

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · theoretical `r3` · `q1`
> **Currency** · newest study 2014 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2017**: tool and model accuracy changes quickly

## Subclaims
`q1 i?` With dependent attributes, estimation accuracy improves as sample size increases and as the attribute correlation ρ increases. [→ Chen et al. 2014](#chen-et-al-2014)
`q1 i?` Under the SCAD penalty, the estimator has a very high probability of estimating all Q-matrix entries correctly even at sample size 500. [→ Chen et al. 2014 (2)](#chen-et-al-2014-2)

## Evidence

### Chen et al. 2014

Yunxiao Chen, Jingchen Liu, Gongjun Xu, Zhiliang Ying. (2014). Statistical Analysis of Q-matrix Based Diagnostic Classification Models. J Am Stat Assoc. https://doi.org/10.1080/01621459.2014.934827

`q1 · i?` · `theoretical · r3`

Simulation with dependent attributes under the DINA model; the article reports estimation accuracy 'is improved when the sample size increases' and that the algorithm 'performs better when ρ increases'.

> "Based on Table 7 , the estimation accuracy is improved when the sample size increases. We also observe that the proposed algorithm performs better when ρ increases."

### Chen et al. 2014 (2)

Yunxiao Chen, Jingchen Liu, Gongjun Xu, Zhiliang Ying. (2014). Statistical Analysis of Q-matrix Based Diagnostic Classification Models. J Am Stat Assoc. https://doi.org/10.1080/01621459.2014.934827

`q1 · i?` · `theoretical · r3`

SCAD results under the same dependent-attribute simulation setting; the article reports that 'When the sample size is as small as 500, it has a very high probability estimating all the entries of the Q -matrix correctly'.

> "When the sample size is as small as 500, it has a very high probability estimating all the entries of the Q -matrix correctly."

## Discussion


## Related Claims
- [Correlated attributes make the Q-matrix harder to estimate in simulation](attribute-correlation-hinders-q-matrix-estimation.md) — reports the opposite
- [An early stopping rule substantially improves small-sample Q-matrix recovery for the four- and five-attribute simulations](early-stopping-rule-improves-q-matrix-recovery.md) — related
- [Monte Carlo evidence supports parameter recovery accuracy for the Bayesian DINA Q-matrix estimation algorithm](monte-carlo-evidence-dina-q-parameter-recovery.md) — related
- [Simulation shows the proposed estimator recovers the true Q-matrix 98 times out of 100 at sample size 500 and never misses it with larger samples](q-matrix-estimator-simulation-recovery.md) — related
- [In DINA simulations with independent attributes, the L1 and SCAD regularized estimators recover the Q-matrix almost without error at sample size 4000, with SCAD outperforming L1](simulation-independent-attributes-qmatrix-recovery.md) — related
- [In exploratory simulations, truncated L1 estimation outperforms L1-regularized (Lasso) estimation in recovering the Q-matrix in most cases](tlp-outperforms-lasso-exploratory-q-matrix-recovery.md) — related
