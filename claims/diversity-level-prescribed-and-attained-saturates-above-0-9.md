---
type: claim
title: Prescribed diversity levels are attained on the final groups up to targets of 0.9, but saturate between 0.87 and 0.90 beyond that
description: Prescribed diversity levels are attained on the final groups up to targets of 0.9, but saturate between 0.87 and 0.90 beyond that
id: diversity-level-prescribed-and-attained-saturates-above-0-9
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

# Prescribed diversity levels are attained on the final groups up to targets of 0.9, but saturate between 0.87 and 0.90 beyond that

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Across targets α ∈ {0.3, 0.5, 0.7, 0.9}, the achieved within-group variance share deviates from the target by at most 3 × 10−6 on the final groups. [→ Hucumenoglu 2026](#hucumenoglu-2026)
`q2 i?` At targets α ∈ {0.95, 1}, the achieved share saturates between 0.87 and 0.90, so the deployed allocation uses α = 0.9. [→ Hucumenoglu 2026 (2)](#hucumenoglu-2026-2)

## Evidence

### Hucumenoglu 2026

Hucumenoglu, E.; Chiu, C.-E.; Rainbow, E.; Akhtar, Z.; Jaimoukha, I.; Mandic, D.; and Mandic, D. P. (2026). Opposites Attract: Deep Graph Anticlustering for Fair Student Group Formation. arXiv preprint. https://arxiv.org/abs/2612.22471

`q2 · i?` · `design · r2`

Numerical evaluation of diversity control across targets α ∈ {0.3, 0.5, 0.7, 0.9}: achieved share "deviates from the target by at most 3 × 10−6" on the final groups, standard deviation below 10−5 across seeds.

> "the achieved within-group share of variance in the learned skill space, measured on the final groups, deviates from the target by at most 3 × 10−6, with a standard deviation below 10−5 across seeds"

### Hucumenoglu 2026 (2)

Hucumenoglu, E.; Chiu, C.-E.; Rainbow, E.; Akhtar, Z.; Jaimoukha, I.; Mandic, D.; and Mandic, D. P. (2026). Opposites Attract: Deep Graph Anticlustering for Fair Student Group Formation. arXiv preprint. https://arxiv.org/abs/2612.22471

`q2 · i?` · `design · r2`

Saturation experiment: at α ∈ {0.95, 1} the achieved share "saturates between 0.87 and 0.90" with standard deviation up to 0.05; the allocation therefore uses α = 0.9, the highest tested level attained within tolerance.

> "At α ∈ {0.95, 1},the achieved share saturates between 0.87 and 0.90 in theseexperiments, with a standard deviation of up to 0.05."

## Discussion


## Related Claims
- [Deep graph anticlustering reduces demographic imbalance relative to manual allocations by 64% (EIE) and 76% (EEE) on two retrospective cohorts](deep-graph-anticlustering-reduces-demographic-imbalance.md) — related
