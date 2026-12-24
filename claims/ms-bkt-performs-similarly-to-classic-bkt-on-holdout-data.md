---
type: claim
title: "Replacing the fixed learning rate in Bayesian Knowledge Tracing with recency weights did not improve prediction of held-out answers: classic BKT had the higher AUC on four of six datasets, by small margins"
description: "Replacing the fixed learning rate in Bayesian Knowledge Tracing with recency weights did not improve prediction of held-out answers: classic BKT had the higher AUC on four of six datasets, by small margins"
id: ms-bkt-performs-similarly-to-classic-bkt-on-holdout-data
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-09-25
evidence_strength: moderate
newest_evidence: 2020
recheck_by: 2023
sources:
  - id: agarwal-2020
    resource: "https://eric.ed.gov/?id=ED607821"
    title: "Agarwal, D., Baker, R. S., & Muraleedharan, A. (2020). Dynamic knowledge tracing through data driven recency weights. Proceedings of The 13th International Conference on Educational Data Mining (EDM 2020), 725-729. https://eric.ed.gov/?id=ED607821"
    author: "Agarwal, D., Baker, R. S., & Muraleedharan, A."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Replacing the fixed learning rate in Bayesian Knowledge Tracing with recency weights did not improve prediction of held-out answers: classic BKT had the higher AUC on four of six datasets, by small margins

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2020 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2023**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On held-out data from six skill datasets in two tutoring systems, classic BKT had a higher AUC than MS-BKT (a version with recency weights and 21 knowledge states) on four datasets and a lower one on two (G6_207 and WNO021_57), with gaps of .005 to .038; its RMSE was slightly lower on all six. No significance test is reported. [→ Agarwal 2020](#agarwal-2020)

## Evidence

### Agarwal 2020

Agarwal, D., Baker, R. S., & Muraleedharan, A. (2020). Dynamic knowledge tracing through data driven recency weights. Proceedings of The 13th International Conference on Educational Data Mining (EDM 2020), 725-729. https://eric.ed.gov/?id=ED607821

`q2 · i?` · `design · r2`

Model comparison on six skill datasets (three ASSISTments, three Mindspark), with parameters tuned by brute force on training data and performance compared on a hold-out set of 20% of the data. Hold-out sets had 126 to 171 students and 5 to 7 attempts each. AUC ranged from .618 to .707 for classic BKT and from .639 to .712 for MS-BKT (Table 4). The authors argue for MS-BKT on other grounds: on four invented response patterns its mastery estimates swung less, for example 0.30 against 0.75 for a student with six wrong answers in eight. That illustration used no real students.

> "Results show that the classic BKT model performs better than MS-BKT model on most of the datasets (except G6_207 and WNO021_57) but the differences are not very large."

## Discussion


## Related Claims
- [No single learner model was best across the six datasets, justifying a broad multi-model approach](no-single-learner-model-best-across-datasets.md) — related
- [Bayesian knowledge tracing extended with problem difficulty, student ability or skill discovery predicts student answers within 0.04 AUC of the best published model on seven of eight datasets](bkt-extensions-close-to-state-of-art-auc.md) — related
- [Bayesian knowledge tracing predicted students' post-test scores more accurately than a deep learning model (LSTM) in two tutoring systems](bkt-best-post-test-prediction-intervention-tutors.md) — related
