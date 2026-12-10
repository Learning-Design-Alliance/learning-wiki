---
type: claim
title: "Fitted DAS3H forgetting rates differ across skills: an exponents KC decays more than twice as fast as a shading KC"
description: "Fitted DAS3H forgetting rates differ across skills: an exponents KC decays more than twice as fast as a shading KC"
id: skill-specific-forgetting-rates-differ
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: weak
newest_evidence: 2019
sources:
  - id: choﬃn-2019
    resource: "https://arxiv.org/abs/1905.06873"
    title: "Choﬃn, B., Popineau, F., Bourda, Y., & Vie, J.-J. (2019). DAS3H: Modeling Student Learning and Forgetting for Optimally Scheduling Distributed Practice of Skills. arXiv preprint. https://arxiv.org/abs/1905.06873"
    author: "Choﬃn, B., Popineau, F., Bourda, Y., & Vie, J.-J."
    q: 1
    i: "?"
    kind: design
    rigour: 2
  - id: choﬃn-2019-2
    resource: "https://arxiv.org/abs/1905.06873"
    title: "Choﬃn, B., Popineau, F., Bourda, Y., & Vie, J.-J. (2019). DAS3H: Modeling Student Learning and Forgetting for Optimally Scheduling Distributed Practice of Skills. arXiv preprint. https://arxiv.org/abs/1905.06873"
    author: "Choﬃn, B., Popineau, F., Bourda, Y., & Vie, J.-J."
    q: 1
    i: "?"
    kind: design
    rigour: 2
---

# Fitted DAS3H forgetting rates differ across skills: an exponents KC decays more than twice as fast as a shading KC

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q1`
> **Currency** · newest study 2019 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q1 i?` For a shading skill in Algebra I 2005-2006, correctness probability decreased by 1.15% when a win left a time window. [→ Choﬃn 2019](#choffin-2019)
`q1 i?` For the exponents KC, correctness probability decreased by 2.74% when a win left a time window, more than double the shading skill's decrease. [→ Choﬃn 2019 (2)](#choffin-2019-2)

## Evidence

### Choﬃn 2019

Choﬃn, B., Popineau, F., Bourda, Y., & Vie, J.-J. (2019). DAS3H: Modeling Student Learning and Forgetting for Optimally Scheduling Distributed Practice of Skills. arXiv preprint. https://arxiv.org/abs/1905.06873

`q1 · i?` · `design · r2`

Illustrative analysis of fitted DAS3H forgetting-curve slopes on Algebra I 2005-2006, computed as the average decrease in correctness probability when a win leaves a time window; the shading skill shows a decrease "by 1.15%".

> "in average and everything else being equal, the probability of correctness for an item involving this skill decreases by 1.15% when a single “win” leaves a time window."

### Choﬃn 2019 (2)

Choﬃn, B., Popineau, F., Bourda, Y., & Vie, J.-J. (2019). DAS3H: Modeling Student Learning and Forgetting for Optimally Scheduling Distributed Practice of Skills. arXiv preprint. https://arxiv.org/abs/1905.06873

`q1 · i?` · `design · r2`

Same model-derived analysis for the exponents KC of Algebra I 2005-2006, which the authors call "more diﬃcult to remember as time goes by"; its correctness probability decreases by 2.74% when a win leaves a time window, more than double the shading skill's amount.

> "On the contrary, the skill concerning the application of exponents is more diﬃcult to remember as time goes by: for this KC, the correctness probability de- creases by 2.74% when a win leaves a time window."

## Discussion


## Related Claims
- [Replacing regular wins-and-attempts counts with time-window features consistently boosts DAS3H's AUC](time-window-features-boost-auc.md) — related
- [Models able to weight performance by recency fit better on the Assistments and KDD datasets, without explicit memory-decay terms being necessary](recency-weighting-models-better-assistments-kdd.md) — related
