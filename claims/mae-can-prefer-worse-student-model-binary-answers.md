---
type: claim
title: Mean absolute error can rank a worse student model above a better one when predicting right-or-wrong answers
description: Mean absolute error can rank a worse student model above a better one when predicting right-or-wrong answers
id: mae-can-prefer-worse-student-model-binary-answers
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2015
recheck_by: 2018
sources:
  - id: pelánek-2015
    resource: "https://doi.org/10.5281/zenodo.3554665"
    title: "Radek Pelánek. (2015). Metrics for Evaluation of Student Models. Journal of Educational Data Mining, 7(2). https://doi.org/10.5281/zenodo.3554665"
    author: Radek Pelánek
    q: 1
    i: "?"
    kind: theoretical
    rigour: 3
  - id: pelánek-2015-2
    resource: "https://doi.org/10.5281/zenodo.3554665"
    title: "Radek Pelánek. (2015). Metrics for Evaluation of Student Models. Journal of Educational Data Mining, 7(2). https://doi.org/10.5281/zenodo.3554665"
    author: Radek Pelánek
    q: 1
    i: "?"
    kind: theoretical
    rigour: 3
---

# Mean absolute error can rank a worse student model above a better one when predicting right-or-wrong answers

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · theoretical `r3` · `q1`
> **Currency** · newest study 2015 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2018**: tool and model accuracy changes quickly

## Subclaims
`q1 i?` In a worked example, MAE favours a model that departs from the known true probability. [→ Pelánek 2015](#pelanek-2015)
`q1 i?` In simulated data sets, MAE correlated with RMSE and log-likelihood but did not agree on the best model. [→ Pelánek 2015 (2)](#pelanek-2015-2)

## Evidence

### Pelánek 2015

Radek Pelánek. (2015). Metrics for Evaluation of Student Models. Journal of Educational Data Mining, 7(2). https://doi.org/10.5281/zenodo.3554665

`q1 · i?` · `theoretical · r3`

In a worked example with a simulated student of constant ability, "Model B achieves better MAE, but in this case Model A is clearly a better model", since it matches the true probability.

> "Model B achieves better MAE, but in this case Model A is clearly a better model, since it is equivalent to the ground truth. Thus the use of MAE leads to a wrong conclusion."

### Pelánek 2015 (2)

Radek Pelánek. (2015). Metrics for Evaluation of Student Models. Journal of Educational Data Mining, 7(2). https://doi.org/10.5281/zenodo.3554665

`q1 · i?` · `theoretical · r3`

In the simulation comparing models over generated data sets, MAE "does not agree on the choice of the best model" with RMSE and log-likelihood.

> "The MAE metrics, on the other hand, has only good overall correlation with RMSE and LL, it does not agree on the choice of the best model"

## Discussion


## Related Claims
- [RMSE and log-likelihood mostly pick the same best student model, while AUC often picks a different one, in simulated data](rmse-log-likelihood-agree-best-student-model.md) — related
