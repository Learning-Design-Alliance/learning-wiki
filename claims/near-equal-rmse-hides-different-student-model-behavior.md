---
type: claim
title: Two student models with almost the same RMSE can behave quite differently, which reliability diagrams reveal
description: Two student models with almost the same RMSE can behave quite differently, which reliability diagrams reveal
id: near-equal-rmse-hides-different-student-model-behavior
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
    q: 2
    i: "?"
    kind: review
    rigour: 3
---

# Two student models with almost the same RMSE can behave quite differently, which reliability diagrams reveal

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · review `r3` · `q2`
> **Currency** · newest study 2015 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2018**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Two models with nearly equal RMSE differed in how widely their predictions varied. [→ Pelánek 2015](#pelanek-2015)

## Evidence

### Pelánek 2015

Radek Pelánek. (2015). Metrics for Evaluation of Student Models. Journal of Educational Data Mining, 7(2). https://doi.org/10.5281/zenodo.3554665

`q2 · i?` · `review · r3`

Comparing two models on data from a geography learning application, RMSE was 0.344 and 0.345, yet "Model 2 has quite poor resolution, with most predictions being around 0.93".

> "The difference in RMSE is only very small (Model 1: 0.344, Model 2: 0.345), but the behaviour of the models is actually quite dif- ferent. Model 2 has quite poor resolution, with most predictions being around 0.93"

## Discussion


## Related Claims
- [RMSE and log-likelihood mostly pick the same best student model, while AUC often picks a different one, in simulated data](rmse-log-likelihood-agree-best-student-model.md) — related
