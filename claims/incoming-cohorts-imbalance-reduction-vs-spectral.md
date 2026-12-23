---
type: claim
title: "On the incoming 2026/27 cohorts, the deployed allocation reduces demographic imbalance relative to the spectral stage it replaces by 22% and 38%"
description: "On the incoming 2026/27 cohorts, the deployed allocation reduces demographic imbalance relative to the spectral stage it replaces by 22% and 38%"
id: incoming-cohorts-imbalance-reduction-vs-spectral
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: hucumenoglu-2026
    resource: "https://arxiv.org/abs/2612.22471"
    title: "Hucumenoglu, E.; Chiu, C.-E.; Rainbow, E.; Akhtar, Z.; Jaimoukha, I.; Mandic, D.; and Mandic, D. P. (2026). Opposites Attract: Deep Graph Anticlustering for Fair Student Group Formation. arXiv preprint. https://arxiv.org/abs/2612.22471"
    author: Hucumenoglu, E.; Chiu, C.-E.; Rainbow, E.; Akhtar, Z.; Jaimoukha, I.; Mandic, D.; and Mandic, D. P.
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: hucumenoglu-2026-2
    resource: "https://arxiv.org/abs/2612.22471"
    title: "Hucumenoglu, E.; Chiu, C.-E.; Rainbow, E.; Akhtar, Z.; Jaimoukha, I.; Mandic, D.; and Mandic, D. P. (2026). Opposites Attract: Deep Graph Anticlustering for Fair Student Group Formation. arXiv preprint. https://arxiv.org/abs/2612.22471"
    author: Hucumenoglu, E.; Chiu, C.-E.; Rainbow, E.; Akhtar, Z.; Jaimoukha, I.; Mandic, D.; and Mandic, D. P.
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# On the incoming 2026/27 cohorts, the deployed allocation reduces demographic imbalance relative to the spectral stage it replaces by 22% and 38%

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` The provisional allocation for the incoming EIE and EEE cohorts reduces demographic imbalance relative to the spectral stage by 22% and 38%. [→ Hucumenoglu 2026](#hucumenoglu-2026)
`q2 i?` Within-group pairwise-distance distributions deviate from between-group distributions by at most 0.06 cumulative share, versus 0.10 and 0.09 for the spectral stage. [→ Hucumenoglu 2026 (2)](#hucumenoglu-2026-2)

## Evidence

### Hucumenoglu 2026

Hucumenoglu, E.; Chiu, C.-E.; Rainbow, E.; Akhtar, Z.; Jaimoukha, I.; Mandic, D.; and Mandic, D. P. (2026). Opposites Attract: Deep Graph Anticlustering for Fair Student Group Formation. arXiv preprint. https://arxiv.org/abs/2612.22471

`q2 · i?` · `design · r2`

Numerical result on the incoming EIE (N=78) and EEE (N=93) cohorts shown in Figure 2b: the deployed provisional allocation reduces imbalance of "the spectral stage it replaces by 22% and 38%".

> "the provisional allocation, produced for the deployment described below, reduces the demographic imbalance of the spectral stage it replaces by 22% and 38%."

### Hucumenoglu 2026 (2)

Hucumenoglu, E.; Chiu, C.-E.; Rainbow, E.; Akhtar, Z.; Jaimoukha, I.; Mandic, D.; and Mandic, D. P. (2026). Opposites Attract: Deep Graph Anticlustering for Fair Student Group Formation. arXiv preprint. https://arxiv.org/abs/2612.22471

`q2 · i?` · `design · r2`

Numerical comparison of skill-space spread on the incoming cohorts (Figures 2d, 2e): the framework's within-group distance distributions stay closer to the between-group distributions than the spectral baseline's (max deviation 0.06 versus 0.10 and 0.09).

> "Figures 2d and 2e showthatthedistributionofthepairwisedistanceswithinthe formed groups deviates from the distribution across groups by at most 0.06 in cumulative share, against 0.10 and 0.09 for the spectral stage"

## Discussion


## Related Claims
- [Deep graph anticlustering reduces demographic imbalance relative to manual allocations by 64% (EIE) and 76% (EEE) on two retrospective cohorts](deep-graph-anticlustering-reduces-demographic-imbalance.md) — related
- [Two-stage baselines reach higher raw diversity than the joint methods but reduce demographic imbalance far less, indicating fairness must enter the objective](fairness-does-not-follow-from-diversity-maximisation.md) — related
