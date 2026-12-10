---
type: claim
title: DASH trained on item-level versus KC-level practice history shows comparable AUC on ASSISTments 2012-2013
description: DASH trained on item-level versus KC-level practice history shows comparable AUC on ASSISTments 2012-2013
id: dash-items-vs-kc-comparable-auc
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

# DASH trained on item-level versus KC-level practice history shows comparable AUC on ASSISTments 2012-2013

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2019 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2022**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On the single-KC ASSISTments 2012-2013 dataset, DASH [items] and DASH [KC] achieved comparable AUC across embedding dimensions 0, 5 and 20. [→ Choﬃn 2019](#choffin-2019)

## Evidence

### Choﬃn 2019

Choﬃn, B., Popineau, F., Bourda, Y., & Vie, J.-J. (2019). DAS3H: Modeling Student Learning and Forgetting for Optimally Scheduling Distributed Practice of Skills. arXiv preprint. https://arxiv.org/abs/1905.06873

`q2 · i?` · `design · r2`

Comparison on ASSISTments 2012-2013, which has only single-KC items, of two DASH formulations considering the temporal distribution and outcomes of past practice on the items versus on the KCs, across d = 0, 5 and 20; the article reports "comparable performance".

> "Detailed results can be found in Table 6. We see that DASH [items] and DASH [KC] have comparable performance."

## Discussion


## Related Claims
- [DAS3H outperforms DASH, IRT, MIRTb, PFA and AFM in AUC and NLL on three real-world educational datasets](das3h-outperforms-edm-models-three-datasets.md) — related
- [Which knowledge-tracing model predicts learner performance best depends on the data, with logistic regression leading on smaller datasets and very long learner histories and deep knowledge tracing on large or sequential ones](knowledge-tracing-model-choice-depends-on-dataset.md) — related
- [Expert-designed knowledge-component models add little to the accuracy of logistic-regression learner models on most tutoring datasets](expert-kc-models-add-little-to-performance-prediction.md) — related
- [Multidimensional embeddings did not provide richer feature representations for DAS3H, with d = 20 systematically worst](embeddings-do-not-improve-das3h-auc.md) — related
