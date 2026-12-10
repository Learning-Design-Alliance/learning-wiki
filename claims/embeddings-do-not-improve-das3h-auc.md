---
type: claim
title: Multidimensional embeddings did not provide richer feature representations for DAS3H, with d = 20 systematically worst
description: Multidimensional embeddings did not provide richer feature representations for DAS3H, with d = 20 systematically worst
id: embeddings-do-not-improve-das3h-auc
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
  - id: choﬃn-2019-2
    resource: "https://arxiv.org/abs/1905.06873"
    title: "Choﬃn, B., Popineau, F., Bourda, Y., & Vie, J.-J. (2019). DAS3H: Modeling Student Learning and Forgetting for Optimally Scheduling Distributed Practice of Skills. arXiv preprint. https://arxiv.org/abs/1905.06873"
    author: "Choﬃn, B., Popineau, F., Bourda, Y., & Vie, J.-J."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Multidimensional embeddings did not provide richer feature representations for DAS3H, with d = 20 systematically worst

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2019 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2022**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Using multidimensional embeddings and pairwise interactions gave no clear AUC benefit for DAS3H, contrary to the authors' expectations. [→ Choﬃn 2019](#choffin-2019)
`q2 i?` An embedding dimension of d = 20 was systematically worse or among the worst for DAS3H on every dataset, while d = 5 was sometimes better than d = 0. [→ Choﬃn 2019 (2)](#choffin-2019-2)

## Evidence

### Choﬃn 2019

Choﬃn, B., Popineau, F., Bourda, Y., & Vie, J.-J. (2019). DAS3H: Modeling Student Learning and Forgetting for Optimally Scheduling Distributed Practice of Skills. arXiv preprint. https://arxiv.org/abs/1905.06873

`q2 · i?` · `design · r2`

Comparison of DAS3H at embedding dimensions 0, 5 and 20 within the KTM framework across the three datasets; the article reports that "multidimensional embeddings ... did not seem to provide richer feature representations".

> "Using multidimensional embeddings, however, did not seem to provide richer feature representations, contrary to our expectations."

### Choﬃn 2019 (2)

Choﬃn, B., Popineau, F., Bourda, Y., & Vie, J.-J. (2019). DAS3H: Modeling Student Learning and Forgetting for Optimally Scheduling Distributed Practice of Skills. arXiv preprint. https://arxiv.org/abs/1905.06873

`q2 · i?` · `design · r2`

Embedding-dimension comparison for DAS3H reported in the discussion of Tables 2-4; d = 20 is "systematically worse or among the worst" on every dataset while d = 5 sometimes beats d = 0.

> "An embedding dimension of d = 20 is systematically worse or among the worst for DAS3H on every dataset, but with a smaller d = 5, the performance is sometimes better than with d = 0."

## Discussion


## Related Claims
- [DAS3H outperforms DASH, IRT, MIRTb, PFA and AFM in AUC and NLL on three real-world educational datasets](das3h-outperforms-edm-models-three-datasets.md) — related
- [DASH trained on item-level versus KC-level practice history shows comparable AUC on ASSISTments 2012-2013](dash-items-vs-kc-comparable-auc.md) — related
- [Replacing regular wins-and-attempts counts with time-window features consistently boosts DAS3H's AUC](time-window-features-boost-auc.md) — related
