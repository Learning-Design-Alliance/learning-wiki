---
type: claim
title: PSI-KT achieves robustly higher within-learner prediction accuracy than baselines on three online-learning datasets, except in the largest cohorts
description: PSI-KT achieves robustly higher within-learner prediction accuracy than baselines on three online-learning datasets, except in the largest cohorts
id: psi-kt-superior-within-learner-prediction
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

# PSI-KT achieves robustly higher within-learner prediction accuracy than baselines on three online-learning datasets, except in the largest cohorts

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Training on 10 interactions from up to 1000 learners and predicting the next 10 interactions, PSI-KT's within-learner prediction performance is robustly above baselines on all three datasets except the largest Junyi15 cohorts, where all deep learning models perform similarly. [→ Zhou et al. 2024](#zhou-et-al-2024)

## Evidence

### Zhou et al. 2024

Hanqi Zhou, Robert Bamler, Charley M. Wu, & Álvaro Tejero-Cantero. (2024). Predictive, Scalable and Interpretable Knowledge Tracing on Structured Domains. Published as a conference paper at ICLR 2024. https://arxiv.org/abs/2403.13179

`q2 · i?` · `design · r2`

Computational evaluation on three public online-learning datasets (Assist12, Assist17, Junyi15), training on 10 interactions from up to 1000 learners and predicting the next 10 interactions. Figure 2 shows PSI-KT's within-learner prediction performance is "robustly above baselines for all but the largest cohorts (>60k learners, Junyi15)".

> "Figure 2 shows that PSI-KT's within-learner prediction performance is robustly above baselines for all but the largest cohorts (>60k learners, Junyi15), where all deep learning models perform similarly."

## Discussion


## Related Claims
- [PSI-KT generalizes better to unseen learners than baselines, except on Junyi15 with fine-tuning](psi-kt-between-learner-generalization.md) — related
- [PSI-KT achieves the most favorable cost-accuracy trade-off in continual learning, requiring the least retraining time while retaining the best accuracy](psi-kt-continual-learning-scalability.md) — related
- [GRATE outperforms state-of-the-art knowledge tracing baselines in student performance prediction on three real-world datasets](grate-outperforms-kt-baselines-performance-prediction.md) — related
- [Under one standardised evaluation, most deep knowledge-tracing models published after the original DKT do not beat it, and a common KC-level evaluation shortcut inflates reported accuracy](newer-deep-kt-models-rarely-beat-dkt-standard-protocol.md) — related
