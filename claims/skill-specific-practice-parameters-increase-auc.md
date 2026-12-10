---
type: claim
title: Estimating skill-specific practice-history parameters increases AUC by +0.03 to +0.04 over shared parameters
description: Estimating skill-specific practice-history parameters increases AUC by +0.03 to +0.04 over shared parameters
id: skill-specific-practice-parameters-increase-auc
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

# Estimating skill-specific practice-history parameters increases AUC by +0.03 to +0.04 over shared parameters

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2019 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2022**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` DAS3H, whose temporal parameters differ per skill, achieved higher AUC than DAS3H1p, which shares the same parameters across skills within a time window, with an AUC gain between +0.03 and +0.04. [→ Choﬃn 2019](#choffin-2019)

## Evidence

### Choﬃn 2019

Choﬃn, B., Popineau, F., Bourda, Y., & Vie, J.-J. (2019). DAS3H: Modeling Student Learning and Forgetting for Optimally Scheduling Distributed Practice of Skills. arXiv preprint. https://arxiv.org/abs/1905.06873

`q2 · i?` · `associational · r2`

Comparison of DAS3H with DAS3H1p, a version in which all skills share the same parameters inside a given time window, reported in Table 5 across the three datasets; the article reports that "using diﬀerent parameters for diﬀerent skills in hθ increases AUC performance".

> "They show that using diﬀerent parameters for diﬀerent skills in hθ increases AUC performance. The AUC gain varies be- tween +0.03 and +0.04."

## Discussion


## Related Claims
- [DAS3H outperforms DASH, IRT, MIRTb, PFA and AFM in AUC and NLL on three real-world educational datasets](das3h-outperforms-edm-models-three-datasets.md) — related
- [Replacing regular wins-and-attempts counts with time-window features consistently boosts DAS3H's AUC](time-window-features-boost-auc.md) — related
