---
type: claim
title: The majority of dropout flags have high precision yet lack accuracy, clustering near the bottom left of ROC space with low true-positive proportions
description: The majority of dropout flags have high precision yet lack accuracy, clustering near the bottom left of ROC space with low true-positive proportions
id: dropout-flags-high-precision-low-accuracy
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-24
evidence_strength: moderate
newest_evidence: 2013
recheck_by: 2016
sources:
  - id: bowers-2013
    title: Bowers 2013
    q: 3
    i: "?"
    kind: quant-synthesis
    rigour: 2
---

# The majority of dropout flags have high precision yet lack accuracy, clustering near the bottom left of ROC space with low true-positive proportions

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · quant-synthesis `r2` · `q3`
> **Currency** · newest study 2013 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2016**: tool and model accuracy changes quickly

## Subclaims
`q3 i?` Most reviewed dropout flags had low false-positive proportions but also low true-positive proportions, identifying only a small fraction of all students who dropped out. [→ Bowers 2013](#bowers-2013)

## Evidence

### Bowers 2013

Bowers, A.J., Sprott, R., Taff, S.A. (2013) Do we Know Who Will Drop Out? A Review of the Predictors of Dropping out of High School: Precision, Sensitivity and Specificity. The High School Journal. 96(2), 77-100. https://doi.org/10.1353/hsj.2013.0000

`q3 · i?` · `quant-synthesis · r2`

Systematic review of 110 dropout flags across 36 studies, recalculating precision, sensitivity and specificity from descriptive cross-tabulations and plotting all flags in ROC space (Figure 3). The review reports the flags "cluster near the bottom left of the ROC space."

> "The second main finding is that the majority of the dropout flags in Figure 3 cluster near the bottom left of the ROC space. This indicates that while many of these dropout flags had low false-positive proportions, they also had low true-positive proportions, identifying only a small fraction of all of the students who dropped out from each of the samples."

## Discussion


## Related Claims
- [Many dropout indicators perform no better than a random guess, with near-equal true-positive and false-positive proportions](many-dropout-flags-no-better-than-random.md) — reports the opposite
- [Precision alone gives an incomplete picture of a dropout flag because it does not indicate the proportion of all dropouts identified](precision-alone-incomplete-dropout-flags.md) — possibly the same claim (merge candidate)
- [Combining dropout flags with 'and' lowers the false-positive proportion but also lowers sensitivity, while combining with 'or' increased accuracy in the Balfanz et al. study](flag-combination-and-or-tradeoff.md) — related
