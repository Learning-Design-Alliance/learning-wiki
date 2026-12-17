---
type: claim
title: Adding the AMTES platform score to two prior physical-examination course scores increases cross-validated prediction of OSCE scores (ΔR2=0.096)
description: Adding the AMTES platform score to two prior physical-examination course scores increases cross-validated prediction of OSCE scores (ΔR2=0.096)
id: amtes-incremental-prediction-prior-exams
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-17
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: de-azevedo-cardoso-taiane-2026
    resource: "https://doi.org/10.2196/109752"
    title: "de Azevedo Cardoso Taiane, Depboylu Bengu, Ohira Yoshiyuki, Hudon Alexandre, Zhang Weishan, Liu Yang, Zhu Yiying, Lu Xian, Wu Liping, Yue Minghui, Hong Xiaolin, Xia Oudong, Shi Chujun. (2026). Association of Preexamination AI Virtual-Patient Trainer Scores With Scores on a Local Single-Station History-Taking Objective Structured Clinical Examination: Observational Cohort Study. JMIR Medical Education. https://doi.org/10.2196/109752"
    author: de Azevedo Cardoso Taiane, Depboylu Bengu, Ohira Yoshiyuki, Hudon Alexandre, Zhang Weishan, Liu Yang, Zhu Yiying, Lu Xian, Wu Liping, Yue Minghui, Hong Xiaolin, Xia Oudong, Shi Chujun
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# Adding the AMTES platform score to two prior physical-examination course scores increases cross-validated prediction of OSCE scores (ΔR2=0.096)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In repeated 5-fold cross-validation (n=471), adding the platform score to the 2 prior physical-examination course scores increased cross-validated R2 from 0.141 to 0.236 (ΔR2=0.096; 95% CI 0.053-0.142). [→ de Azevedo Cardoso Taiane 2026](#de-azevedo-cardoso-taiane-2026)

## Evidence

### de Azevedo Cardoso Taiane 2026

de Azevedo Cardoso Taiane, Depboylu Bengu, Ohira Yoshiyuki, Hudon Alexandre, Zhang Weishan, Liu Yang, Zhu Yiying, Lu Xian, Wu Liping, Yue Minghui, Hong Xiaolin, Xia Oudong, Shi Chujun. (2026). Association of Preexamination AI Virtual-Patient Trainer Scores With Scores on a Local Single-Station History-Taking Objective Structured Clinical Examination: Observational Cohort Study. JMIR Medical Education. https://doi.org/10.2196/109752

`q2 · i?` · `associational · r2`

Internal repeated 5-fold cross-validation (200 repetitions, fixed seed) among 471 students with both prior examination scores; the platform score alone achieved held-out ρ=0.374 and R2=0.176, and the full model ρ=0.437, R2=0.235, MAE 4.71 points, calibration slope 0.949.

> "Adding the platform score to the 2 prior examinations increased cross-validated R2 from 0.141 to 0.236 (ΔR2=0.096; 95% CI 0.053-0.142; computed at full precision)."

## Discussion


## Related Claims
- [The AMTES–OSCE association does not depend on including the complaint-matched training-case score](amtes-association-not-complaint-matched.md) — related
- [The AMTES–OSCE association attenuates but persists when the predictor is restricted to practices before a cohort-wide preexamination cut-off](amtes-cohort-wide-cutoff-attenuation.md) — related
- [The AMTES score associates more strongly with the OSCE history-content subscore than with the communication block](amtes-content-vs-communication-association.md) — related
- [Adding practice volume and case breadth does not improve cross-validated prediction of OSCE scores beyond the platform score](amtes-practice-dose-no-predictive-gain.md) — related
- [OSCE validity correlations with other measures range from very weak to strong, suggesting OSCEs resemble narrow course examinations more than broad clinical practice](pt-osce-validity-correlations-mixed.md) — related
- [Women scored higher than men on both the OSCE and the platform predictor, with no detectable difference in prediction slope](amtes-sex-differences-osce-prediction.md) — related
