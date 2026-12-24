---
type: claim
title: "Adding ability profile yields only a mild AUC improvement (smaller than 1.4%) over skill mastery alone"
description: "Adding ability profile yields only a mild AUC improvement (smaller than 1.4%) over skill mastery alone"
id: ability-profile-mild-auc-improvement
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-24
evidence_strength: weak
newest_evidence: 2022
recheck_by: 2025
sources:
  - id: sein-minn-2021
    resource: "https://doi.org/10.1609/aaai.v36i11.21560"
    title: "Minn, S., Vie, J. J., Takeuchi, K., Kashima, H., & Zhu, F. (2022). Interpretable Knowledge Tracing: Simple and Efficient Student Modeling with Causal Relations. *Proceedings of the AAAI Conference on Artificial Intelligence*, 36(11), 12810-12818. https://doi.org/10.1609/aaai.v36i11.21560 (Read in an earlier version: https://arxiv.org/abs/2112.11209)"
    author: "Minn, S., Vie, J. J., Takeuchi, K., Kashima, H., & Zhu, F."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Adding ability profile yields only a mild AUC improvement (smaller than 1.4%) over skill mastery alone

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2022 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2025**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Moving from IKT-1 (skill ID, skill mastery) to IKT-2 (adding ability profile) improves AUC by less than 1.4% across the three datasets. [→ Sein Minn 2021](#sein-minn-2021)

## Evidence

### Sein Minn 2021

Minn, S., Vie, J. J., Takeuchi, K., Kashima, H., & Zhu, F. (2022). Interpretable Knowledge Tracing: Simple and Efficient Student Modeling with Causal Relations. *Proceedings of the AAAI Conference on Artificial Intelligence*, 36(11), 12810-12818. https://doi.org/10.1609/aaai.v36i11.21560 (Read in an earlier version: https://arxiv.org/abs/2112.11209)

`q2 · i?` · `design · r2`

Ablation study (Table 5) reports IKT-1 AUC 0.705/0.690/0.731 and IKT-2 AUC 0.715/0.696/0.734 on ASS-09, ASS-12 and Algebra. The article states "Ability proﬁle results in a mild improvement in AUC smaller than 1.4% between IKT-1 to IKT-2."

> "Ability proﬁle results in a mild improvement in AUC smaller than 1.4% between IKT-1 to IKT-2."

## Discussion


## Related Claims
- [Problem difficulty is the most influential feature for knowledge tracing prediction in an ablation of the IKT model, raising AUC by roughly 10% to 15% when added](problem-difficulty-most-influential-kt-feature.md) — related
- [IKT-3 has better average AUC and RMSE than well-known knowledge tracing models, including deep learning ones, across three public datasets, though AKT-R beats it on ASSISTments 2012](ikt-outperforms-kt-models-auc-rmse.md) — related
- [Adding k-means-compressed problem-difficulty-level intercepts raised the ASSISTments stepwise model's cross-validated AUC by about .06](difficulty-level-compression-assistments-auc-gain.md) — related
