---
type: claim
title: "Logistic regression with well-chosen features predicted students' next answers best on four of nine tutoring datasets, and Deep Knowledge Tracing did on the other five"
description: "Logistic regression with well-chosen features predicted students' next answers best on four of nine tutoring datasets, and Deep Knowledge Tracing did on the other five"
id: best-lr-and-dkt-lead-markov-methods-lag-nine-datasets
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-09-26
evidence_strength: moderate
newest_evidence: 2020
recheck_by: 2023
sources:
  - id: theophile-gervet-2020
    resource: "https://doi.org/10.5281/zenodo.4143614"
    title: "Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T. (2020). When is Deep Learning the Best Approach to Knowledge Tracing? Journal of Educational Data Mining, 12(3). https://eric.ed.gov/?id=EJ1273917. [doi:10.5281/zenodo.4143614](https://doi.org/10.5281/zenodo.4143614)"
    author: "Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Logistic regression with well-chosen features predicted students' next answers best on four of nine tutoring datasets, and Deep Knowledge Tracing did on the other five

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2020 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2023**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Logistic regression with the best feature set (Best-LR) had the highest AUC on 4 of 9 datasets, ahead of deep learning methods and the earlier logistic model DAS3H; Deep Knowledge Tracing (DKT) had the highest on the other 5. [→ Theophile Gervet 2020](#theophile-gervet-2020)
`q2 i?` An extended Bayesian Knowledge Tracing model (BKT+) led on none of the five datasets where it could be run, though it came second on two, and it was too slow to train on the other four. [→ Theophile Gervet 2020](#theophile-gervet-2020)

## Evidence

### Theophile Gervet 2020

Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T. (2020). When is Deep Learning the Best Approach to Knowledge Tracing? Journal of Educational Data Mining, 12(3). https://eric.ed.gov/?id=EJ1273917. [doi:10.5281/zenodo.4143614](https://doi.org/10.5281/zenodo.4143614)

`q2 · i? · the article prints no effect size for this finding` · `design · r2`

Comparison of three model families on nine tutoring datasets (182 to 29,018 students each) with 5-fold cross-validation across students, reported in AUC and RMSE (Tables 3-11). Most gaps between the two are small: DKT led by 0.007 to 0.056 AUC where it led, and by 0.016 rather than 0.056 on one dataset once repeated attempts were removed. The original BKT was not run; the authors rely on earlier published results for it. Models were tested on new students, not on new questions, and only on predicting answers, not on how much students learn when a tutor uses them.

> "The logistic regression model with the best feature vector (Best-LR) outperforms all other approaches – including deep learning methods (DKT and SAKT) and the best logistic regression model in prior literature (DAS3H) – on 4 datasets out of 9"

## Discussion


## Related Claims
- [Logistic regression predicted students' answers better than Deep Knowledge Tracing with fewer than one million training interactions from a mathematics tutor, and worse with more](dataset-size-moderates-lr-versus-dkt.md) — related
- [Deep Knowledge Tracing limited to one skill at a time still predicted answers better than logistic regression on two datasets where students work mostly in sequence, but not on two others](dkt-better-exploits-temporal-order.md) — related
- [Deep Knowledge Tracing predicted a new student's answers near its best after 10 answers where logistic regression needed 60, but stopped improving after about 1,000](dkt-long-term-information-and-faster-burn-in.md) — related
- [Tagging questions with expert-defined skills improved a logistic model's prediction of students' answers by about 0.01 AUC or less on seven of nine tutoring datasets](expert-kc-models-add-little-to-performance-prediction.md) — related
- [Current best learner performance models are severely biased outside the interval containing most of the data, hindering downstream adaptive policies and open learner models](learner-models-miscalibrated-outside-data-interval.md) — related
- [Self-attentive knowledge tracing predicted students' answers no better than Deep Knowledge Tracing on any of nine tutoring datasets, contrary to an earlier report of large gains](sakt-underperforms-dkt-all-datasets.md) — related
- [Counting a student's total past correct answers and attempts improved prediction of the next answer, while counts by recent time window helped a neural network on two datasets but not logistic regression](time-window-features-null-for-lr-boost-nonlinear.md) — related
- [A structured mixture-of-experts candidate improved some corrections on fixed-evidence cases but introduced new factual and continuity regressions, so activation was held](moe-candidate-mixed-fidelity-result.md) — related
- [Current-submission evidence and prior traces predict near-term persistent failure with moderate discrimination under student-disjoint evaluation](persistent-failure-moderate-discrimination-student-disjoint.md) — related
- [Deep Knowledge Tracing predicted students' answers best on most datasets when fed the skill practised and asked to predict the individual question](dkt-input-output-representation-affects-performance.md) — related
- [Students' records on their earlier assignments predicted whether they would complete their next online maths assignment better than counts of their daily actions did](prior-assignment-statistics-most-predictive.md) — related
