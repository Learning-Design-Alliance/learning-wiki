---
type: claim
title: "IKT-3 has better average AUC and RMSE than well-known knowledge tracing models, including deep learning ones, across three public datasets, though AKT-R beats it on ASSISTments 2012"
description: "IKT-3 has better average AUC and RMSE than well-known knowledge tracing models, including deep learning ones, across three public datasets, though AKT-R beats it on ASSISTments 2012"
id: ikt-outperforms-kt-models-auc-rmse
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

# IKT-3 has better average AUC and RMSE than well-known knowledge tracing models, including deep learning ones, across three public datasets, though AKT-R beats it on ASSISTments 2012

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2022 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2025**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` IKT-3 achieves superior next-problem performance prediction (AUC and RMSE) than BIRT, PFA, BKT, DKT, DKT-DSC, DKVMN and AKT-R across ASSISTments 2009, ASSISTments 2012 and Algebra 2005-2006 datasets, except that AKT-R is better on ASSISTments 2012 in both AUC (0.777 against 0.767) and RMSE (0.409 against 0.413) and ties on Algebra RMSE (0.354). [→ Sein Minn 2021](#sein-minn-2021)

## Evidence

### Sein Minn 2021

Minn, S., Vie, J. J., Takeuchi, K., Kashima, H., & Zhu, F. (2022). Interpretable Knowledge Tracing: Simple and Efficient Student Modeling with Causal Relations. *Proceedings of the AAAI Conference on Artificial Intelligence*, 36(11), 12810-12818. https://doi.org/10.1609/aaai.v36i11.21560 (Read in an earlier version: https://arxiv.org/abs/2112.11209)

`q2 · i?` · `design · r2`

Five-fold cross-validated comparison on three public datasets (ASS-09, ASS-12, Algebra) reports IKT-3 average AUC 0.805 vs AKT-R 0.796, and "IKT-3 has superior performance than any other models tested in our experiments." Its RMSE is up to 2.84% better than AKT-R's (on ASS-09), but the article's own tables show AKT-R ahead on ASS-12 in both measures.

> "The results in Tables 3 and 4 demonstrate that IKT outperforms signiﬁcantly the well-known KT models in all tested datasets. IKT-3 has superior performance than any other models tested in our experiments."

## Discussion


## Related Claims
- [Adding ability profile yields only a mild AUC improvement (smaller than 1.4%) over skill mastery alone](ability-profile-mild-auc-improvement.md) — related
- [Under one standardised evaluation, most deep knowledge-tracing models published after the original DKT do not beat it, and a common KC-level evaluation shortcut inflates reported accuracy](newer-deep-kt-models-rarely-beat-dkt-standard-protocol.md) — related
- [Cross-validated LKT-LASSO logistic models retaining approximately 100 features outperformed DKT, SAKT, and IKT on all three tested datasets](lkt-search-outperforms-dkt-sakt-ikt.md) — related
- [AKT outperforms existing knowledge tracing methods on benchmark datasets in predicting future learner responses](akt-outperforms-kt-baselines-auc-benchmarks.md) — related
- [A knowledge-tracing model that treats a question's knowledge components as one set beat AKT, which repeats the question for each component, by most where questions carry several components](ktst-gains-largest-high-kc-ratio-datasets.md) — related
