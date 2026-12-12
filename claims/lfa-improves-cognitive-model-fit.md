---
type: claim
title: LFA finds alternative cognitive models with better statistical fit than the original Geometry Area Unit model
description: LFA finds alternative cognitive models with better statistical fit than the original Geometry Area Unit model
id: lfa-improves-cognitive-model-fit
aliases: [lfa-improved-models-better-statistical-fit]
status: review
generated:
  by: claude/unspecified
  at: 2026-11-27
evidence_strength: moderate
newest_evidence: 2006
recheck_by: 2009
sources:
  - id: cen-et-al-2006
    resource: "https://doi.org/10.1007/11774303_17"
    title: "Hao Cen, Kenneth Koedinger, Brian Junker. (2006). Learning Factors Analysis – A General Method for Cognitive Model Evaluation and Improvement. https://doi.org/10.1007/11774303_17"
    author: Hao Cen, Kenneth Koedinger, Brian Junker
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# LFA finds alternative cognitive models with better statistical fit than the original Geometry Area Unit model

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2006 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2009**: tool and model accuracy changes quickly

## Subclaims

`q2 i?` Models found by LFA with AIC and BIC heuristics achieve lower statistical scores than the original 15-skill model, with the best BIC model reducing BIC by 37, AIC by 62, and MAD by .012. [→ Cen et al. 2006](#cen-et-al-2006)

`q2 i?` Models found by LFA with AIC and BIC heuristics achieve lower statistical scores than the original model; the best BIC model reduces BIC by 37 and AIC by 62. [→ Cen 2006](#cen-et-al-2006)

## Evidence

### Cen et al. 2006

Hao Cen, Kenneth Koedinger, Brian Junker. (2006). Learning Factors Analysis – A General Method for Cognitive Model Evaluation and Improvement. https://doi.org/10.1007/11774303_17

`q2 · i?` · `design · r2`

Model-search experiment (Experiment 2) running LFA on Geometry Area Unit tutor log data with A* search guided by AIC and BIC. The article reports the best BIC model's "BIC is reduced by 37, and AIC by 62" and MAD reduced by .012 relative to the original model's baseline (AIC 3,950; BIC 4,285; MAD 0.083).

> "All the better models found by AIC and BIC have better (i.e. lower) statistical scores than those of the original. For the best BIC model, its BIC is reduced by 37, and AIC by 62. The fit of the new model, as measured by MAD, is reduced by .012."

<!-- merged 2026-12-12 from lfa-improved-models-better-statistical-fit: that page's entry for this study, which differed from the one above, kept verbatim.
### Cen 2006

Cen, H., Koedinger, K., Junker, B. (2006). Learning Factors Analysis – A General Method for Cognitive Model Evaluation and Improvement. In: ITS 2006, LNCS 4053, pp. 164–175, Springer-Verlag Berlin Heidelberg. https://doi.org/10.1007/11774303_17

`q2 · i?`

Experiment 2's A* search over binary splits, scored by AIC and BIC, found models with 'better (i.e. lower) statistical scores than those of the original'; the best BIC model reduces BIC by 37 and AIC by 62.

> "All the better models found by AIC and BIC have better (i.e. lower) statistical scores than those of the original. For the best BIC model, its BIC is reduced by 37, and AIC by 62."
-->

## Discussion



## Related Claims

- [LFA-discovered cognitive models outperformed both original in-use and best hand-generated models in all eleven DataShop datasets](lfa-discovered-models-beat-hand-generated-eleven-datasets.md) — a broader claim this one bears on
- [LFA discovered that backward application of the circle area formula is a distinct, harder skill with no transfer from forward application](lfa-circle-area-backward-separate-skill.md) — related
- The LFA implementation evaluates a single model in seconds and searches hundreds of models in 4-5 hours — related
- [Full LFA is marginally superior to PFA on LL and BIC in 3 of 4 datasets, but PFA ties or beats LFA on the Fractions dataset](pfa-approaches-lfa-accuracy.md) — related
- [Strategies combining data visualization and modeling tools with human input discover flaws and improvements in existing student models, as demonstrated on a Geometry model](human-machine-student-model-discovery.md) — related
- [Merging related knowledge components, such as circle-circumference and circle-diameter into a single KC circle-CD, improved cognitive model fit with less complexity](merging-related-kcs-improves-model-fit.md) — a narrower finding that bears on this claim
- [Searching from a merged model, LFA recovers most original skill distinctions but suggests Circle-circumference and Circle-diameter need not be separate skills](lfa-merged-model-skill-recovery.md) — related
