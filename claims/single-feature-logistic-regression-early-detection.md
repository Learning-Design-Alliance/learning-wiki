---
type: claim
title: "A Logistic Regression model trained on the single feature Correct Response Percentage detects wheel spinning with 93.5% precision and 77.1% recall after just 4 steps under the PS++ label"
description: "A Logistic Regression model trained on the single feature Correct Response Percentage detects wheel spinning with 93.5% precision and 77.1% recall after just 4 steps under the PS++ label"
id: single-feature-logistic-regression-early-detection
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

# A Logistic Regression model trained on the single feature Correct Response Percentage detects wheel spinning with 93.5% precision and 77.1% recall after just 4 steps under the PS++ label

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2019 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2022**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` A single-feature Logistic Regression detector trained on Correct Response Percentage achieved 93.5% precision and 77.1% recall predicting the PS++ label after 4 steps. [→ Zhang et al. 2019](#zhang-et-al-2019)

## Evidence

### Zhang et al. 2019

Chuankai Zhang, Yanzun Huang, Jingyu Wang, Dongyang Lu, Weiqi Fang, John Stamper, Stephen Fancsali, Kenneth Holstein, Vincent Aleven. (2019). Early Detection of Wheel Spinning: Comparison across Tutors, Models, Features, and Operationalizations. In Proceedings of the 12th International Conference on Educational Data Mining, Montreal, QC, Canada. https://tinyurl.com/edm19supplement

`q2 · i?` · `associational · r2`

Six single-feature Logistic Regression detectors were built from repeatedly important features; the model trained on Correct Response Percentage "detected wheel spinning with 93.5% precision and 77.1% recall after just 4 steps" under the PS++ label.

> "a Logistic Regression model, trained with ‘Correct Response Percentage’ as the single feature, detected wheel spinning with 93.5% precision and 77.1% recall after just 4 steps."

## Discussion


## Related Claims
- [Four features related to correctness, response timing, and attentiveness are repeatedly identified as most important for wheel-spinning prediction across all six dataset-criterion scenarios](correctness-features-top-importance.md) — related
- [Trained detectors predict the PS++ wheel-spinning label more accurately than the three correct in a row label, most dramatically in the CL2 dataset](detectors-predict-pspp-more-accurately.md) — related
- [Wheel-spinning detectors suffer a cold start problem, with almost all models below 20% precision and recall in the first three steps under the three correct in a row criterion](cold-start-first-three-steps.md) — related
- [The three correct in a row criterion and the PS++ policy diverge substantially as operationalizations of wheel spinning across three tutor datasets](wheel-spinning-criteria-diverge-substantially.md) — related
