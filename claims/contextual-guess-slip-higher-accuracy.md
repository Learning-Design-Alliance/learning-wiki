---
type: claim
title: "The contextual guess and slip model achieves higher predictive accuracy (A'=0.75, r=0.43) than baseline, bounded, and Dirichlet Priors BKT models"
description: "The contextual guess and slip model achieves higher predictive accuracy (A'=0.75, r=0.43) than baseline, bounded, and Dirichlet Priors BKT models"
id: contextual-guess-slip-higher-accuracy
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

# The contextual guess and slip model achieves higher predictive accuracy (A'=0.75, r=0.43) than baseline, bounded, and Dirichlet Priors BKT models

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q3`
> **Currency** · newest study 2007 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2010**: tool and model accuracy changes quickly

## Subclaims
`q3 i?` The Contextual Guess and Slip method achieves the highest A' of 0.75 versus 0.66 for the baseline model, and the highest correlation of 0.43 versus 0.29 for the baseline. [→ Baker 2007](#baker-2007)

## Evidence

### Baker 2007

Baker, R.S.J.d., Corbett, A.T., Aleven, V. (2007). More Accurate Student Modeling Through Contextual Estimation of Slip and Guess Probabilities in Bayesian Knowledge Tracing. Proceedings of the 11th International Conference on User Modeling (UM 2007). https://doi.org/10.1007/978-3-540-69132-7_44

`q3 · i?` · `design · r2`

Comparison of four BKT models on 171,989 first actions from the Middle School Tutor using A' and correlation. The paper reports "The Contextual Guess and Slip method achieves the highest value of A', 0.75" against 0.66 for baseline, 0.65 for Dirichlet Priors, and 0.61 for bounded.

> "The Contextual Guess and Slip method achieves the highest value of A', 0.75. The second-best model is the Baseline model, with A' of 0.66."

### Baker 2007 (2)

Baker, R.S.J.d., Corbett, A.T., Aleven, V. (2007). More Accurate Student Modeling Through Contextual Estimation of Slip and Guess Probabilities in Bayesian Knowledge Tracing. Proceedings of the 11th International Conference on User Modeling (UM 2007). https://doi.org/10.1007/978-3-540-69132-7_44

`q3 · i?` · `design · r2`

Correlation measure on the same 171,989 first actions: the contextual model reached r=0.43, 48% higher than the baseline's r=0.29. The paper reports "48% higher than the second-best model" with t(171984)=69.12, two-tailed p<0.0001.

> "The Contextual Guess and Slip method also achieves the highest correlation, 0.43, 48% higher than the second-best model, again the Baseline model (r=0.29), t(171984)=69.12, two tailed p<0.0001."

## Discussion


## Related Claims
- [The contextual guess and slip model shows substantially less empirical degeneracy than baseline, Dirichlet Priors, and bounded models](contextual-guess-slip-less-degenerate.md) — related
- [The contextual guess and slip method is as identifiable as the Dirichlet Priors method](contextual-method-identifiability.md) — related
- [The Dirichlet Priors and baseline BKT models fail the second empirical degeneracy test for 23% of skills, versus 5% for the bounded approach](dirichlet-baseline-fail-empirical-degeneracy-test2.md) — related
- [Dirichlet priors biasing student-model search improve predictive accuracy (AUC 0.620 vs 0.614)](dirichlet-priors-improve-student-model-auc.md) — related
- [Truncating the contextual guess-and-slip training set yields significantly better prediction of future performance than the Dirichlet Priors approach in all three Cognitive Tutor data sets](contextual-trunc-beats-dirichlet-priors-three-tutors.md) — related
- [Without truncation, the contextual guess-and-slip model significantly underperforms Dirichlet Priors in the Algebra data set because it estimates degenerate slip probabilities](contextual-guess-slip-algebra-degenerate-slip-failure.md) — related
- [Truncation significantly improves prediction over the non-truncated contextual model in the Middle School and Algebra data sets but not in Geometry](truncation-beats-non-truncated-contextual-ms-algebra.md) — related
