---
type: claim
title: Join and Select extension methods require significantly longer fixation time and more fixations than the join and let query operators
description: Join and Select extension methods require significantly longer fixation time and more fixations than the join and let query operators
id: linq-join-select-methods-higher-fixation-load
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2021
sources:
  - id: jozsef-katona-2021
    resource: "https://doi.org/10.12700/aph.18.1.2021.1.12"
    title: "Jozsef Katona. (2021). Analyse the Readability of LINQ Code using an Eye-Tracking-based Evaluation. Acta Polytechnica Hungarica, Vol. 18, No. 1. https://doi.org/10.12700/aph.18.1.2021.1.12"
    author: Jozsef Katona
    q: 3
    i: 3
    kind: causal
    rigour: 1
---

# Join and Select extension methods require significantly longer fixation time and more fixations than the join and let query operators

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q3` · `i3` large
> **Currency** · newest study 2021 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i3` Average fixation time was significantly longer (r>=0.5) for Join (Mdn=30381 ms) and Select (Mdn=31864 ms) methods than join (Mdn=21786) and let (Mdn=26472) operators, and fixation amount significantly higher for Join (Mdn=70) and Select (Mdn=65) than join (Mdn=50) and let (Mdn=50). [→ Jozsef Katona 2021](#jozsef-katona-2021)

## Evidence

### Jozsef Katona 2021

Jozsef Katona. (2021). Analyse the Readability of LINQ Code using an Eye-Tracking-based Evaluation. Acta Polytechnica Hungarica, Vol. 18, No. 1. https://doi.org/10.12700/aph.18.1.2021.1.12

`q3 · i3` · `causal · r1`

AOI-level Wilcoxon comparisons (N=57) of paired operators and extension methods for complete fixation time; Join and Select methods showed large practical differences (r=0.661 and r=0.541) versus their query-operator equivalents.

> "with a marked effect (r≥0.5) the average fixation time was significantly (p<0.001) longer in the Join (Mdn=30381), Select (Mdn=31864) extension methods than in case of the join (Mdn=21786), let (Mdn=26472) query operators"

## Discussion


## Related Claims
- [Total fixation time is significantly longer on method syntax LINQ queries than query syntax queries](linq-method-syntax-longer-fixation-time.md) — related
- [The number of fixations is significantly higher on method syntax LINQ queries, indicating less efficient search and higher uncertainty](linq-method-syntax-more-fixations.md) — related
- [Average saccade duration is significantly shorter and average saccade distance significantly shorter for method syntax LINQ queries](linq-method-syntax-shorter-saccades.md) — related
- [Students determine results of LINQ query syntax queries significantly more accurately and faster than method syntax queries](linq-query-syntax-faster-more-accurate.md) — related
