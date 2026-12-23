---
type: claim
title: "Minute-60 discrimination was lower in subsets of students whose encounters were more likely to be still in progress (mean AUC 0.665 and 0.699, against 0.749 overall)"
description: "Minute-60 discrimination was lower in subsets of students whose encounters were more likely to be still in progress (mean AUC 0.665 and 0.699, against 0.749 overall)"
id: lower-accuracy-in-ongoing-encounter-subsets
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
---

# Minute-60 discrimination was lower in subsets of students whose encounters were more likely to be still in progress (mean AUC 0.665 and 0.699, against 0.749 overall)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i?` Refitting minute-60 models in subsets more likely to represent ongoing encounters lowered discrimination: mean AUC 0.665 among students who had not yet entered a main diagnosis and 0.699 among those with activity during minutes 45–60. [→ Xinyu Li 2026](#xinyu-li-2026)

## Evidence

### Xinyu Li 2026

Xinyu Li, Zijian Li, Mengyu Xia, Luzhen Tang, Jiaqi Xu, Kaixun Yang, Naping Chen, Changmin Lin, Danijela Gašević, Dragan Gašević and Yizhou Fan. (2026). Dynamic Prediction of Diagnostic Success for Formative Triage in AI-simulated Patient Encounters. https://arxiv.org/abs/2612.05076

`q3 · i?` · `associational · r2`

Sensitivity analysis refitting minute-60 models in two operational proxy subsets of ongoing encounters; "Discriminationatminute60waslowerinthetwosubsetsintendedtorepresentongoingencounters", with mean AUC 0.665 and 0.699 in the two subsets.

> "Discriminationatminute60waslowerinthetwosubsetsintendedtorepresentongoingencounters.Modelsrefitted amongstudentswhohadnotyetenteredamaindiagnosis(227–379recordspercase)hadameanAUCof0.665(range 0.584–0.769). Among students with recorded activity during minutes 45–60 (418–565 records per case), the mean AUC was 0.699 (range 0.536–0.832"

## Discussion


## Related Claims
- [Discrimination of final diagnostic non-success improves as encounter records accumulate, with higher AUC at 120 than 60 minutes in all eight cases](dynamic-prediction-auc-improves-with-encounter-accumulation.md) — related
- [Models using the accumulated encounter process record outperformed a baseline using only pre-task measures and teaching site](process-record-beats-pre-task-baseline.md) — related
- [Predictive evidence was distributed across the accumulated record: trace-only and dialogue-indicator-only baselines (mean AUC 0.658 and 0.660) underperformed full models (0.804)](predictive-evidence-distributed-across-record.md) — related
- [Prioritising the highest-risk 20% of students yielded high PPV but identified on average only 27.3% of students who later experienced diagnostic non-success](top-20-percent-prioritisation-high-ppv-limited-recall.md) — related
