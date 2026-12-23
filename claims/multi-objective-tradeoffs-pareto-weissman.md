---
type: claim
title: Multi-objective evaluation exposed qualitatively distinct speed–compression trade-offs among team submissions
description: Multi-objective evaluation exposed qualitatively distinct speed–compression trade-offs among team submissions
id: multi-objective-tradeoffs-pareto-weissman
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: diogo-pratas-and-armando-j-pinho-2026
    resource: "https://arxiv.org/abs/2612.26780"
    title: "Diogo Pratas and Armando J. Pinho. (2026). Benchmark-oriented learning in an Algorithmic Information Theory course. A PREPRINT. https://arxiv.org/abs/2612.26780"
    author: Diogo Pratas and Armando J. Pinho
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: diogo-pratas-and-armando-j-pinho-2026-2
    resource: "https://arxiv.org/abs/2612.26780"
    title: "Diogo Pratas and Armando J. Pinho. (2026). Benchmark-oriented learning in an Algorithmic Information Theory course. A PREPRINT. https://arxiv.org/abs/2612.26780"
    author: Diogo Pratas and Armando J. Pinho
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Multi-objective evaluation exposed qualitatively distinct speed–compression trade-offs among team submissions

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` The fastest compressors generally produced larger outputs while stronger modelling reduced size at greater computational cost, so no single total ordering of technical quality was supported. [→ Diogo Pratas and Armando J. Pinho 2026](#diogo-pratas-and-armando-j-pinho-2026)
`q2 i?` Illustrative submissions embodied distinct engineering priorities: G7-V8 was extremely fast with a Weissman score of 7.057, while G7-V10 and G1-V25 achieved smaller sizes at higher total times. [→ Diogo Pratas and Armando J. Pinho 2026 (2)](#diogo-pratas-and-armando-j-pinho-2026-2)

## Evidence

### Diogo Pratas and Armando J. Pinho 2026

Diogo Pratas and Armando J. Pinho. (2026). Benchmark-oriented learning in an Algorithmic Information Theory course. A PREPRINT. https://arxiv.org/abs/2612.26780

`q2 · i?` · `design · r2`

Multi-objective analysis (Pareto frontiers over total execution time and bits per byte) of benchmark results in the case-study data. The text states faster compressors "generally produced larger outputs" and that Pareto analysis identified non-dominated solutions rather than a universal winner. Descriptive, no effect size.

> "The fastest compressors generally produced larger outputs, while stronger modelling reduced size at the cost of greater computational expense. The Pareto representation made this structure explicit by identifying non-dominated solutions rather than declaring a universal winner."

### Diogo Pratas and Armando J. Pinho 2026 (2)

Diogo Pratas and Armando J. Pinho. (2026). Benchmark-oriented learning in an Algorithmic Information Theory course. A PREPRINT. https://arxiv.org/abs/2612.26780

`q2 · i?` · `design · r2`

Illustrative results table (Table 3) reproducing three team-identified submissions from the technical benchmark record: G7-V8 (b/B 6.467, total time 0.13 s, Weissman 7.057), G7-V10 (4.557, 14.88 s, 0.442), G1-V25 (4.585, 238.42 s, 0.222). The article states these solutions "are not interchangeable".

> "G7-V8 was extremely fast and achieved the highest Weissman score among the team-identified submissions present in the upper ranking. G7-V10 produced a much smaller representation with a higher but still moderate total time;"

## Discussion


## Related Claims
- [Hidden paired test data distinguished instance-specific optimisation from transferable modelling, as shown by the pseudorandom file pair](hidden-tests-instance-vs-transfer.md) — related
- [Versioned benchmark submissions made iterative technical development visible in a master's data compression course](versioned-submissions-visible-iteration.md) — related
- [The set of Pareto-optimal solutions changed between training and test partitions, making generalisation observable](pareto-set-changed-training-test.md) — related
