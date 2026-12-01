---
type: claim
title: The three correct in a row criterion and the PS++ policy diverge substantially as operationalizations of wheel spinning across three tutor datasets
description: The three correct in a row criterion and the PS++ policy diverge substantially as operationalizations of wheel spinning across three tutor datasets
id: wheel-spinning-criteria-diverge-substantially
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
  - id: zhang-et-al-2019-2
    resource: "https://tinyurl.com/edm19supplement"
    title: "Chuankai Zhang, Yanzun Huang, Jingyu Wang, Dongyang Lu, Weiqi Fang, John Stamper, Stephen Fancsali, Kenneth Holstein, Vincent Aleven. (2019). Early Detection of Wheel Spinning: Comparison across Tutors, Models, Features, and Operationalizations. In Proceedings of the 12th International Conference on Educational Data Mining, Montreal, QC, Canada. https://tinyurl.com/edm19supplement"
    author: Chuankai Zhang, Yanzun Huang, Jingyu Wang, Dongyang Lu, Weiqi Fang, John Stamper, Stephen Fancsali, Kenneth Holstein, Vincent Aleven
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# The three correct in a row criterion and the PS++ policy diverge substantially as operationalizations of wheel spinning across three tutor datasets

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · associational `r2` · `q2`
> **Currency** · newest study 2019 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2022**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The two operationalizations agree on less than 50% of wheel-spinning cases in each dataset (22.2% in CL1, 14.1% in CL2, 41.6% in Geometry). [→ Zhang et al. 2019](#zhang-et-al-2019)
`q2 i?` Overall wheel-spinning frequency differs substantially under the two operationalizations, with no clear pattern of one predicting more wheel spinning than the other. [→ Zhang et al. 2019 (2)](#zhang-et-al-2019-2)

## Evidence

### Zhang et al. 2019

Chuankai Zhang, Yanzun Huang, Jingyu Wang, Dongyang Lu, Weiqi Fang, John Stamper, Stephen Fancsali, Kenneth Holstein, Vincent Aleven. (2019). Early Detection of Wheel Spinning: Comparison across Tutors, Models, Features, and Operationalizations. In Proceedings of the 12th International Conference on Educational Data Mining, Montreal, QC, Canada. https://tinyurl.com/edm19supplement

`q2 · i?` · `associational · r2`

Confusion-matrix comparison of the two operationalizations on each of the three datasets: the criteria "agree on only 22.2% of them" in CL1, 14.1% in CL2, and 41.6% in Geometry — "generally less than 50%".

> "the two operationalizations agree on only 22.2% of them. In CL2 dataset, the same wheel spinning agreement percentage is 14.1%. In the Geometry dataset, it is 41.6%. The agreement on wheel spinning is generally less than 50%."

### Zhang et al. 2019 (2)

Chuankai Zhang, Yanzun Huang, Jingyu Wang, Dongyang Lu, Weiqi Fang, John Stamper, Stephen Fancsali, Kenneth Holstein, Vincent Aleven. (2019). Early Detection of Wheel Spinning: Comparison across Tutors, Models, Features, and Operationalizations. In Proceedings of the 12th International Conference on Educational Data Mining, Montreal, QC, Canada. https://tinyurl.com/edm19supplement

`q2 · i?` · `associational · r2`

Same comparative labeling analysis of the three datasets: overall wheel-spinning frequency "diﬀers substantially under the two operationalizations, with no clear pattern of one predicting more wheel spinning than the other".

> "a ﬁrst observation is that the overall frequency of wheel spinning, reported above, diﬀers substantially under the two operationalizations, with no clear pattern of one predicting more wheel spinning than the other."

## Discussion


## Related Claims
- [Wheel-spinning detectors suffer a cold start problem, with almost all models below 20% precision and recall in the first three steps under the three correct in a row criterion](cold-start-first-three-steps.md) — related
- [Trained detectors predict the PS++ wheel-spinning label more accurately than the three correct in a row label, most dramatically in the CL2 dataset](detectors-predict-pspp-more-accurately.md) — related
- [Four features related to correctness, response timing, and attentiveness are repeatedly identified as most important for wheel-spinning prediction across all six dataset-criterion scenarios](correctness-features-top-importance.md) — related
- [A Logistic Regression model trained on the single feature Correct Response Percentage detects wheel spinning with 93.5% precision and 77.1% recall after just 4 steps under the PS++ label](single-feature-logistic-regression-early-detection.md) — related
