---
type: claim
title: "Wheel-spinning detectors suffer a cold start problem, with almost all models below 20% precision and recall in the first three steps under the three correct in a row criterion"
description: "Wheel-spinning detectors suffer a cold start problem, with almost all models below 20% precision and recall in the first three steps under the three correct in a row criterion"
id: cold-start-first-three-steps
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-01
evidence_strength: moderate
newest_evidence: 2019
recheck_by: 2022
sources:
  - id: zhang-et-al-2019
    resource: "https://tinyurl.com/edm19supplement"
    title: "Chuankai Zhang, Yanzun Huang, Jingyu Wang, Dongyang Lu, Weiqi Fang, John Stamper, Stephen Fancsali, Kenneth Holstein, Vincent Aleven. (2019). Early Detection of Wheel Spinning: Comparison across Tutors, Models, Features, and Operationalizations. In Proceedings of the 12th International Conference on Educational Data Mining, Montreal, QC, Canada. https://tinyurl.com/edm19supplement"
    author: Chuankai Zhang, Yanzun Huang, Jingyu Wang, Dongyang Lu, Weiqi Fang, John Stamper, Stephen Fancsali, Kenneth Holstein, Vincent Aleven
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# Wheel-spinning detectors suffer a cold start problem, with almost all models below 20% precision and recall in the first three steps under the three correct in a row criterion

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2019 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2022**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Almost all models had lower than 20% precision and recall in the first three steps in all datasets and metrics on the three correct in a row criterion. [→ Zhang et al. 2019](#zhang-et-al-2019)

## Evidence

### Zhang et al. 2019

Chuankai Zhang, Yanzun Huang, Jingyu Wang, Dongyang Lu, Weiqi Fang, John Stamper, Stephen Fancsali, Kenneth Holstein, Vincent Aleven. (2019). Early Detection of Wheel Spinning: Comparison across Tutors, Models, Features, and Operationalizations. In Proceedings of the 12th International Conference on Educational Data Mining, Montreal, QC, Canada. https://tinyurl.com/edm19supplement

`q2 · i?` · `associational · r2`

Evaluation of the fitted detectors across datasets, models, and operationalizations found a cold start problem: "Almost all models had lower than 20% precision and recall in the ﬁrst three steps" under the three correct in a row criterion.

> "Almost all models had lower than 20% precision and recall in the ﬁrst three steps in all datasets and metrics on the three correct in a row criterion."

## Discussion


## Related Claims
- [Trained detectors predict the PS++ wheel-spinning label more accurately than the three correct in a row label, most dramatically in the CL2 dataset](detectors-predict-pspp-more-accurately.md) — related
- [The three correct in a row criterion and the PS++ policy diverge substantially as operationalizations of wheel spinning across three tutor datasets](wheel-spinning-criteria-diverge-substantially.md) — related
- [A Logistic Regression model trained on the single feature Correct Response Percentage detects wheel spinning with 93.5% precision and 77.1% recall after just 4 steps under the PS++ label](single-feature-logistic-regression-early-detection.md) — related
- [Little variation in the time between practice problems was weakly associated with unproductive persistence in online maths practice](short-consistent-delays-associated-wheel-spinning.md) — related
