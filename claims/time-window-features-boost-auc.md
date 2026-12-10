---
type: claim
title: "Replacing regular wins-and-attempts counts with time-window features consistently boosts DAS3H's AUC"
description: "Replacing regular wins-and-attempts counts with time-window features consistently boosts DAS3H's AUC"
id: time-window-features-boost-auc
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
    kind: associational
    rigour: 2
---

# Replacing regular wins-and-attempts counts with time-window features consistently boosts DAS3H's AUC

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2019 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2022**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In ablation tests on all three datasets, using time-window features for wins and attempts instead of regular counts raised mean AUC. [→ Choﬃn 2019](#choffin-2019)

## Evidence

### Choﬃn 2019

Choﬃn, B., Popineau, F., Bourda, Y., & Vie, J.-J. (2019). DAS3H: Modeling Student Learning and Forgetting for Optimally Scheduling Distributed Practice of Skills. arXiv preprint. https://arxiv.org/abs/1905.06873

`q2 · i?` · `associational · r2`

Ablation tests on the three datasets in which the time module hθ was replaced with PFA-style wins-and-fails counts; results plotted in Figure 1 with mean and standard deviations over 5 folds, showing time-window features "consistently boosts the AUC of the model".

> "We chose an embedding dimension d = 0 since it was in general the best on the previous experiments. We observe that using time window features consistently boosts the AUC of the model."

## Discussion


## Related Claims
- [DAS3H outperforms DASH, IRT, MIRTb, PFA and AFM in AUC and NLL on three real-world educational datasets](das3h-outperforms-edm-models-three-datasets.md) — related
- [Fitted DAS3H forgetting rates differ across skills: an exponents KC decays more than twice as fast as a shading KC](skill-specific-forgetting-rates-differ.md) — related
- [Estimating skill-specific practice-history parameters increases AUC by +0.03 to +0.04 over shared parameters](skill-specific-practice-parameters-increase-auc.md) — related
- [Multidimensional embeddings did not provide richer feature representations for DAS3H, with d = 20 systematically worst](embeddings-do-not-improve-das3h-auc.md) — related
