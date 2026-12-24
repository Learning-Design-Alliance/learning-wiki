---
type: claim
title: AUC does not detect miscalibrated predictions, so it is unsuitable as the only metric for skill models that drive mastery decisions
description: AUC does not detect miscalibrated predictions, so it is unsuitable as the only metric for skill models that drive mastery decisions
id: auc-ignores-calibration-student-skill-models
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

# AUC does not detect miscalibrated predictions, so it is unsuitable as the only metric for skill models that drive mastery decisions

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · review `r2` · `q1`
> **Currency** · newest study 2015 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2018**: tool and model accuracy changes quickly

## Subclaims
`q1 i?` AUC is unchanged when all predictions are halved, so it says nothing about calibration. [→ Pelánek 2015](#pelanek-2015)
`q1 i?` In a cited simulation, fitting by AUC recovered true model parameters poorly. [→ Pelánek 2015 (2)](#pelanek-2015-2)

## Evidence

### Pelánek 2015

Radek Pelánek. (2015). Metrics for Evaluation of Student Models. Journal of Educational Data Mining, 7(2). https://doi.org/10.5281/zenodo.3554665

`q1 · i?` · `review · r2`

The article argues from the definition of the metric: "if all predictions are divided by 2, the AUC metric stays the same", so it should not be the only metric where absolute values matter.

> "the AUC metric considers predictions only in relative way – if all predictions are divided by 2, the AUC metric stays the same. For this reason the AUC metric should not be used (as the only metric) in cases where we need absolute values of predictions to be well calibrated."

### Pelánek 2015 (2)

Radek Pelánek. (2015). Metrics for Evaluation of Student Models. Journal of Educational Data Mining, 7(2). https://doi.org/10.5281/zenodo.3554665

`q1 · i?` · `theoretical · r3`

The article reports simulations by Dhanani et al. on Bayesian knowledge tracing: RMSE and log-likelihood recovered parameters well, "whereas the AUC metric leads to poor results".

> "The results show that RMSE and LL metrics are able to retrieve parameters well (RMSE being slightly better), whereas the AUC metric leads to poor results."

## Discussion


## Related Claims
- [TSDR consistently improves calibration (ACC and RMSE) even on datasets where AUC gains plateau](tsdr-improves-calibration-acc-rmse.md) — related
- [KAR3L outperforms existing student models at predicting flashcard recall on seen cards, with the best AUC and calibration](kar3l-best-seen-card-recall-prediction.md) — related
- [On some tutoring datasets, the most accurate learner performance models are severely biased outside the interval containing most of the data, which limits their use in adaptive policies and open learner models](learner-models-miscalibrated-outside-data-interval.md) — related
- [RMSE and log-likelihood mostly pick the same best student model, while AUC often picks a different one, in simulated data](rmse-log-likelihood-agree-best-student-model.md) — related
