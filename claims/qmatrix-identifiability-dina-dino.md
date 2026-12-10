---
type: claim
title: The Q-matrix is identifiable under the DINA and DINO diagnostic classification models under stated completeness, discrimination, and items-per-attribute conditions
description: The Q-matrix is identifiable under the DINA and DINO diagnostic classification models under stated completeness, discrimination, and items-per-attribute conditions
id: qmatrix-identifiability-dina-dino
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: weak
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
---

# The Q-matrix is identifiable under the DINA and DINO diagnostic classification models under stated completeness, discrimination, and items-per-attribute conditions

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · theoretical `r3` · `q2`
> **Currency** · newest study 2014 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2017**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Under the DINA and DINO models with slipping, guessing, and attribute population parameters all unknown, Conditions A1, A2, A5, and A6 guarantee identifiability of the Q-matrix. [→ Chen et al. 2014](#chen-et-al-2014)
`q2 i?` For the DINO model with known slipping parameters, Conditions A1, A2, and A3 suffice for Q-matrix identifiability, and Condition A4 is necessary and sufficient for identifying the guessing parameters and the attribute population. [→ Chen et al. 2014 (2)](#chen-et-al-2014-2)

## Evidence

### Chen et al. 2014

Yunxiao Chen, Jingchen Liu, Gongjun Xu, Zhiliang Ying. (2014). Statistical Analysis of Q-matrix Based Diagnostic Classification Models. J Am Stat Assoc. https://doi.org/10.1080/01621459.2014.934827

`q2 · i?` · `theoretical · r3`

Analytical identifiability theory proved in Section 2.3; under the stated conditions the article shows 'then Q is identifiable', extending earlier DINA results to the case where slipping, guessing, and population parameters are all unknown.

> "Under the DINA and DINO models with ( s, g, p ) unknown, if Conditions A1, 2, 5, and 6 hold, then Q is identifiable"

### Chen et al. 2014 (2)

Yunxiao Chen, Jingchen Liu, Gongjun Xu, Zhiliang Ying. (2014). Statistical Analysis of Q-matrix Based Diagnostic Classification Models. J Am Stat Assoc. https://doi.org/10.1080/01621459.2014.934827

`q2 · i?` · `theoretical · r3`

Theoretical result for the DINO model with known slipping parameters; the article states the 'Q-matrix is identifiable' under Conditions A1 through A3, with Condition A4 necessary and sufficient for the guessing parameters and attribute population.

> "For the DINO model with known slipping parameters, under Conditions A1, A2, and A3, the Q-matrix is identifiable; the guessing parameters g j and the attribute population p are identifiable if and only if Condition A4 holds"

## Discussion


## Related Claims
- [Under the DINA model, Q-matrix completeness, distinctness, and at least three 1s per column are necessary and sufficient for strict joint identifiability of the Q-matrix and model parameters](dina-strict-identifiability-abc-conditions.md) — related
- [When the joint strict identifiability conditions hold, finite-sample estimation error of the Q-matrix and model parameters is exponentially bounded in the sample size](finite-sample-exponential-error-bound.md) — related
- [Under general RLCMs, two nonoverlapping generically complete submatrices plus an extra 1 per column suffice for generic identifiability, and generic completeness of Q is necessary](general-rlcm-generic-completeness-conditions.md) — related
- [Q-matrix identifiability weakens without a complete matrix or known guessing parameters, and some Q-matrices cannot be distinguished from alternatives](q-matrix-identifiability-weaker-conditions.md) — related
- [Under conditions C1 and C2, the Q-matrix of restricted latent class models is identifiable from response data](q-matrix-identifiable-under-c1-c2.md) — related
- [DINO fitting with an estimated Q-matrix to NESARC social anxiety disorder items recovers a three-attribute structure corresponding to public performance, close scrutiny, and interaction factors](social-anxiety-dino-estimated-qmatrix-structure.md) — related
- [The identifiability of guessing parameters in latent trait models is raised and discussed as an open question.](guessing-parameter-identifiability-question.md) — related
