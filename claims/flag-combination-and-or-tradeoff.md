---
type: claim
title: "Combining dropout flags with 'and' lowers the false-positive proportion but also lowers sensitivity, while combining with 'or' increased accuracy in the Balfanz et al. study"
description: "Combining dropout flags with 'and' lowers the false-positive proportion but also lowers sensitivity, while combining with 'or' increased accuracy in the Balfanz et al."
id: flag-combination-and-or-tradeoff
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-24
evidence_strength: weak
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

# Combining dropout flags with 'and' lowers the false-positive proportion but also lowers sensitivity, while combining with 'or' increased accuracy in the Balfanz et al. study

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · quant-synthesis `r2` · `q3`
> **Currency** · newest study 2013 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2016**: tool and model accuracy changes quickly

## Subclaims
`q3 i?` In the Balfanz et al. (2007) flags, intersecting flags with 'and' decreased false positives at the cost of true positives, while the 'one or more flags' union was the more accurate predictor by ROC analysis. [→ Bowers 2013](#bowers-2013)

## Evidence

### Bowers 2013

Bowers, A.J., Sprott, R., Taff, S.A. (2013) Do we Know Who Will Drop Out? A Review of the Predictors of Dropping out of High School: Precision, Sensitivity and Specificity. The High School Journal. 96(2), 77-100. https://doi.org/10.1353/hsj.2013.0000

`q3 · i?` · `quant-synthesis · r2`

ROC plot of ten flags from Balfanz et al. (2007) (Figure 2), a grade-6 Philadelphia sample of 12,037 students. The 'one or more flags' union flag had true-positive proportion 0.595 and false-positive proportion 0.325.

> "as flags are combined using the Boolean operator "and" (indicating an intersection) the false-positive proportion decreases with an increase in the precision (see Table 2 and Figure 2). There is a trade-off in that the true-positive proportion also decreased"

## Discussion


## Related Claims
- [The majority of dropout flags have high precision yet lack accuracy, clustering near the bottom left of ROC space with low true-positive proportions](dropout-flags-high-precision-low-accuracy.md) — related
- [Longitudinal growth mixture model flags of achievement or engagement trajectories are the most accurate dropout indicators reviewed](gmm-trajectory-flags-most-accurate.md) — related
