---
type: claim
title: "Problem difficulty is the most influential feature for knowledge tracing prediction in an ablation of the IKT model, raising AUC by roughly 10% to 15% when added"
description: "Problem difficulty is the most influential feature for knowledge tracing prediction in an ablation of the IKT model, raising AUC by roughly 10% to 15% when added"
id: problem-difficulty-most-influential-kt-feature
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-24
evidence_strength: moderate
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

# Problem difficulty is the most influential feature for knowledge tracing prediction in an ablation of the IKT model, raising AUC by roughly 10% to 15% when added

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2022 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2025**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Adding ability profile and problem difficulty to skill mastery (IKT-1 to IKT-3) increases AUC by around 11.2% to 15.7% across datasets, e.g. from 0.731 to 0.846 in Algebra; nearly all of it comes with problem difficulty (IKT-2 to IKT-3: 0.715 to 0.797, 0.696 to 0.767 and 0.734 to 0.846). [→ Sein Minn 2021](#sein-minn-2021)

## Evidence

### Sein Minn 2021

Minn, S., Vie, J. J., Takeuchi, K., Kashima, H., & Zhu, F. (2022). Interpretable Knowledge Tracing: Simple and Efficient Student Modeling with Causal Relations. *Proceedings of the AAAI Conference on Artificial Intelligence*, 36(11), 12810-12818. https://doi.org/10.1609/aaai.v36i11.21560 (Read in an earlier version: https://arxiv.org/abs/2112.11209)

`q2 · i?` · `design · r2`

Ablation study on three datasets comparing IKT-1 (skill ID, skill mastery), IKT-2 (adds ability profile) and IKT-3 (adds problem difficulty) in AUC and RMSE. The article states "the problem difﬁculty factor is the most inﬂuential factor to student performance prediction."

> "We can also see that the problem difﬁculty factor is the most inﬂuential factor to student performance prediction. When we apply problem difﬁculty to IKT-3, it increases around 11.2% to 15.7% in AUC (e.g. 0.731 AUC in IKT-1 to 0.846 IKT-3 in Algebra)"

## Discussion


## Related Claims
- [Adding ability profile yields only a mild AUC improvement (smaller than 1.4%) over skill mastery alone](ability-profile-mild-auc-improvement.md) — related
- [Adding k-means-compressed problem-difficulty-level intercepts raised the ASSISTments stepwise model's cross-validated AUC by about .06](difficulty-level-compression-assistments-auc-gain.md) — related
- [Bayesian knowledge tracing extended with problem difficulty, student ability or skill discovery predicts student answers within 0.04 AUC of the best published model on seven of eight datasets](bkt-extensions-close-to-state-of-art-auc.md) — related
