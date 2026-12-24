---
type: claim
title: "An LSTM model identified low-gain students from the first 70% of their tutoring steps about as well as from all of them"
description: "An LSTM model identified low-gain students from the first 70% of their tutoring steps about as well as from all of them"
id: lstm-early-qlg-prediction-70-percent
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-09
evidence_strength: mixed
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
    rigour: 1
  - id: ye-mao-2018-2
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/318"
    title: "Ye Mao, Chen Lin, Min Chi (2018). Deep Learning vs. Bayesian Knowledge Tracing: Student Models for Interventions. Journal of Educational Data Mining, Volume 10, No 2. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/318"
    author: Ye Mao, Chen Lin, Min Chi
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# An LSTM model identified low-gain students from the first 70% of their tutoring steps about as well as from all of them

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · associational `r1` · `q2`
> **Currency** · newest study 2018 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2021**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In two tutoring systems (169 and 475 students), LSTM classified students as low or high learning gain about as well from the first 70% of their steps as from all of them (AUC 0.746 against 0.740 in physics, 0.714 against 0.715 in probability). [→ Ye Mao 2018](#ye-mao-2018)
`q2 i?` In the probability tutor only, Bayesian knowledge tracing with discovered skills did better than LSTM when just the first 30% of steps was available (AUC 0.696 against 0.659, F1 0.751 against 0.740). [→ Ye Mao 2018 (2)](#ye-mao-2018-2)

## Evidence

### Ye Mao 2018

Ye Mao, Chen Lin, Min Chi (2018). Deep Learning vs. Bayesian Knowledge Tracing: Student Models for Interventions. Journal of Educational Data Mining, Volume 10, No 2. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/318

`q2 · i?` · `associational · r1`

QLG early-prediction curves (Section 5.3.2, Figure 11) on Cordillera: LSTM's AUC rose from 0.576 to 0.689 between 10% and 40% and F1 from 0.688 to 0.720, with only slight changes after 70%.

> "The results suggest that a reasonable prediction of QLG can be accomplished by using the ﬁrst 40% of the entire sequences, and that using the earliest 70% of the sequences is as good as using the entire sequences."

### Ye Mao 2018 (2)

Ye Mao, Chen Lin, Min Chi (2018). Deep Learning vs. Bayesian Knowledge Tracing: Student Models for Interventions. Journal of Educational Data Mining, Volume 10, No 2. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/318

`q2 · i?` · `design · r2`

QLG early-prediction curves on Pyrenees (Section 5.3.2, Figure 12); the article notes "Note that this results only hold for Pyrenees dataset", so the BKT+SK early advantage did not appear in the other tutor. No significance test between models is reported.

> "Indeed, BKT+SK (blue dashed line with circle points) exhibits an excellent prediction on QLG with only the ﬁrst 30% of the entire sequences, 0.696 on AUC and 0.751 on F1-measure."

## Discussion


## Related Claims
- [Bayesian knowledge tracing predicted students' post-test scores more accurately than a deep learning model (LSTM) in two tutoring systems](bkt-best-post-test-prediction-intervention-tutors.md) — related
- [Bayesian knowledge tracing with automatically discovered skills predicted post-test scores from the first half of students' tutoring steps about as well as from all of them](bkt-sk-early-posttest-prediction-50-percent.md) — related
- [A deep learning model (LSTM) identified which students gained little from a tutoring system more accurately than Bayesian knowledge tracing did](lstm-best-learning-gain-prediction.md) — related
- Random Forest is the most commonly used NLP-supporting algorithm in LA, while deep learning models (LSTM, BERT) have been widely adopted since 2021 — related
- [Students' pre-test scores correlated strongly with their post-test scores in two tutoring systems but showed no reliable correlation with how much they gained](pretest-predicts-posttest-not-learning-gain.md) — related
