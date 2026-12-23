---
type: claim
title: Cross-site transfer retained discrimination (mean AUC 0.831 larger-cohort training, 0.733 smaller-cohort training) but probabilities required target-site recalibration
description: Cross-site transfer retained discrimination (mean AUC 0.831 larger-cohort training, 0.733 smaller-cohort training) but probabilities required target-site recalibration
id: cross-site-transfer-requires-recalibration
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
    kind: design
    rigour: 2
---

# Cross-site transfer retained discrimination (mean AUC 0.831 larger-cohort training, 0.733 smaller-cohort training) but probabilities required target-site recalibration

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q3 i?` Recalibration with target-site outcomes reduced mean ECE from 0.087/0.097 to 0.056/0.051; updating with only 25 target-site outcomes worsened calibration on average, while 100 outcomes improved it in most combinations. [→ Xinyu Li 2026](#xinyu-li-2026)

## Evidence

### Xinyu Li 2026

Xinyu Li, Zijian Li, Mengyu Xia, Luzhen Tang, Jiaqi Xu, Kaixun Yang, Naping Chen, Changmin Lin, Danijela Gašević, Dragan Gašević and Yizhou Fan. (2026). Dynamic Prediction of Diagnostic Success for Formative Triage in AI-simulated Patient Encounters. https://arxiv.org/abs/2612.05076

`q3 · i?` · `design · r2`

Cross-site calibration and learning-curve analysis sampling 25, 50, or 100 target-site records for recalibration, repeated 200 times; "RecalibrationusingoutcomesfromthetargetsitereducedmeanECEto0.056and0.051,respectively", but with 25 outcomes recalibration increased mean ECE by 0.013 and mean Brier score by 0.007.

> "RecalibrationusingoutcomesfromthetargetsitereducedmeanECEto0.056and0.051,respectively(TableB.12).The amountoftarget-siteoutcomedataaffectedtheresult.With25target-siteoutcomes,recalibrationincreasedmeanECEby 0.013 and mean Brier score by 0.007 in the remaining evaluation records."

## Discussion


## Related Claims
- [After logistic recalibration, minute-60 and minute-120 probability estimates were well calibrated (slopes 0.891–1.033 and 0.865–1.024)](recalibrated-probabilities-well-calibrated.md) — related
- [Discrimination of final diagnostic non-success improves as encounter records accumulate, with higher AUC at 120 than 60 minutes in all eight cases](dynamic-prediction-auc-improves-with-encounter-accumulation.md) — related
