---
type: strategy
id: prospective-model-guided-review-evaluation-strategy
title: Evaluate model-guided review as a complete educational intervention against fixed-schedule review or usual instruction
description: For future work, the article recommends evaluating model-guided formative review prospectively rather than testing prediction in isolation.
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
sources:
  - id: xinyu-li-2026
    resource: "https://arxiv.org/abs/2612.05076"
    title: "Xinyu Li, Zijian Li, Mengyu Xia, Luzhen Tang, Jiaqi Xu, Kaixun Yang, Naping Chen, Changmin Lin, Danijela Gašević, Dragan Gašević and Yizhou Fan. (2026). Dynamic Prediction of Diagnostic Success for Formative Triage in AI-simulated Patient Encounters. https://arxiv.org/abs/2612.05076"
    author: Xinyu Li, Zijian Li, Mengyu Xia, Luzhen Tang, Jiaqi Xu, Kaixun Yang, Naping Chen, Changmin Lin, Danijela Gašević, Dragan Gašević and Yizhou Fan
---

# Evaluate model-guided review as a complete educational intervention against fixed-schedule review or usual instruction

> **Strategy** · [All strategies](index.md)
> **Evidence** · 6 claims (6 for) · 1 study (1 associational), `q3` · 0 of 1 report an effect size · 6 claims rest on one study

## Description
For future work, the article recommends evaluating model-guided formative review prospectively rather than testing prediction in isolation. It specifies that "Study protocols should specify the prediction times, whether elevated risk must persist, who receives the alert, which parts of the encounter record are displayed, and what forms of response are permitted", and that model-guided review be compared with fixed-schedule review or usual instruction while holding the simulation experience constant.

## Design Implications

### Context
#### Requirements
- Prospective evaluation designs that hold the underlying simulation experience constant
- Independently rated reasoning and performance on later cases without assistance as outcomes
- Specification of alerting rules, displayed record components, and permitted responses
#### Constraints
- Support should encourage information gathering and hypothesis comparison without disclosing the diagnosis
- Evaluations should also examine student agency, faculty workload, unnecessary reviews, and missed opportunities

### Target Learners
- Medical students in AI-simulated clinical practice

### Target Learning Goals
- Independent diagnostic reasoning and transfer of reasoning skill beyond the supported encounter

## Claims

- [Cross-site transfer retained discrimination (mean AUC 0.831 larger-cohort training, 0.733 smaller-cohort training) but probabilities required target-site recalibration](../claims/cross-site-transfer-requires-recalibration.md) [+W]
- [Discrimination of final diagnostic non-success improves as encounter records accumulate, with higher AUC at 120 than 60 minutes in all eight cases](../claims/dynamic-prediction-auc-improves-with-encounter-accumulation.md) [+W]
- [Minute-60 discrimination was lower in subsets of students whose encounters were more likely to be still in progress (mean AUC 0.665 and 0.699, against 0.749 overall)](../claims/lower-accuracy-in-ongoing-encounter-subsets.md) [+W]
- [Predictive evidence was distributed across the accumulated record: trace-only and dialogue-indicator-only baselines (mean AUC 0.658 and 0.660) underperformed full models (0.804)](../claims/predictive-evidence-distributed-across-record.md) [+W]
- [Models using the accumulated encounter process record outperformed a baseline using only pre-task measures and teaching site](../claims/process-record-beats-pre-task-baseline.md) [+W]
- [After logistic recalibration, minute-60 and minute-120 probability estimates were well calibrated (slopes 0.891–1.033 and 0.865–1.024)](../claims/recalibrated-probabilities-well-calibrated.md) [+W]

## Related Strategies
- 

## Examples
-

## Key Sources
- Xinyu Li, Zijian Li, Mengyu Xia, Luzhen Tang, Jiaqi Xu, Kaixun Yang, Naping Chen, Changmin Lin, Danijela Gašević, Dragan Gašević and Yizhou Fan. (2026). Dynamic Prediction of Diagnostic Success for Formative Triage in AI-simulated Patient Encounters. https://arxiv.org/abs/2612.05076
