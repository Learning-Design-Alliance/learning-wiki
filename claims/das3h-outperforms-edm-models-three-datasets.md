---
type: claim
title: DAS3H outperforms DASH, IRT, MIRTb, PFA and AFM in AUC and NLL on three real-world educational datasets
description: DAS3H outperforms DASH, IRT, MIRTb, PFA and AFM in AUC and NLL on three real-world educational datasets
id: das3h-outperforms-edm-models-three-datasets
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2019
recheck_by: 2022
sources:
  - id: choﬃn-2019
    resource: "https://arxiv.org/abs/1905.06873"
    title: "Choﬃn, B., Popineau, F., Bourda, Y., & Vie, J.-J. (2019). DAS3H: Modeling Student Learning and Forgetting for Optimally Scheduling Distributed Practice of Skills. arXiv preprint. https://arxiv.org/abs/1905.06873"
    author: "Choﬃn, B., Popineau, F., Bourda, Y., & Vie, J.-J."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# DAS3H outperforms DASH, IRT, MIRTb, PFA and AFM in AUC and NLL on three real-world educational datasets

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2019 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2022**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Across the assist12, bridge06 and algebra05 datasets, DAS3H achieved higher mean AUC and lower mean NLL than every compared model. [→ Choﬃn 2019](#choffin-2019)

## Evidence

### Choﬃn 2019

Choﬃn, B., Popineau, F., Bourda, Y., & Vie, J.-J. (2019). DAS3H: Modeling Student Learning and Forgetting for Optimally Scheduling Distributed Practice of Skills. arXiv preprint. https://arxiv.org/abs/1905.06873

`q2 · i?` · `design · r2`

Numerical comparison of student models via 5-fold cross-validation at the student level on assist12, bridge06 and algebra05, reporting mean AUC and NLL per model and embedding dimension in Tables 2-4; the article reports that "our model DAS3H outperforms all other models on every dataset".

> "Standard deviations over the 5 folds are also reported. We can see that our model DAS3H outperforms all other models on every dataset."

## Discussion


## Related Claims
- [Replacing regular wins-and-attempts counts with time-window features consistently boosts DAS3H's AUC](time-window-features-boost-auc.md) — related
- [DASH trained on item-level versus KC-level practice history shows comparable AUC on ASSISTments 2012-2013](dash-items-vs-kc-comparable-auc.md) — related
- [Which knowledge-tracing model predicts learner performance best depends on the data, with logistic regression leading on smaller datasets and very long learner histories and deep knowledge tracing on large or sequential ones](knowledge-tracing-model-choice-depends-on-dataset.md) — reports the opposite
- [Multidimensional embeddings did not provide richer feature representations for DAS3H, with d = 20 systematically worst](embeddings-do-not-improve-das3h-auc.md) — related
- [Estimating skill-specific practice-history parameters increases AUC by +0.03 to +0.04 over shared parameters](skill-specific-practice-parameters-increase-auc.md) — related
