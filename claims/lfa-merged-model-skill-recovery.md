---
type: claim
title: Searching from a merged model, LFA recovers most original skill distinctions but suggests Circle-circumference and Circle-diameter need not be separate skills
description: Searching from a merged model, LFA recovers most original skill distinctions but suggests Circle-circumference and Circle-diameter need not be separate skills
id: lfa-merged-model-skill-recovery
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

# Searching from a merged model, LFA recovers most original skill distinctions but suggests Circle-circumference and Circle-diameter need not be separate skills

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2006 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2009**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Starting from an 8-skill merged model, LFA fully recovered Circle, Parallelogram and Triangle, partially recovered others, and did not recover Circle-CD, suggesting the circumference/diameter distinction may be unnecessary. [→ Cen et al. 2006](#cen-et-al-2006)

## Evidence

### Cen et al. 2006

Hao Cen, Kenneth Koedinger, Brian Junker. (2006). Learning Factors Analysis – A General Method for Cognitive Model Evaluation and Improvement. https://doi.org/10.1007/11774303_17

`q2 · i?` · `design · r2`

Experiment 3 merged pairs of original skills (e.g., Circle-area and Circle-radius into Circle), reran LFA with difficulty factors, and let A* search the model space. The article states "None of the models recovered Circle-CD," suggesting one skill may suffice for circumference and diameter.

> "LFA fully recovered three skills (Circle, Parallelogram, Triangle), suggesting the distinctions made in the original model are necessary. LFA partially recovered two skills (Triangle, Trapezoid), suggesting the some original distinctions are necessary and some are not."

## Discussion


## Related Claims
- [LFA-discovered cognitive models outperformed both original in-use and best hand-generated models in all eleven DataShop datasets](lfa-discovered-models-beat-hand-generated-eleven-datasets.md) — a broader claim this one bears on
- A hypothesis-driven KC model splitting forward/backward only for circle and square area items predicts student performance best on the novel dataset — related
- [LFA discovered that backward application of the circle area formula is a distinct, harder skill with no transfer from forward application](lfa-circle-area-backward-separate-skill.md) — related
- [LFA's A* search with AIC and BIC heuristics finds cognitive models with better statistical scores than the original 15-skill model](lfa-improves-cognitive-model-fit.md) — related
- [Searching from a merged 8-skill model, LFA fully recovers the Circle, Parallelogram and Triangle distinctions, but none of the models recover Circle-CD](lfa-merge-search-recovers-skill-distinctions.md) — possibly the same claim (merge candidate)
- [Merging related knowledge components, such as circle-circumference and circle-diameter into a single KC circle-CD, improved cognitive model fit with less complexity](merging-related-kcs-improves-model-fit.md) — related
