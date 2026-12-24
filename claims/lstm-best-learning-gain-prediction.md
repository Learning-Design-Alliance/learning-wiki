---
type: claim
title: "A deep learning model (LSTM) identified which students gained little from a tutoring system more accurately than Bayesian knowledge tracing did"
description: "A deep learning model (LSTM) identified which students gained little from a tutoring system more accurately than Bayesian knowledge tracing did"
id: lstm-best-learning-gain-prediction
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-09
evidence_strength: moderate
newest_evidence: 2018
recheck_by: 2021
sources:
  - id: ye-mao-2018
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/318"
    title: "Ye Mao, Chen Lin, Min Chi (2018). Deep Learning vs. Bayesian Knowledge Tracing: Student Models for Interventions. Journal of Educational Data Mining, Volume 10, No 2. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/318"
    author: Ye Mao, Chen Lin, Min Chi
    q: 2
    i: "?"
    kind: associational
    rigour: "?"
---

# A deep learning model (LSTM) identified which students gained little from a tutoring system more accurately than Bayesian knowledge tracing did

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r?` · `q2`
> **Currency** · newest study 2018 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2021**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In a physics tutor (169 students) and a probability tutor (475 students), LSTM classified students as low or high learning gain with cross-validated accuracy of 0.740 and 0.724, against 0.663 and 0.665 for Bayesian knowledge tracing; the two LSTM-based models led all four Bayesian ones on accuracy, F1 and AUC when whole sequences were used. [→ Ye Mao 2018](#ye-mao-2018)

## Evidence

### Ye Mao 2018

Ye Mao, Chen Lin, Min Chi (2018). Deep Learning vs. Bayesian Knowledge Tracing: Student Models for Interventions. Journal of Educational Data Mining, Volume 10, No 2. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/318

`q2 · i?` · `associational · r?`

QLG prediction results (Section 5.3.1, Table 3) on Cordillera and Pyrenees using entire training sequences; LSTM reached accuracy 0.740 and F1 0.756 on Cordillera, and LSTM+SK accuracy 0.733 and F1 0.765 on Pyrenees, against a majority-class baseline accuracy of 0.544 and 0.562. Learning gain was a high/low label built from each student's pre-test and post-test thirds, so a student who stayed in the middle third counts as low gain. On Cordillera the intervention variant of BKT had the highest recall (0.761). No significance test between models is reported.

> "Table 3(a) shows that two LSTM-based models (row 4, 7) outperformed all other models on every measure except Recall. IBKT achieves the highest recall (0.761), and LSTM achieves the second-best recall (0.739)."

## Discussion


## Related Claims
- [Bayesian knowledge tracing predicted students' post-test scores more accurately than a deep learning model (LSTM) in two tutoring systems](bkt-best-post-test-prediction-intervention-tutors.md) — reports the opposite
- [Bayesian knowledge tracing with automatically discovered skills predicted post-test scores from the first half of students' tutoring steps about as well as from all of them](bkt-sk-early-posttest-prediction-50-percent.md) — related
- [An LSTM model identified low-gain students from the first 70% of their tutoring steps about as well as from all of them](lstm-early-qlg-prediction-70-percent.md) — related
- [TRACE outperforms LSTM, GNN and XGBoost baselines on grade prediction](trace-outperforms-lstm-gnn-xgboost.md) — related
- [Students' pre-test scores correlated strongly with their post-test scores in two tutoring systems but showed no reliable correlation with how much they gained](pretest-predicts-posttest-not-learning-gain.md) — related
