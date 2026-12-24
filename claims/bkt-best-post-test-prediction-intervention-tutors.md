---
type: claim
title: "Bayesian knowledge tracing predicted students' post-test scores more accurately than a deep learning model (LSTM) in two tutoring systems"
description: "Bayesian knowledge tracing predicted students' post-test scores more accurately than a deep learning model (LSTM) in two tutoring systems"
id: bkt-best-post-test-prediction-intervention-tutors
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-09
evidence_strength: moderate
newest_evidence: 2018
sources:
  - id: ye-mao-2018
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/318"
    title: "Ye Mao, Chen Lin, Min Chi (2018). Deep Learning vs. Bayesian Knowledge Tracing: Student Models for Interventions. Journal of Educational Data Mining, Volume 10, No 2. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/318"
    author: Ye Mao, Chen Lin, Min Chi
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# Bayesian knowledge tracing predicted students' post-test scores more accurately than a deep learning model (LSTM) in two tutoring systems

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2018 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` In a physics tutor (169 students) and a probability tutor (475 students), Bayesian knowledge tracing (BKT) had lower cross-validated error in predicting post-test scores than LSTM (RMSE 0.147 against 0.183, and 0.162 against 0.179) and than a BKT variant that models tutor interventions (0.177 and 0.168). [→ Ye Mao 2018](#ye-mao-2018)

## Evidence

### Ye Mao 2018

Ye Mao, Chen Lin, Min Chi (2018). Deep Learning vs. Bayesian Knowledge Tracing: Student Models for Interventions. Journal of Educational Data Mining, Volume 10, No 2. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/318

`q2 · i?` · `associational · r2`

Model-comparison results (Section 5.2.1) evaluating six models on two ITS datasets with 5-fold cross-validation RMSE; Table 2 prints best RMSE of 0.147 for BKT on Cordillera and 0.159 for BKT+SK on Pyrenees. The authors call BKT and BKT+SK (BKT with automatically discovered skills) the two best models on both datasets, although on Pyrenees the intervention variant with discovered skills (0.160) was slightly ahead of plain BKT (0.162). They describe the gain from discovered skills over expert-defined skills as negligible when whole sequences are used. No significance test between models is reported.

> "Among the three basic models (row 1, 2, 3), conventional BKT outperformed both IBKT and LSTM across two datasets. The same pattern was found when incorporating automatic skill discovery into the three models (row 4, 5, 6): BKT+SK generated lower RMSE than IBKT+SK and LSTM+SK."

## Discussion


## Related Claims
- [A deep learning model (LSTM) identified which students gained little from a tutoring system more accurately than Bayesian knowledge tracing did](lstm-best-learning-gain-prediction.md) — reports the opposite
- [An LSTM model identified low-gain students from the first 70% of their tutoring steps about as well as from all of them](lstm-early-qlg-prediction-70-percent.md) — related
- [Bayesian knowledge tracing with automatically discovered skills predicted post-test scores from the first half of students' tutoring steps about as well as from all of them](bkt-sk-early-posttest-prediction-50-percent.md) — related
- [Bayesian knowledge tracing extended with problem difficulty, student ability or skill discovery predicts student answers within 0.04 AUC of the best published model on seven of eight datasets](bkt-extensions-close-to-state-of-art-auc.md) — related
- [Symbolic knowledge injection improves temporal reliability of predictions, yielding lower early- and mid-sequence errors and the lowest prediction inconsistency rates across sequence lengths](responsible-dkt-temporal-reliability.md) — related
- [Bayesian knowledge tracing predicted Grade 5 students' first attempts at steps in a weather science game with 77% accuracy](bkt-fits-raging-skies-process-data.md) — related
- [Replacing the fixed learning rate in Bayesian Knowledge Tracing with recency weights did not improve prediction of held-out answers: classic BKT had the higher AUC on four of six datasets, by small margins](ms-bkt-performs-similarly-to-classic-bkt-on-holdout-data.md) — related
- [Students' pre-test scores correlated strongly with their post-test scores in two tutoring systems but showed no reliable correlation with how much they gained](pretest-predicts-posttest-not-learning-gain.md) — related
