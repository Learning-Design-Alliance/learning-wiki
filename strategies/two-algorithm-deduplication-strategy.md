---
type: strategy
id: two-algorithm-deduplication-strategy
title: "Deploy a two-algorithm deduplication strategy: a 100%-specific automatic pass followed by a higher-sensitivity pass flagged for manual verification"
description: The authors propose a future SRA-DM workflow in which a first algorithm with perfect specificity automatically removes duplicates, and a second, more sensitive algorithm (with lower specificity) identifies remaining c...
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-13
sources:
  - id: rathbone-j-2014
    resource: "https://doi.org/10.1186/2046-4053-4-6"
    title: "Rathbone J, Carter M, Hoffmann T, Glasziou P. (2014). Better duplicate detection for systematic reviewers: evaluation of Systematic Review Assistant-Deduplication Module. Systematic Reviews 2014, 4:6. https://doi.org/10.1186/2046-4053-4-6"
    author: Rathbone J, Carter M, Hoffmann T, Glasziou P
---

# Deploy a two-algorithm deduplication strategy: a 100%-specific automatic pass followed by a higher-sensitivity pass flagged for manual verification

> **Strategy** · [All strategies](index.md)
> **Evidence** · 4 claims (4 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 4 claims rest on one study

## Description
The authors propose a future SRA-DM workflow in which a first algorithm with perfect specificity automatically removes duplicates, and a second, more sensitive algorithm (with lower specificity) identifies remaining candidate duplicates for manual verification. They report that on the respiratory dataset using the fourth and second algorithms, "only 91 out of 1,988 citations would have to be manually checked and only 34 duplicates would remain undetected". This addresses the inefficiency of the common two-step strategy of EndNote auto-deduplication followed by full manual hand screening.

## Design Implications

### Context
#### Requirements
- Access to both a 100%-specific algorithm and a higher-sensitivity, lower-specificity algorithm
- Manual verification step for records flagged by the high-sensitivity pass
#### Constraints
- Proposed as a future development with SRA-DM; the reported 91-citation figure is a projection on the respiratory dataset, not an implemented workflow

### Target Learners
- systematic reviewers
- information specialists

### Target Learning Goals
- minimising undetected duplicates while keeping manual checking effort small

## Claims

- [Iterative development revealed a sensitivity-specificity trade-off: the most sensitive iteration (95.7%) produced false positives, so the 100%-specific fourth iteration was preferred](../claims/deduplication-sensitivity-specificity-tradeoff-iterations.md) [+W]
- [EndNote auto-deduplication wrongly assigned unique records as duplicates when citations shared the same authors and title but were published in other journals or as conference proceedings](../claims/endnote-false-positives-same-author-title-different-venue.md) [+W]
- [On a 1,988-citation benchmark, SRA-DM's fourth-iteration algorithm detected duplicates with 84.4% sensitivity and 100% specificity, versus EndNote's 51.2% sensitivity and 99.8% specificity](../claims/sra-dm-outperforms-endnote-benchmark-sensitivity.md) [+W]
- [Across three additional validation datasets, SRA-DM was consistently more sensitive than EndNote (90% vs 63%, 84% vs 73%, 84% vs 64%) with 100% specificity](../claims/sra-dm-validation-three-datasets-higher-sensitivity.md) [+W]

## Related Strategies
- 

## Examples
-

## Key Sources
- Rathbone J, Carter M, Hoffmann T, Glasziou P. (2014). Better duplicate detection for systematic reviewers: evaluation of Systematic Review Assistant-Deduplication Module. Systematic Reviews 2014, 4:6. https://doi.org/10.1186/2046-4053-4-6
