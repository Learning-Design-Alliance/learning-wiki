---
type: claim
title: The set of Pareto-optimal solutions changed between training and test partitions, making generalisation observable
description: The set of Pareto-optimal solutions changed between training and test partitions, making generalisation observable
id: pareto-set-changed-training-test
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
---

# The set of Pareto-optimal solutions changed between training and test partitions, making generalisation observable

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Across the benchmark, the exact set of Pareto-optimal compressors differed between the public training and hidden test partitions, with some methods changing relative position when the data changed. [→ Diogo Pratas and Armando J. Pinho 2026](#diogo-pratas-and-armando-j-pinho-2026)

## Evidence

### Diogo Pratas and Armando J. Pinho 2026

Diogo Pratas and Armando J. Pinho. (2026). Benchmark-oriented learning in an Algorithmic Information Theory course. A PREPRINT. https://arxiv.org/abs/2612.26780

`q2 · i?` · `design · r2`

Benchmark comparison of Pareto frontiers over total execution time and bits per byte across the public and hidden partitions in the case-study data. The text reports the "exact set of Pareto-optimal solutions changed between training and test" while the general pattern remained. Descriptive result, no effect size.

> "The complete benchmark showed that the exact set of Pareto-optimal solutions changed between training and test. The general pattern of speed and compression remained, but some methods changed relative position when the data changed."

## Discussion


## Related Claims
- [Hidden paired test data distinguished instance-specific optimisation from transferable modelling, as shown by the pseudorandom file pair](hidden-tests-instance-vs-transfer.md) — related
- [Multi-objective evaluation exposed qualitatively distinct speed–compression trade-offs among team submissions](multi-objective-tradeoffs-pareto-weissman.md) — related
- [Evolved multi-gene GP solutions exhibit an accuracy-complexity trade-off with a non-dominated Pareto front](mggp-pareto-accuracy-complexity-tradeoff.md) — related
- [Versioned benchmark submissions made iterative technical development visible in a master's data compression course](versioned-submissions-visible-iteration.md) — related
