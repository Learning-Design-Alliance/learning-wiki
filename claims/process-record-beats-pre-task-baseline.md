---
type: claim
title: Models using the accumulated encounter process record outperformed a baseline using only pre-task measures and teaching site
description: Models using the accumulated encounter process record outperformed a baseline using only pre-task measures and teaching site
id: process-record-beats-pre-task-baseline
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: xinyu-li-2026
    resource: "https://arxiv.org/abs/2612.05076"
    title: "Xinyu Li, Zijian Li, Mengyu Xia, Luzhen Tang, Jiaqi Xu, Kaixun Yang, Naping Chen, Changmin Lin, Danijela Gašević, Dragan Gašević and Yizhou Fan. (2026). Dynamic Prediction of Diagnostic Success for Formative Triage in AI-simulated Patient Encounters. https://arxiv.org/abs/2612.05076"
    author: Xinyu Li, Zijian Li, Mengyu Xia, Luzhen Tang, Jiaqi Xu, Kaixun Yang, Naping Chen, Changmin Lin, Danijela Gašević, Dragan Gašević and Yizhou Fan
    q: 3
    i: "?"
    kind: associational
    rigour: 3
---

# Models using the accumulated encounter process record outperformed a baseline using only pre-task measures and teaching site

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r3` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i?` At minute 60, adding the accumulated process record increased AUC by 0.077–0.242 over a baseline of pre-task measures and teaching site, with all eight paired confidence intervals excluding zero. [→ Xinyu Li 2026](#xinyu-li-2026)

## Evidence

### Xinyu Li 2026

Xinyu Li, Zijian Li, Mengyu Xia, Luzhen Tang, Jiaqi Xu, Kaixun Yang, Naping Chen, Changmin Lin, Danijela Gašević, Dragan Gašević and Yizhou Fan. (2026). Dynamic Prediction of Diagnostic Success for Formative Triage in AI-simulated Patient Encounters. https://arxiv.org/abs/2612.05076

`q3 · i?` · `associational · r3`

Sensitivity analysis comparing nested models on the same outer folds against a baseline using only pre-task measures and teaching site; "adding the process record increased AUC by 0.077–0.242 across the eight cases", with all paired 95% confidence intervals excluding zero.

> "At minute 60, the baseline achieved AUCs of 0.510–0.701 on the same outer folds, and adding the process record increased AUC by 0.077–0.242 across the eight cases. The paired 95% confidence intervals for all eight increases excluded zero"

## Discussion


## Related Claims
- [Minute-60 discrimination was lower in subsets of students whose encounters were more likely to be still in progress (mean AUC 0.665 and 0.699, against 0.749 overall)](lower-accuracy-in-ongoing-encounter-subsets.md) — related
- [Discrimination of final diagnostic non-success improves as encounter records accumulate, with higher AUC at 120 than 60 minutes in all eight cases](dynamic-prediction-auc-improves-with-encounter-accumulation.md) — related
- [Predictive evidence was distributed across the accumulated record: trace-only and dialogue-indicator-only baselines (mean AUC 0.658 and 0.660) underperformed full models (0.804)](predictive-evidence-distributed-across-record.md) — related
