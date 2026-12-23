---
type: claim
title: "In a machine-learning model of self-rated user experience, conversational agents and adaptive feedback together contributed more than the sum of each alone"
description: "In a machine-learning model of self-rated user experience, conversational agents and adaptive feedback together contributed more than the sum of each alone"
id: ml-ca-af-synergy-ux-prediction
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: ru-chen-jin-zhang-2026
    resource: "https://doi.org/10.1038/s41598-026-41429-y"
    title: "Ru Chen & Jin Zhang. (2026). Modelling the impact of interactive interface features on user experience in artificial intelligence driven digital learning systems. Scientific Reports. https://doi.org/10.1038/s41598-026-41429-y"
    author: "Ru Chen & Jin Zhang"
    q: 2
    i: "?"
    kind: causal
    rigour: 2
  - id: ru-chen-jin-zhang-2026-2
    resource: "https://doi.org/10.1038/s41598-026-41429-y"
    title: "Ru Chen & Jin Zhang. (2026). Modelling the impact of interactive interface features on user experience in artificial intelligence driven digital learning systems. Scientific Reports. https://doi.org/10.1038/s41598-026-41429-y"
    author: "Ru Chen & Jin Zhang"
    q: 2
    i: "?"
    kind: causal
    rigour: "?"
---

# In a machine-learning model of self-rated user experience, conversational agents and adaptive feedback together contributed more than the sum of each alone

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person
> **Design limits** · Ru Chen & Jin Zhang 2026: the intervention came bundled with another change (read from the study by two models, 2026-12-23)

## Subclaims
`q2 i?` Feature selection identified the strongest pairwise interaction between Conversational Agents and Adaptive Feedback in predicting the composite of self-rated user experience (SHAP interaction value = 0.087). [→ Ru Chen & Jin Zhang 2026](#ru-chen-jin-zhang-2026)
`q2 i?` The machine-learning model identified nonlinear relationships and achieved a predictive R² of 0.849 for the composite UX score. [→ Ru Chen & Jin Zhang 2026 (2)](#ru-chen-jin-zhang-2026-2)

## Evidence

### Ru Chen & Jin Zhang 2026

Ru Chen & Jin Zhang. (2026). Modelling the impact of interactive interface features on user experience in artificial intelligence driven digital learning systems. Scientific Reports. https://doi.org/10.1038/s41598-026-41429-y

`q2 · i?` · `causal · r2`

Machine-learning feature-selection analysis of user-interaction data from the experiment. The article reports "synergistic effects between CA and Adaptive Feedback (AF) (SHAP interaction value = 0.087)"; no standardised effect size is printed for this finding, and no two conditions differ only in having both features together.

> "The FS method revealed synergistic effects between CA and Adaptive Feedback (AF) (SHAP interaction value = 0.087)."

### Ru Chen & Jin Zhang 2026 (2)

Ru Chen & Jin Zhang. (2026). Modelling the impact of interactive interface features on user experience in artificial intelligence driven digital learning systems. Scientific Reports. https://doi.org/10.1038/s41598-026-41429-y

`q2 · i?` · `causal · r?`

Machine-learning validation of the LMEM results. The article states the model identified "nonlinear relationships and achieving a predictive R² of 0.849 for the composite UX score"; R² is not treated as a standardised effect size here.

> "ML validated these empirical results, identifying nonlinear relationships and achieving a predictive R² of 0.849 for the composite UX score."

## Discussion


## Related Claims
- [Feature-based model predictive power derives from a large and varied set of features rather than a few dominant variables](feature-importance-spread-across-many-features.md) — related
- [Local explanations from SHAP and LIME show feature contributions but do not indicate whether a feature value should be increased or decreased to improve the prediction.](local-explanations-lack-directional-guidance.md) — related
- [The review reports that user studies on personality-adapted conversational agent feedback yielded two algorithms refined after a teacher study](personality-adapted-feedback-algorithms.md) — related
