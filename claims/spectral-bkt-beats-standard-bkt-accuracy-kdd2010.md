---
type: claim
title: "Spectral Bayesian Knowledge Tracing, which reads students' answers in runs of three and allows four states of knowledge, predicted answers in one math tutor dataset with 92% accuracy against 86 to 87% for standard Bayesian Knowledge Tracing"
description: "Spectral Bayesian Knowledge Tracing, which reads students' answers in runs of three and allows four states of knowledge, predicted answers in one math tutor dataset with 92% accuracy against 86 to 87% for standard Bayesian Knowledge Tracing"
id: spectral-bkt-beats-standard-bkt-accuracy-kdd2010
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

# Spectral Bayesian Knowledge Tracing, which reads students' answers in runs of three and allows four states of knowledge, predicted answers in one math tutor dataset with 92% accuracy against 86 to 87% for standard Bayesian Knowledge Tracing

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2015 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2018**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On the KDD Cup 2010 Bridge to Algebra data, Spectral BKT predicted answers with 92% accuracy (RMSE 0.24 to 0.25), against 86 to 87% for standard BKT (RMSE 0.32 to 0.33) and 85.7% from always predicting a correct answer. [→ Falakmasir 2015](#falakmasir-2015)

## Evidence

### Falakmasir 2015

Falakmasir, M., Yudelson, M., Ritter, S., & Koedinger, K. (2015). Spectral Bayesian Knowledge Tracing. Proceedings of the 8th International Conference on Educational Data Mining, 360-363. https://eric.ed.gov/?id=ED560760

`q2 · i?` · `design · r2`

Cross-validation of standard BKT versus Spectral BKT on the KDD Cup 2010 Bridge to Algebra data, using 10-fold student-based and item-based cross-validations with the hmmsclbl tool. Accuracy was 0.9208 against 0.8609 when items were held out and 0.9196 against 0.8659 when students were held out. Spectral BKT needs 37 parameters per skill against 4, and measures that penalise complexity (AIC, BIC) favoured it only when students were held out. A smaller version with two states and pairs of answers did not improve on standard BKT, by the authors' account. The test covers one dataset, prints no significance test and does not show any effect on learning.

> "To the best of our knowledge, the overall accuracy of BKT or its variations was never reported to be above 90%  on the dataset we used and Spectral BKT hits an impressive 92%."

## Discussion


## Related Claims
- [Spectral Bayesian Knowledge Tracing predicted students' answers no better than standard Bayesian Knowledge Tracing at their first practice of a skill, but 5 to 8 percentage points more accurately from the second practice on, in one math tutor dataset](spectral-bkt-advantage-varies-by-opportunity.md) — related
- [Bayesian knowledge tracing predicted Grade 5 students' first attempts at steps in a weather science game with 77% accuracy](bkt-fits-raging-skies-process-data.md) — related
- [Fitting Bayesian Knowledge Tracing with a parameter-generating neural network predicted students' answers slightly better on average than fitting it by expectation maximization or gradient descent](optimnn-lower-rmse-than-em-cgd-sgd.md) — related
- [Bayesian knowledge tracing captures temporal learning dynamics, achieving a mean 11% relative improvement in prediction over a stationary-response baseline across the five datasets](bkt-captures-learning-dynamics-11-percent.md) — related
