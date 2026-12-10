---
type: claim
title: L1-regularized DINA estimation of the Q-matrix for fraction subtraction data yields interpretable attributes, while SCAD estimates are less interpretable, attributed to DINA model lack of fit
description: L1-regularized DINA estimation of the Q-matrix for fraction subtraction data yields interpretable attributes, while SCAD estimates are less interpretable, attributed to DINA model lack of fit
id: fraction-subtraction-estimated-qmatrix-interpretation
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: mixed
newest_evidence: 2014
recheck_by: 2017
sources:
  - id: chen-et-al-2014
    resource: "https://doi.org/10.1080/01621459.2014.934827"
    title: "Yunxiao Chen, Jingchen Liu, Gongjun Xu, Zhiliang Ying. (2014). Statistical Analysis of Q-matrix Based Diagnostic Classification Models. J Am Stat Assoc. https://doi.org/10.1080/01621459.2014.934827"
    author: Yunxiao Chen, Jingchen Liu, Gongjun Xu, Zhiliang Ying
    q: 2
    i: "?"
    kind: theoretical
    rigour: 3
  - id: chen-et-al-2014-2
    resource: "https://doi.org/10.1080/01621459.2014.934827"
    title: "Yunxiao Chen, Jingchen Liu, Gongjun Xu, Zhiliang Ying. (2014). Statistical Analysis of Q-matrix Based Diagnostic Classification Models. J Am Stat Assoc. https://doi.org/10.1080/01621459.2014.934827"
    author: Yunxiao Chen, Jingchen Liu, Gongjun Xu, Zhiliang Ying
    q: 2
    i: "?"
    kind: theoretical
    rigour: 3
  - id: chen-et-al-2014-3
    resource: "https://doi.org/10.1080/01621459.2014.934827"
    title: "Yunxiao Chen, Jingchen Liu, Gongjun Xu, Zhiliang Ying. (2014). Statistical Analysis of Q-matrix Based Diagnostic Classification Models. J Am Stat Assoc. https://doi.org/10.1080/01621459.2014.934827"
    author: Yunxiao Chen, Jingchen Liu, Gongjun Xu, Zhiliang Ying
    q: 2
    i: "?"
    kind: theoretical
    rigour: 3
---

# L1-regularized DINA estimation of the Q-matrix for fraction subtraction data yields interpretable attributes, while SCAD estimates are less interpretable, attributed to DINA model lack of fit

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (3 entries) · theoretical `r3` · `q2`
> **Currency** · newest study 2014 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2017**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In the K = 3 solution, the three estimated attributes are interpretable as finding common denominator, writing integer as fraction, and subtraction of two fraction numbers when integers are involved. [→ Chen et al. 2014 (2)](#chen-et-al-2014-2)
`q2 i?` SCAD estimates are less interpretable than L1 estimates despite better simulation performance, which the authors attribute mostly to lack of fit of the DINA model. [→ Chen et al. 2014 (3)](#chen-et-al-2014-3)

## Evidence

### Chen et al. 2014

Yunxiao Chen, Jingchen Liu, Gongjun Xu, Zhiliang Ying. (2014). Statistical Analysis of Q-matrix Based Diagnostic Classification Models. J Am Stat Assoc. https://doi.org/10.1080/01621459.2014.934827

`q2 · i?` · `theoretical · r3`

Real-data application fitting the DINA model with an estimated rather than prespecified Q-matrix to '536 middle school students’ responses to 17 fraction subtraction problems', with binary correct or incorrect responses.

> "The data set contains 536 middle school students’ responses to 17 fraction subtraction problems. The responses are binary: correct or incorrect solution to the problem."

### Chen et al. 2014 (2)

Yunxiao Chen, Jingchen Liu, Gongjun Xu, Zhiliang Ying. (2014). Statistical Analysis of Q-matrix Based Diagnostic Classification Models. J Am Stat Assoc. https://doi.org/10.1080/01621459.2014.934827

`q2 · i?` · `theoretical · r3`

Validation of the estimated solution against knowledge of the cognitive processes of problem solving; the article reports the three attributes 'can be interpreted as “finding common denominator”, “writing integer as fraction”', with a third attribute for subtracting fractions when integers are involved.

> "Roughly speaking, the three attributes can be interpreted as “finding common denominator”, “writing integer as fraction”, and “subtraction of two fraction numbers when there are integers involved” respectively."

### Chen et al. 2014 (3)

Yunxiao Chen, Jingchen Liu, Gongjun Xu, Zhiliang Ying. (2014). Statistical Analysis of Q-matrix Based Diagnostic Classification Models. J Am Stat Assoc. https://doi.org/10.1080/01621459.2014.934827

`q2 · i?` · `theoretical · r3`

SCAD estimates for the same fraction subtraction data; the article reports they are 'not as interpretable as those by the L 1 penalty' and believes this is 'mostly due to the lack of fit of the DINA model'.

> "The estimates are not as interpretable as those by the L 1 penalty, although SCAD has better performance in the simulation study. We believe that this is mostly due to the lack of fit of the DINA model."

## Discussion


## Related Claims
- [In DINA simulations with independent attributes, the L1 and SCAD regularized estimators recover the Q-matrix almost without error at sample size 4000, with SCAD outperforming L1](simulation-independent-attributes-qmatrix-recovery.md) — related
- [On fraction-subtraction data from 536 middle-school students, bagging validates the prespecified Q-matrix, supports two attribute corrections, and improves BIC fit](fraction-subtraction-q-matrix-validation-bagging.md) — related
- [In exploratory simulations, truncated L1 estimation outperforms L1-regularized (Lasso) estimation in recovering the Q-matrix in most cases](tlp-outperforms-lasso-exploratory-q-matrix-recovery.md) — related
