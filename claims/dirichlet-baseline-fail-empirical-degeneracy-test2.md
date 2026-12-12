---
type: claim
title: "The Dirichlet Priors and baseline BKT models fail the second empirical degeneracy test for 23% of skills, versus 5% for the bounded approach"
description: "The Dirichlet Priors and baseline BKT models fail the second empirical degeneracy test for 23% of skills, versus 5% for the bounded approach"
id: dirichlet-baseline-fail-empirical-degeneracy-test2
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-29
evidence_strength: moderate
newest_evidence: 2007
recheck_by: 2010
sources:
  - id: baker-2007
    resource: "https://doi.org/10.1007/978-3-540-69132-7_44"
    title: "Baker, R.S.J.d., Corbett, A.T., Aleven, V. (2007). More Accurate Student Modeling Through Contextual Estimation of Slip and Guess Probabilities in Bayesian Knowledge Tracing. Proceedings of the 11th International Conference on User Modeling (UM 2007). https://doi.org/10.1007/978-3-540-69132-7_44"
    author: Baker, R.S.J.d., Corbett, A.T., Aleven, V.
    q: 3
    i: "?"
    kind: design
    rigour: 2
---

# The Dirichlet Priors and baseline BKT models fail the second empirical degeneracy test for 23% of skills, versus 5% for the bounded approach

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q3`
> **Currency** · newest study 2007 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2010**: tool and model accuracy changes quickly

## Subclaims
`q3 i?` 23% of skills in the Dirichlet priors and baseline models failed the second test of empirical degeneracy (cannot reach mastery with 10 correct answers in a row), compared to 5% for the bounded guess and slip model. [→ Baker 2007](#baker-2007)

## Evidence

### Baker 2007

Baker, R.S.J.d., Corbett, A.T., Aleven, V. (2007). More Accurate Student Modeling Through Contextual Estimation of Slip and Guess Probabilities in Bayesian Knowledge Tracing. Proceedings of the 11th International Conference on User Modeling (UM 2007). https://doi.org/10.1007/978-3-540-69132-7_44

`q3 · i?` · `design · r2`

Empirical degeneracy test on Middle School Tutor log data: whether a student getting ten correct answers in a row reaches mastery. The paper reports "23% of the skills in the Dirichlet priors and baseline models failed the second test of empirical degeneracy" with Z=5.58, two-tailed p<0.0001.

> "However, 23% of the skills in the Dirichlet priors and baseline models failed the second test of empirical degeneracy. Fewer (5%) of the skills in the bounded guess and slip model failed the second test of empirical degeneracy, in both cases Z=5.58, two-tailed p<0.0001."

## Discussion


## Related Claims
- [The contextual guess and slip model shows substantially less empirical degeneracy than baseline, Dirichlet Priors, and bounded models](contextual-guess-slip-less-degenerate.md) — related
- [The contextual guess and slip method is as identifiable as the Dirichlet Priors method](contextual-method-identifiability.md) — related
- [The Dirichlet Priors and baseline BKT fitting approaches produce theoretically degenerate models for approximately three-quarters of skills](dirichlet-priors-baseline-bkt-theoretically-degenerate.md) — related
- [The contextual guess and slip model achieves higher predictive accuracy (A'=0.75, r=0.43) than baseline, bounded, and Dirichlet Priors BKT models](contextual-guess-slip-higher-accuracy.md) — related
- [Dirichlet-prior-biased models yield more plausible estimates of student learning that track background knowledge](dirichlet-priors-plausible-learning-estimates.md) — related
- [BKT and logistic models are special cases or close approximations of the LogisticHMM model](bkt-logistic-special-cases-logistichmm.md) — related
- [BKT applied to multi-degree knowledge data yields high guess and slip parameters and premature mastery declarations at the 0.95 threshold](bkt-premature-mastery-binary-assumption.md) — related
- [Without truncation, the contextual guess-and-slip model significantly underperforms Dirichlet Priors in the Algebra data set because it estimates degenerate slip probabilities](contextual-guess-slip-algebra-degenerate-slip-failure.md) — related
