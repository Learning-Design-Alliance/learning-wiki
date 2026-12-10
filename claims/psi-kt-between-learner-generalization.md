---
type: claim
title: PSI-KT generalizes better to unseen learners than baselines, except on Junyi15 with fine-tuning
description: PSI-KT generalizes better to unseen learners than baselines, except on Junyi15 with fine-tuning
id: psi-kt-between-learner-generalization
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

# PSI-KT generalizes better to unseen learners than baselines, except on Junyi15 with fine-tuning

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Tested on 100 out-of-sample learners, PSI-KT shows overall superior between-learner generalization across datasets and conditions, with the exception of Junyi15 under fine-tuning. [→ Zhou et al. 2024](#zhou-et-al-2024)

## Evidence

### Zhou et al. 2024

Hanqi Zhou, Robert Bamler, Charley M. Wu, & Álvaro Tejero-Cantero. (2024). Predictive, Scalable and Interpretable Knowledge Tracing on Structured Domains. Published as a conference paper at ICLR 2024. https://arxiv.org/abs/2403.13179

`q2 · i?` · `design · r2`

Evaluation on 100 out-of-sample learners reported in Table 2, with an optional fine-tuning condition updating parameters on 10-point histories from the unseen learners. "PSI-KT shows overall superior generalization except on Junyi15 (when fine-tuning)".

> "The between-learner generalization accuracy of the models above, when tested on 100 out-of-sample learners, is shown in Table 2, where fine-tuning indicates that parameters were updated using (10-point) learning histories from the unseen learners. PSI-KT shows overall superior generalization except on Junyi15 (when fine-tuning)."

## Discussion


## Related Claims
- [PSI-KT achieves robustly higher within-learner prediction accuracy than baselines on three online-learning datasets, except in the largest cohorts](psi-kt-superior-within-learner-prediction.md) — related
- [Fine-tuned LLaMA NTKT models outperform deep learning KT baselines on the Eedi dataset, exceeding 10 percentage points in AUC over the best baseline](ntkt-outperforms-kt-baselines-edi.md) — related
- [PSI-KT achieves the most favorable cost-accuracy trade-off in continual learning, requiring the least retraining time while retaining the best accuracy](psi-kt-continual-learning-scalability.md) — related
