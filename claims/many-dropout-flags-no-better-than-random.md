---
type: claim
title: Many dropout indicators perform no better than a random guess, with near-equal true-positive and false-positive proportions
description: Many dropout indicators perform no better than a random guess, with near-equal true-positive and false-positive proportions
id: many-dropout-flags-no-better-than-random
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

# Many dropout indicators perform no better than a random guess, with near-equal true-positive and false-positive proportions

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · quant-synthesis `r2` · `q3`
> **Currency** · newest study 2013 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2016**: tool and model accuracy changes quickly

## Subclaims
`q3 i?` Several reviewed flags lie near the 45-degree chance line in ROC space, such as flag 78, whether or not a student worked. [→ Bowers 2013](#bowers-2013)

## Evidence

### Bowers 2013

Bowers, A.J., Sprott, R., Taff, S.A. (2013) Do we Know Who Will Drop Out? A Review of the Predictors of Dropping out of High School: Precision, Sensitivity and Specificity. The High School Journal. 96(2), 77-100. https://doi.org/10.1353/hsj.2013.0000

`q3 · i?` · `quant-synthesis · r2`

Full ROC analysis of 110 flags across 36 studies (Figure 3). The dotted 45-degree line represents a random guess with equal true- and false-positive proportions; flag 78 had precision 0.082 and false-positive proportion 0.591.

> "The third finding is that many of these dropout indicators are no better than a random guess; with near equal proportions of true-positives and false-positives near the dotted line, such as flag 78 "whether or not a student worked"."

## Discussion


## Related Claims
- [The majority of dropout flags have high precision yet lack accuracy, clustering near the bottom left of ROC space with low true-positive proportions](dropout-flags-high-precision-low-accuracy.md) — reports the opposite
- [Longitudinal growth mixture model flags of achievement or engagement trajectories are the most accurate dropout indicators reviewed](gmm-trajectory-flags-most-accurate.md) — reports the opposite
