---
type: claim
title: BKT and logistic models are special cases or close approximations of the LogisticHMM model
description: BKT and logistic models are special cases or close approximations of the LogisticHMM model
id: bkt-logistic-special-cases-logistichmm
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: weak
newest_evidence: 2017
recheck_by: 2020
sources:
  - id: pelánek-2017
    resource: "https://doi.org/10.1007/978-3-319-93843-1_33"
    title: "Radek Pelánek. (2017). Conceptual Issues in Mastery Criteria: Differentiating Uncertainty and Degrees of Knowledge. https://doi.org/10.1007/978-3-319-93843-1_33"
    author: Radek Pelánek
    q: 1
    i: "?"
    kind: theoretical
    rigour: 3
---

# BKT and logistic models are special cases or close approximations of the LogisticHMM model

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · theoretical `r3` · `q1`
> **Currency** · newest study 2017 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2020**: tool and model accuracy changes quickly

## Subclaims
`q1 i?` Setting n = 2 in the LogisticHMM emission equation recovers BKT guess and slip parameters via a logit transformation, and logistic models with continuous skill are approximated by discrete skill with large n. [→ Pelánek 2017](#pelanek-2017)

## Evidence

### Pelánek 2017

Radek Pelánek. (2017). Conceptual Issues in Mastery Criteria: Differentiating Uncertainty and Degrees of Knowledge. https://doi.org/10.1007/978-3-319-93843-1_33

`q1 · i?` · `theoretical · r3`

Analytical derivation in Section 2.2: substituting n = 2 into the emission equation expresses BKT guess and slip through a and b, giving 'Pg = σ(−ab)'; logistic models with continuous skill are approximated by the discretized model with large n.

> "By substituing n = 2 and i = 0,i = 1 into equation 1 we get: Pg = σ(−ab); (1 −Ps) = σ(a(1 −b))."

## Discussion


## Related Claims
- [BKT applied to multi-degree knowledge data yields high guess and slip parameters and premature mastery declarations at the 0.95 threshold](bkt-premature-mastery-binary-assumption.md) — related
- [The Dirichlet Priors and baseline BKT fitting approaches produce theoretically degenerate models for approximately three-quarters of skills](dirichlet-priors-baseline-bkt-theoretically-degenerate.md) — related
- [The contextual guess and slip method is as identifiable as the Dirichlet Priors method](contextual-method-identifiability.md) — related
- [The contextual guess and slip model shows substantially less empirical degeneracy than baseline, Dirichlet Priors, and bounded models](contextual-guess-slip-less-degenerate.md) — related
- [The Dirichlet Priors and baseline BKT models fail the second empirical degeneracy test for 23% of skills, versus 5% for the bounded approach](dirichlet-baseline-fail-empirical-degeneracy-test2.md) — related
- [Dirichlet-prior-biased models yield more plausible estimates of student learning that track background knowledge](dirichlet-priors-plausible-learning-estimates.md) — related
