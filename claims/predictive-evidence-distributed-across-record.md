---
type: claim
title: "Predictive evidence was distributed across the accumulated record: trace-only and dialogue-indicator-only baselines (mean AUC 0.658 and 0.660) underperformed full models (0.804)"
description: "Predictive evidence was distributed across the accumulated record: trace-only and dialogue-indicator-only baselines (mean AUC 0.658 and 0.660) underperformed full models (0.804)"
id: predictive-evidence-distributed-across-record
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: xinyu-li-2026
    resource: "https://arxiv.org/abs/2612.05076"
    title: "Xinyu Li, Zijian Li, Mengyu Xia, Luzhen Tang, Jiaqi Xu, Kaixun Yang, Naping Chen, Changmin Lin, Danijela Gašević, Dragan Gašević and Yizhou Fan. (2026). Dynamic Prediction of Diagnostic Success for Formative Triage in AI-simulated Patient Encounters. https://arxiv.org/abs/2612.05076"
    author: Xinyu Li, Zijian Li, Mengyu Xia, Luzhen Tang, Jiaqi Xu, Kaixun Yang, Naping Chen, Changmin Lin, Danijela Gašević, Dragan Gašević and Yizhou Fan
    q: 3
    i: "?"
    kind: associational
    rigour: 2
---

# Predictive evidence was distributed across the accumulated record: trace-only and dialogue-indicator-only baselines (mean AUC 0.658 and 0.660) underperformed full models (0.804)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q3 i?` In the minute-120 development analysis, the trace-only baseline achieved mean AUC 0.658 and the MacBERT-derived dialogue-process indicators alone 0.660, versus 0.804 for the selected models using the broader encounter record. [→ Xinyu Li 2026](#xinyu-li-2026)

## Evidence

### Xinyu Li 2026

Xinyu Li, Zijian Li, Mengyu Xia, Luzhen Tang, Jiaqi Xu, Kaixun Yang, Naping Chen, Changmin Lin, Danijela Gašević, Dragan Gašević and Yizhou Fan. (2026). Dynamic Prediction of Diagnostic Success for Formative Triage in AI-simulated Patient Encounters. https://arxiv.org/abs/2612.05076

`q3 · i?` · `associational · r2`

Sensitivity analysis at minute 120 comparing models restricted to single predictor sources with the selected models, using development (model-selection) estimates rather than the nested validation, where the mean AUC was 0.795; "the trace-only baseline achieved a mean AUC of 0.658", and the authors interpret that combining dialogue, notes, reflections and platform activity distributed the predictive evidence across the accumulated encounter record.

> "the trace-only baseline achieved a mean AUC of 0.658 and the MacBERT-derived indicators alone a mean AUC of 0.660. The selected models that used the broader encounter record achieved a mean AUC of 0.804"

## Discussion


## Related Claims
- [Minute-60 discrimination was lower in subsets of students whose encounters were more likely to be still in progress (mean AUC 0.665 and 0.699, against 0.749 overall)](lower-accuracy-in-ongoing-encounter-subsets.md) — related
- [Models using the accumulated encounter process record outperformed a baseline using only pre-task measures and teaching site](process-record-beats-pre-task-baseline.md) — related
- [Discrimination of final diagnostic non-success improves as encounter records accumulate, with higher AUC at 120 than 60 minutes in all eight cases](dynamic-prediction-auc-improves-with-encounter-accumulation.md) — related
