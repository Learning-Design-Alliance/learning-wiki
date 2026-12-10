---
type: claim
title: PSI-KT achieves the most favorable cost-accuracy trade-off in continual learning, requiring the least retraining time while retaining the best accuracy
description: PSI-KT achieves the most favorable cost-accuracy trade-off in continual learning, requiring the least retraining time while retaining the best accuracy
id: psi-kt-continual-learning-scalability
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2024
recheck_by: 2027
sources:
  - id: zhou-et-al-2024
    resource: "https://arxiv.org/abs/2403.13179"
    title: "Hanqi Zhou, Robert Bamler, Charley M. Wu, & Álvaro Tejero-Cantero. (2024). Predictive, Scalable and Interpretable Knowledge Tracing on Structured Domains. Published as a conference paper at ICLR 2024. https://arxiv.org/abs/2403.13179"
    author: "Hanqi Zhou, Robert Bamler, Charley M. Wu, & Álvaro Tejero-Cantero"
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# PSI-KT achieves the most favorable cost-accuracy trade-off in continual learning, requiring the least retraining time while retaining the best accuracy

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` When models are iteratively updated with one new interaction per learner, PSI-KT requires the least retraining time and retains the best prediction accuracy among compared models. [→ Zhou et al. 2024](#zhou-et-al-2024)

## Evidence

### Zhou et al. 2024

Hanqi Zhou, Robert Bamler, Charley M. Wu, & Álvaro Tejero-Cantero. (2024). Predictive, Scalable and Interpretable Knowledge Tracing on Structured Domains. Published as a conference paper at ICLR 2024. https://arxiv.org/abs/2403.13179

`q2 · i?` · `design · r2`

Continual-learning experiment in which each model is initially trained on 10 interactions from 100 learners and then incrementally given one new data point per learner. Figure 3 shows "PSI-KT requires the least retraining time, retains the best prediction accuracy, and thus achieves the most favorable cost-accuracy trade-off".

> "Figure 3 shows PSI-KT requires the least retraining time, retains the best prediction accuracy, and thus achieves the most favorable cost-accuracy trade-off (details in Appendix A.5.3)."

## Discussion


## Related Claims
- [PSI-KT generalizes better to unseen learners than baselines, except on Junyi15 with fine-tuning](psi-kt-between-learner-generalization.md) — related
- [PSI-KT achieves robustly higher within-learner prediction accuracy than baselines on three online-learning datasets, except in the largest cohorts](psi-kt-superior-within-learner-prediction.md) — related
- [PSI-KT's inferred cognitive traits forecast interpretable behavioral outcomes, personalizing the rate of forgetting and predicting initial performance on novel KCs](psi-kt-traits-forecast-behavioral-outcomes.md) — related
