---
type: claim
title: After logistic recalibration, minute-60 and minute-120 probability estimates were well calibrated (slopes 0.891–1.033 and 0.865–1.024)
description: After logistic recalibration, minute-60 and minute-120 probability estimates were well calibrated (slopes 0.891–1.033 and 0.865–1.024)
id: recalibrated-probabilities-well-calibrated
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

# After logistic recalibration, minute-60 and minute-120 probability estimates were well calibrated (slopes 0.891–1.033 and 0.865–1.024)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q3 i?` Post-recalibration calibration slopes ranged from 0.891 to 1.033 at minute 60 and 0.865 to 1.024 at minute 120, with ECE no greater than 0.077 and 0.056 respectively. [→ Xinyu Li 2026](#xinyu-li-2026)

## Evidence

### Xinyu Li 2026

Xinyu Li, Zijian Li, Mengyu Xia, Luzhen Tang, Jiaqi Xu, Kaixun Yang, Naping Chen, Changmin Lin, Danijela Gašević, Dragan Gašević and Yizhou Fan. (2026). Dynamic Prediction of Diagnostic Success for Formative Triage in AI-simulated Patient Encounters. https://arxiv.org/abs/2612.05076

`q3 · i?` · `associational · r2`

Calibration analysis of outer-fold predictions from the nested validation, with logistic recalibration fitted on inner out-of-fold scores; "calibrationslopesatminute60rangedfrom0.891to1.033", and the article reports minute-120 slopes of 0.865–1.024 with ECE no greater than 0.056.

> "Afterrecalibrationwithintheoutertrainingpartitions,calibrationslopesatminute60rangedfrom0.891to1.033, expected calibration error (ECE) was no greater than 0.077, and Brier scores ranged from 0.127 to 0.211"

## Discussion


## Related Claims
- [Cross-site transfer retained discrimination (mean AUC 0.831 larger-cohort training, 0.733 smaller-cohort training) but probabilities required target-site recalibration](cross-site-transfer-requires-recalibration.md) — related
- [Verbalized self-reported confidence is overconfident in the mid-confidence range, while consistency-based confidence shows good average calibration but localized failure regions](verbalizing-overconfidence-consistency-local-failures.md) — related
