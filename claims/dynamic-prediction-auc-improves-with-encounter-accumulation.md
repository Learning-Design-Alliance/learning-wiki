---
type: claim
title: Discrimination of final diagnostic non-success improves as encounter records accumulate, with higher AUC at 120 than 60 minutes in all eight cases
description: Discrimination of final diagnostic non-success improves as encounter records accumulate, with higher AUC at 120 than 60 minutes in all eight cases
id: dynamic-prediction-auc-improves-with-encounter-accumulation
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
    rigour: 2
  - id: xinyu-li-2026-2
    resource: "https://arxiv.org/abs/2612.05076"
    title: "Xinyu Li, Zijian Li, Mengyu Xia, Luzhen Tang, Jiaqi Xu, Kaixun Yang, Naping Chen, Changmin Lin, Danijela Gašević, Dragan Gašević and Yizhou Fan. (2026). Dynamic Prediction of Diagnostic Success for Formative Triage in AI-simulated Patient Encounters. https://arxiv.org/abs/2612.05076"
    author: Xinyu Li, Zijian Li, Mengyu Xia, Luzhen Tang, Jiaqi Xu, Kaixun Yang, Naping Chen, Changmin Lin, Danijela Gašević, Dragan Gašević and Yizhou Fan
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# Discrimination of final diagnostic non-success improves as encounter records accumulate, with higher AUC at 120 than 60 minutes in all eight cases

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · associational `r2` · `q2`–`q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i?` Nested student-grouped cross-validation yielded case-specific AUCs of 0.665–0.857 at minute 60 and 0.746–0.910 at minute 120, with the point estimate higher at minute 120 in all eight cases. [→ Xinyu Li 2026](#xinyu-li-2026)
`q2 i?` Descriptive five-minute trajectories showed AUC generally increased as encounter data accumulated, though trajectories differed by case. [→ Xinyu Li 2026 (2)](#xinyu-li-2026-2)

## Evidence

### Xinyu Li 2026

Xinyu Li, Zijian Li, Mengyu Xia, Luzhen Tang, Jiaqi Xu, Kaixun Yang, Naping Chen, Changmin Lin, Danijela Gašević, Dragan Gašević and Yizhou Fan. (2026). Dynamic Prediction of Diagnostic Success for Formative Triage in AI-simulated Patient Encounters. https://arxiv.org/abs/2612.05076

`q3 · i?` · `associational · r2`

Nested three-fold student-grouped cross-validation of case-specific models on 5,338 student-case records from 718 students, evaluated at pre-specified primary times. "At minute 60, AUCs ranged from 0.665 to 0.857 across the eight cases, with a mean of 0.749", rising at minute 120; AP exceeded case-specific prevalence in every case at both time points.

> "At minute 60, AUCs ranged from 0.665 to 0.857 across the eight cases, with a mean of 0.749. At minute 120, AUCs ranged from0.746to0.910,withameanof0.795,andtheAUCpointestimatewashigherthanatminute60inalleightcases"

### Xinyu Li 2026 (2)

Xinyu Li, Zijian Li, Mengyu Xia, Luzhen Tang, Jiaqi Xu, Kaixun Yang, Naping Chen, Changmin Lin, Danijela Gašević, Dragan Gašević and Yizhou Fan. (2026). Dynamic Prediction of Diagnostic Success for Formative Triage in AI-simulated Patient Encounters. https://arxiv.org/abs/2612.05076

`q2 · i?` · `associational · r2`

Descriptive trajectories across 24 five-minute prediction times from grouped cross-validation used for model selection; descriptive AUCs ranged from 0.579 to 0.702 at minute 5 and from 0.663 to 0.869 at minute 60, and "AUC generally increased as encounter data accumulated".

> "The descriptive trajectories across all 24 prediction times showed that AUC generally increased as encounter data accumulated(Fig.2a).AUCcontinuedtoincreaseduringthelaterstagesofcase5,whereascase8showedlittlechange"

## Discussion


## Related Claims
- [Minute-60 discrimination was lower in subsets of students whose encounters were more likely to be still in progress (mean AUC 0.665 and 0.699, against 0.749 overall)](lower-accuracy-in-ongoing-encounter-subsets.md) — related
- [Models using the accumulated encounter process record outperformed a baseline using only pre-task measures and teaching site](process-record-beats-pre-task-baseline.md) — related
- [Cross-site transfer retained discrimination (mean AUC 0.831 larger-cohort training, 0.733 smaller-cohort training) but probabilities required target-site recalibration](cross-site-transfer-requires-recalibration.md) — related
- [Predictive evidence was distributed across the accumulated record: trace-only and dialogue-indicator-only baselines (mean AUC 0.658 and 0.660) underperformed full models (0.804)](predictive-evidence-distributed-across-record.md) — related
