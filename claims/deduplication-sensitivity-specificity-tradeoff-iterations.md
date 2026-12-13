---
type: claim
title: "Iterative development revealed a sensitivity-specificity trade-off: the most sensitive iteration (95.7%) produced false positives, so the 100%-specific fourth iteration was preferred"
description: "Iterative development revealed a sensitivity-specificity trade-off: the most sensitive iteration (95.7%) produced false positives, so the 100%-specific fourth iteration was preferred"
id: deduplication-sensitivity-specificity-tradeoff-iterations
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-13
evidence_strength: moderate
newest_evidence: 2014
recheck_by: 2017
sources:
  - id: rathbone-j-2014
    resource: "https://doi.org/10.1186/2046-4053-4-6"
    title: "Rathbone J, Carter M, Hoffmann T, Glasziou P. (2014). Better duplicate detection for systematic reviewers: evaluation of Systematic Review Assistant-Deduplication Module. Systematic Reviews 2014, 4:6. https://doi.org/10.1186/2046-4053-4-6"
    author: Rathbone J, Carter M, Hoffmann T, Glasziou P.
    q: 2
    i: "?"
    kind: design
    rigour: 3
---

# Iterative development revealed a sensitivity-specificity trade-off: the most sensitive iteration (95.7%) produced false positives, so the 100%-specific fourth iteration was preferred

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r3` · `q2`
> **Currency** · newest study 2014 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2017**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` During training, the four SRA-DM iterations achieved sensitivities of 68%, 75%, 84% and 96%; the 96% version traded off specificity (99.75%, three false positives), so the developers preferred the fourth iteration with 84% sensitivity and perfect specificity. [→ Rathbone J 2014](#rathbone-j-2014)

## Evidence

### Rathbone J 2014

Rathbone J, Carter M, Hoffmann T, Glasziou P. (2014). Better duplicate detection for systematic reviewers: evaluation of Systematic Review Assistant-Deduplication Module. Systematic Reviews 2014, 4:6. https://doi.org/10.1186/2046-4053-4-6

`q2 · i?` · `design · r3`

Iterative development against the 1,988-citation benchmark. The second iteration raised sensitivity to 95.7% by matching on authors OR title but increased false positives (specificity 99.8%); the third iteration restored 100% specificity but reduced sensitivity to 68.0%.

> "Therefore, the final algorithm (fourth iteration) with the lower sensitivity (84%) but perfect (100%) specificity was preferred."

## Discussion


## Related Claims
- [On a 1,988-citation benchmark, SRA-DM's fourth-iteration algorithm detected duplicates with 84.4% sensitivity and 100% specificity, versus EndNote's 51.2% sensitivity and 99.8% specificity](sra-dm-outperforms-endnote-benchmark-sensitivity.md) — related
- [EndNote auto-deduplication wrongly assigned unique records as duplicates when citations shared the same authors and title but were published in other journals or as conference proceedings](endnote-false-positives-same-author-title-different-venue.md) — related
