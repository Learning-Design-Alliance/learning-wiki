---
type: claim
title: "Bayesian knowledge tracing predicted Grade 5 students' first attempts at steps in a weather science game with 77% accuracy"
description: "Bayesian knowledge tracing predicted Grade 5 students' first attempts at steps in a weather science game with 77% accuracy"
id: bkt-fits-raging-skies-process-data
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-09
evidence_strength: moderate
newest_evidence: 2019
recheck_by: 2022
sources:
  - id: ying-cui-2019
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/397"
    title: "Ying Cui, Man-Wai Chu, Fu Chen (2019). Analyzing Student Process Data in Game-Based Assessments with Bayesian Knowledge Tracing and Dynamic Bayesian Networks. Journal of Educational Data Mining, Volume 11, No 1. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/397"
    author: Ying Cui, Man-Wai Chu, Fu Chen
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Bayesian knowledge tracing predicted Grade 5 students' first attempts at steps in a weather science game with 77% accuracy

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2019 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2022**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` A standard Bayesian knowledge tracing (BKT) model of 460 Grade 5 students' first attempts in the game Raging Skies had an RMSE of 0.39 and an accuracy of 0.77, averaged over 10 cross-validation folds. [→ Ying Cui 2019](#ying-cui-2019)

## Evidence

### Ying Cui 2019

Ying Cui, Man-Wai Chu, Fu Chen (2019). Analyzing Student Process Data in Game-Based Assessments with Bayesian Knowledge Tracing and Dynamic Bayesian Networks. Journal of Educational Data Mining, Volume 11, No 1. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/397

`q2 · i?` · `design · r2`

Cross-validated BKT analysis of log data from 460 Grade 5 students playing Raging Skies, trained with the hmm-scalable tool and Baum-Welch solver. The article reports "an acceptable RMSE of 0.39 and a good accuracy of 0.77"; no simpler baseline is reported to compare them with. Error rates fell with practice for wind direction, air movement and cloud type, but stayed high for wind speed, precipitation type and precipitation amount however many chances students had, which the authors read as a sign that the game needs clearer instructions, worked examples or scaffolding for those skills.

> "The 10-fold cross-validation results show that the standard BKT model fits the data with an acceptable RMSE of 0.39 and a good accuracy of 0.77."

## Discussion


## Related Claims
- [In a weather science game, Bayesian knowledge tracing classified skill mastery more accurately and consistently than a dynamic Bayesian network for most skills in simulated data](bkt-outperforms-dbn.md) — related
- [CCM showed adequate model-data fit for game log data, except for infrequent tasks 7 and 9](ccm-model-data-fit-adequate-except-tasks-7-9.md) — related
- [Mastery classifications from a weather science game were accurate in simulated data but inconsistent across simulated repeat administrations for wind direction, cloud type and air movement](classification-accuracy-high-consistency-low.md) — related
- [Spectral Bayesian Knowledge Tracing predicted students' answers no better than standard Bayesian Knowledge Tracing at their first practice of a skill, but 5 to 8 percentage points more accurately from the second practice on, in one math tutor dataset](spectral-bkt-advantage-varies-by-opportunity.md) — related
- [Spectral Bayesian Knowledge Tracing, which reads students' answers in runs of three and allows four states of knowledge, predicted answers in one math tutor dataset with 92% accuracy against 86 to 87% for standard Bayesian Knowledge Tracing](spectral-bkt-beats-standard-bkt-accuracy-kdd2010.md) — related
- [Fitting Bayesian Knowledge Tracing with a parameter-generating neural network predicted students' answers slightly better on average than fitting it by expectation maximization or gradient descent](optimnn-lower-rmse-than-em-cgd-sgd.md) — related
- [Bayesian knowledge tracing predicted students' post-test scores more accurately than a deep learning model (LSTM) in two tutoring systems](bkt-best-post-test-prediction-intervention-tutors.md) — related
- [A transformer that generates Bayesian Knowledge Tracing parameters predicted students' answers about as well as deep knowledge-tracing models and better than standard BKT on four tutoring datasets](bktransformer-rivals-deep-kt-auc.md) — related
- [Bayesian knowledge tracing with automatically discovered skills predicted post-test scores from the first half of students' tutoring steps about as well as from all of them](bkt-sk-early-posttest-prediction-50-percent.md) — related
