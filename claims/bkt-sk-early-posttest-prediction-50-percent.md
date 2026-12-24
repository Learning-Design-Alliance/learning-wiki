---
type: claim
title: "Bayesian knowledge tracing with automatically discovered skills predicted post-test scores from the first half of students' tutoring steps about as well as from all of them"
description: "Bayesian knowledge tracing with automatically discovered skills predicted post-test scores from the first half of students' tutoring steps about as well as from all of them"
id: bkt-sk-early-posttest-prediction-50-percent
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
    rigour: 2
---

# Bayesian knowledge tracing with automatically discovered skills predicted post-test scores from the first half of students' tutoring steps about as well as from all of them

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2018 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2021**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In two tutoring systems (169 and 475 students), the cross-validated error of BKT with automatically discovered skills (BKT+SK) stopped falling once the first 50% of each student's steps was used (RMSE 0.149 at 50% and 0.149 at 100% in physics; 0.158 and 0.159 in probability). [→ Ye Mao 2018](#ye-mao-2018)

## Evidence

### Ye Mao 2018

Ye Mao, Chen Lin, Min Chi (2018). Deep Learning vs. Bayesian Knowledge Tracing: Student Models for Interventions. Journal of Educational Data Mining, Volume 10, No 2. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/318

`q2 · i?` · `associational · r2`

Early-prediction analysis (Section 5.2.2, Figures 9 and 10) varying sequence length; on Cordillera RMSE improved from 0.186 at 10% to 0.149 at 50% with no improvement from 50% to 100%, and a similar plateau (0.158 to 0.159) appeared for Pyrenees. The authors report that BKT+SK was ahead of the other five models from 20% of the sequence onwards, though with whole sequences plain BKT was marginally better on Cordillera (0.147 against 0.149). No significance test is reported.

> "More importantly, for both tutoring systems, BKT+SK can predict post-test scores using only 50% of the sequences as effectively as using the entire sequences."

## Discussion


## Related Claims
- [Bayesian knowledge tracing predicted students' post-test scores more accurately than a deep learning model (LSTM) in two tutoring systems](bkt-best-post-test-prediction-intervention-tutors.md) — related
- [An LSTM model identified low-gain students from the first 70% of their tutoring steps about as well as from all of them](lstm-early-qlg-prediction-70-percent.md) — related
- [A deep learning model (LSTM) identified which students gained little from a tutoring system more accurately than Bayesian knowledge tracing did](lstm-best-learning-gain-prediction.md) — related
- [Symbolic knowledge injection improves temporal reliability of predictions, yielding lower early- and mid-sequence errors and the lowest prediction inconsistency rates across sequence lengths](responsible-dkt-temporal-reliability.md) — related
- [Bayesian knowledge tracing predicted Grade 5 students' first attempts at steps in a weather science game with 77% accuracy](bkt-fits-raging-skies-process-data.md) — related
- [Students' pre-test scores correlated strongly with their post-test scores in two tutoring systems but showed no reliable correlation with how much they gained](pretest-predicts-posttest-not-learning-gain.md) — related
