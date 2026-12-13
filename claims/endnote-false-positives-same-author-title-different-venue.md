---
type: claim
title: EndNote auto-deduplication wrongly assigned unique records as duplicates when citations shared the same authors and title but were published in other journals or as conference proceedings
description: EndNote auto-deduplication wrongly assigned unique records as duplicates when citations shared the same authors and title but were published in other journals or as conference proceedings
id: endnote-false-positives-same-author-title-different-venue
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-13
evidence_strength: moderate
newest_evidence: 2014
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

# EndNote auto-deduplication wrongly assigned unique records as duplicates when citations shared the same authors and title but were published in other journals or as conference proceedings

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r3` · `q2`
> **Currency** · newest study 2014 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` EndNote's false positives occurred because distinct citations sharing authors and title but published elsewhere (other journals or conference proceedings) were flagged as duplicates. [→ Rathbone J 2014](#rathbone-j-2014)

## Evidence

### Rathbone J 2014

Rathbone J, Carter M, Hoffmann T, Glasziou P. (2014). Better duplicate detection for systematic reviewers: evaluation of Systematic Review Assistant-Deduplication Module. Systematic Reviews 2014, 4:6. https://doi.org/10.1186/2046-4053-4-6

`q2 · i?` · `design · r3`

Analysis of EndNote's errors across the validation datasets. The article notes a study by Jiang also found EndNote had erroneously assigned unique records as duplicates for the same reason, and that sometimes additional methodological or outcome data need to be retained for inspection.

> "These false positives occurred in EndNote due to citations with the same authors and title being published in other journals or as conference proceeding."

## Discussion


## Related Claims
- [On a 1,988-citation benchmark, SRA-DM's fourth-iteration algorithm detected duplicates with 84.4% sensitivity and 100% specificity, versus EndNote's 51.2% sensitivity and 99.8% specificity](sra-dm-outperforms-endnote-benchmark-sensitivity.md) — related
- [Iterative development revealed a sensitivity-specificity trade-off: the most sensitive iteration (95.7%) produced false positives, so the 100%-specific fourth iteration was preferred](deduplication-sensitivity-specificity-tradeoff-iterations.md) — related
- [Across three additional validation datasets, SRA-DM was consistently more sensitive than EndNote (90% vs 63%, 84% vs 73%, 84% vs 64%) with 100% specificity](sra-dm-validation-three-datasets-higher-sensitivity.md) — related
