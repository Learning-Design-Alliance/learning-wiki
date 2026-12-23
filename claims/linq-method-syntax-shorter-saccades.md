---
type: claim
title: Average saccade duration is significantly shorter and average saccade distance significantly shorter for method syntax LINQ queries
description: Average saccade duration is significantly shorter and average saccade distance significantly shorter for method syntax LINQ queries
id: linq-method-syntax-shorter-saccades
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

# Average saccade duration is significantly shorter and average saccade distance significantly shorter for method syntax LINQ queries

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q3` · `i3` large
> **Currency** · newest study 2021 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i3` Mean saccade duration was significantly shorter for method syntax (Mdn=185.57 ms) than query syntax (Mdn=210.09 ms), and saccade distance shorter for method syntax (M=194.16 px) than query syntax (M=207.27 px). [→ Jozsef Katona 2021](#jozsef-katona-2021)

## Evidence

### Jozsef Katona 2021

Jozsef Katona. (2021). Analyse the Readability of LINQ Code using an Eye-Tracking-based Evaluation. Acta Polytechnica Hungarica, Vol. 18, No. 1. https://doi.org/10.12700/aph.18.1.2021.1.12

`q3 · i3` · `causal · r1`

Saccade-duration analysis across AOIs in the 57-student study; method syntax saccades were "significantly shorter with a marked effect" (r=0.591), interpreted as greater task complexity. Saccade distance was also shorter for method syntax (t(56)=5.688, r=0.605).

> "a paired-samples Wilcoxon-test was used (T=32, Z =-6.312, p<0.001 (2-tailed), r=0.591), based on which it can be defined that the mean saccade duration mean was significantly shorter with a marked effect in case of the method syntax (Mdn=185.57) milliseconds than in case of the query syntax (Mdn=210.09) milliseconds."

## Discussion


## Related Claims
- [Join and Select extension methods require significantly longer fixation time and more fixations than the join and let query operators](linq-join-select-methods-higher-fixation-load.md) — related
- [Total fixation time is significantly longer on method syntax LINQ queries than query syntax queries](linq-method-syntax-longer-fixation-time.md) — related
- [The number of fixations is significantly higher on method syntax LINQ queries, indicating less efficient search and higher uncertainty](linq-method-syntax-more-fixations.md) — related
- [Students determine results of LINQ query syntax queries significantly more accurately and faster than method syntax queries](linq-query-syntax-faster-more-accurate.md) — related
- [No statistically significant differences in mean fixation duration across areas of interest, despite large differences in total fixation duration](no-mean-fixation-duration-differences-aois.md) — reports the opposite
