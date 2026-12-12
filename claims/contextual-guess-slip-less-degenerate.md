---
type: claim
title: The contextual guess and slip model shows substantially less empirical degeneracy than baseline, Dirichlet Priors, and bounded models
description: The contextual guess and slip model shows substantially less empirical degeneracy than baseline, Dirichlet Priors, and bounded models
id: contextual-guess-slip-less-degenerate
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
  - id: baker-2007-2
    resource: "https://doi.org/10.1007/978-3-540-69132-7_44"
    title: "Baker, R.S.J.d., Corbett, A.T., Aleven, V. (2007). More Accurate Student Modeling Through Contextual Estimation of Slip and Guess Probabilities in Bayesian Knowledge Tracing. Proceedings of the 11th International Conference on User Modeling (UM 2007). https://doi.org/10.1007/978-3-540-69132-7_44"
    author: Baker, R.S.J.d., Corbett, A.T., Aleven, V.
    q: 3
    i: "?"
    kind: design
    rigour: 2
---

# The contextual guess and slip model shows substantially less empirical degeneracy than baseline, Dirichlet Priors, and bounded models

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q3`
> **Currency** · newest study 2007 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2010**: tool and model accuracy changes quickly

## Subclaims
`q3 i?` In only 1 of 2558 cases did a student with three correct first actions have lower P(L) afterwards, and in only 13 of 758 cases did a student with ten correct actions fail to reach mastery. [→ Baker 2007](#baker-2007)

## Evidence

### Baker 2007

Baker, R.S.J.d., Corbett, A.T., Aleven, V. (2007). More Accurate Student Modeling Through Contextual Estimation of Slip and Guess Probabilities in Bayesian Knowledge Tracing. Proceedings of the 11th International Conference on User Modeling (UM 2007). https://doi.org/10.1007/978-3-540-69132-7_44

`q3 · i?` · `design · r2`

Evaluation on Middle School Tutor log data of the contextual guess and slip model against both empirical degeneracy tests. The paper reports "in only 1 of the 2558 cases did the student have a lower P( L) afterwards" and 13 of 758 cases below mastery after ten correct actions.

> "There were 2558 cases in the data where a student got the first three actions correct on a specific skill; in only 1 of the 2558 cases did the student have a lower P( L) afterwards"

### Baker 2007 (2)

Baker, R.S.J.d., Corbett, A.T., Aleven, V. (2007). More Accurate Student Modeling Through Contextual Estimation of Slip and Guess Probabilities in Bayesian Knowledge Tracing. Proceedings of the 11th International Conference on User Modeling (UM 2007). https://doi.org/10.1007/978-3-540-69132-7_44

`q3 · i?` · `design · r2`

Second degeneracy test comparison: the contextual model's 1.7% failure rate was significantly lower than all three prior models. The paper reports "significantly lower than the baseline, Dirichlet Priors, and bounded models" with t(251) statistics and p<0.001.

> "This proportion (1.7%) is significantly lower than the baseline, Dirichlet Priors, and bounded models, respectively, t(251)= -8.42, t(251)= -8.42, t(251) = -3.37, in all three cases two-tailed p<0.001."

## Discussion


## Related Claims
- [The contextual guess and slip model achieves higher predictive accuracy (A'=0.75, r=0.43) than baseline, bounded, and Dirichlet Priors BKT models](contextual-guess-slip-higher-accuracy.md) — related
- [The Dirichlet Priors and baseline BKT models fail the second empirical degeneracy test for 23% of skills, versus 5% for the bounded approach](dirichlet-baseline-fail-empirical-degeneracy-test2.md) — related
- [The Dirichlet Priors and baseline BKT fitting approaches produce theoretically degenerate models for approximately three-quarters of skills](dirichlet-priors-baseline-bkt-theoretically-degenerate.md) — related
- [The contextual guess and slip method is as identifiable as the Dirichlet Priors method](contextual-method-identifiability.md) — related
- [Machine-learned guess and slip models trained on 64 skills generalized effectively to all 253 skills tested](guess-slip-models-generalize-across-skills.md) — related
- [BKT and logistic models are special cases or close approximations of the LogisticHMM model](bkt-logistic-special-cases-logistichmm.md) — related
- [The impact of slip and guess parameters on knowledge estimates diminishes as the prior probability of knowing a skill approaches 1 or 0, so guess-and-slip accuracy matters most at moderate priors](guess-slip-impact-diminishes-at-extreme-priors.md) — related
- [Without truncation, the contextual guess-and-slip model significantly underperforms Dirichlet Priors in the Algebra data set because it estimates degenerate slip probabilities](contextual-guess-slip-algebra-degenerate-slip-failure.md) — related
