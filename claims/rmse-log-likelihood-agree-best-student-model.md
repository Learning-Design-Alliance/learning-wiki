---
type: claim
title: RMSE and log-likelihood mostly pick the same best student model, while AUC often picks a different one, in simulated data
description: RMSE and log-likelihood mostly pick the same best student model, while AUC often picks a different one, in simulated data
id: rmse-log-likelihood-agree-best-student-model
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: weak
newest_evidence: 2015
recheck_by: 2018
sources:
  - id: pelánek-2015
    resource: "https://doi.org/10.5281/zenodo.3554665"
    title: "Radek Pelánek. (2015). Metrics for Evaluation of Student Models. Journal of Educational Data Mining, 7(2). https://doi.org/10.5281/zenodo.3554665"
    author: Radek Pelánek
    q: 1
    i: "?"
    kind: review
    rigour: 2
  - id: pelánek-2015-2
    resource: "https://doi.org/10.5281/zenodo.3554665"
    title: "Radek Pelánek. (2015). Metrics for Evaluation of Student Models. Journal of Educational Data Mining, 7(2). https://doi.org/10.5281/zenodo.3554665"
    author: Radek Pelánek
    q: 1
    i: "?"
    kind: theoretical
    rigour: 3
---

# RMSE and log-likelihood mostly pick the same best student model, while AUC often picks a different one, in simulated data

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · review `r2` · `q1`
> **Currency** · newest study 2015 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2018**: tool and model accuracy changes quickly

## Subclaims
`q1 i?` Choosing between RMSE and log-likelihood made little difference to which model was judged best. [→ Pelánek 2015](#pelanek-2015)
`q1 i?` AUC differed from both in correlation and in model choice. [→ Pelánek 2015 (2)](#pelanek-2015-2)

## Evidence

### Pelánek 2015

Radek Pelánek. (2015). Metrics for Evaluation of Student Models. Journal of Educational Data Mining, 7(2). https://doi.org/10.5281/zenodo.3554665

`q1 · i?` · `review · r2`

Summarising a simulation with generated student data, the article says choice of metric matters but "An exception is the choice between RMSE and LL, which is pronounced neither in the reported experiment" nor in earlier work.

> "the choice of metric is really important and can inﬂuence conclusions of experiments. An exception is the choice between RMSE and LL, which is pronounced neither in the reported experiment nor in the literature."

### Pelánek 2015 (2)

Radek Pelánek. (2015). Metrics for Evaluation of Student Models. Journal of Educational Data Mining, 7(2). https://doi.org/10.5281/zenodo.3554665

`q1 · i?` · `theoretical · r3`

In the same simulation, the "AUC metric behaves differently from RMSE and LL", in overall correlation and in which model it selects.

> "AUC metric behaves differently from RMSE and LL, both with respect to the overall correlation and with respect to the choice of the best model."

## Discussion


## Related Claims
- [Auc Ignores Calibration Student Skill Models](auc-ignores-calibration-student-skill-models.md)
- [Two student models with almost the same RMSE can behave quite differently, which reliability diagrams reveal](near-equal-rmse-hides-different-student-model-behavior.md) — related
- [Mean absolute error can rank a worse student model above a better one when predicting right-or-wrong answers](mae-can-prefer-worse-student-model-binary-answers.md) — related
- [TSDR consistently improves calibration (ACC and RMSE) even on datasets where AUC gains plateau](tsdr-improves-calibration-acc-rmse.md) — related
