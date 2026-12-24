---
type: claim
title: "Spectral Bayesian Knowledge Tracing predicted students' answers no better than standard Bayesian Knowledge Tracing at their first practice of a skill, but 5 to 8 percentage points more accurately from the second practice on, in one math tutor dataset"
description: "Spectral Bayesian Knowledge Tracing predicted students' answers no better than standard Bayesian Knowledge Tracing at their first practice of a skill, but 5 to 8 percentage points more accurately from the second practice on, in one math tutor dataset"
id: spectral-bkt-advantage-varies-by-opportunity
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-09-26
evidence_strength: moderate
newest_evidence: 2015
recheck_by: 2018
sources:
  - id: falakmasir-2015
    resource: "https://eric.ed.gov/?id=ED560760"
    title: "Falakmasir, M., Yudelson, M., Ritter, S., & Koedinger, K. (2015). Spectral Bayesian Knowledge Tracing. Proceedings of the 8th International Conference on Educational Data Mining, 360-363. https://eric.ed.gov/?id=ED560760"
    author: "Falakmasir, M., Yudelson, M., Ritter, S., & Koedinger, K."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Spectral Bayesian Knowledge Tracing predicted students' answers no better than standard Bayesian Knowledge Tracing at their first practice of a skill, but 5 to 8 percentage points more accurately from the second practice on, in one math tutor dataset

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2015 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2018**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` At a student's first practice of a skill the two models were about equal (accuracy near 74%, RMSE near 0.41); at the second, Spectral BKT was more accurate by about 8 points (0.89 against 0.81), and from the third on by 5 to 6 points (0.93 against 0.87 to 0.88). [→ Falakmasir 2015](#falakmasir-2015)

## Evidence

### Falakmasir 2015

Falakmasir, M., Yudelson, M., Ritter, S., & Koedinger, K. (2015). Spectral Bayesian Knowledge Tracing. Proceedings of the 8th International Conference on Educational Data Mining, 360-363. https://eric.ed.gov/?id=ED560760

`q2 · i?` · `design · r2`

Per-opportunity breakdown of 10-fold cross-validations by student and by item on the KDD Cup 2010 Bridge to Algebra data (over 6,000 students, about 20 million transactions), reported in Table 1 and the text. Because Spectral BKT reads answers in overlapping runs of three, its predictions for the first two answers are inferred backwards, so the paper reports opportunity 1 (7% of data), opportunity 2 (6%), and opportunity 3+ (87%) separately; The text calls Spectral BKT slightly worse at opportunity 1; in the table its accuracy there is equal or slightly higher and its RMSE slightly worse. No significance test is printed, and no effect on learning was tested.

> "On the second opportunity prediction, Spectral BKT has a decisive edge of almost 9% and 0.08 in RMSE. On the third opportunity and further, Spectral BKT has a comfortable advantage of around 5% in accuracy and 0.09 in RMSE."

## Discussion


## Related Claims
- [Spectral Bayesian Knowledge Tracing, which reads students' answers in runs of three and allows four states of knowledge, predicted answers in one math tutor dataset with 92% accuracy against 86 to 87% for standard Bayesian Knowledge Tracing](spectral-bkt-beats-standard-bkt-accuracy-kdd2010.md) — related
- [Bayesian knowledge tracing predicted Grade 5 students' first attempts at steps in a weather science game with 77% accuracy](bkt-fits-raging-skies-process-data.md) — related
- [Fitting Bayesian Knowledge Tracing with a parameter-generating neural network predicted students' answers slightly better on average than fitting it by expectation maximization or gradient descent](optimnn-lower-rmse-than-em-cgd-sgd.md) — related
