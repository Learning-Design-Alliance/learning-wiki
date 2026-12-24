---
type: claim
title: Higher mastery thresholds improve post-mastery score at the cost of higher effort, and a reasonable threshold is where the effort-score curve levels off
description: Higher mastery thresholds improve post-mastery score at the cost of higher effort, and a reasonable threshold is where the effort-score curve levels off
id: effort-score-threshold-tradeoff
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
sources:
  - id: pelánek-and-řihák-2017
    title: "Pelánek and & Řihák 2017"
    q: 1
    i: "?"
    kind: causal
    rigour: 1
  - id: pelánek-and-řihák-2017-2
    title: "Pelánek and & Řihák 2017 (2)"
    q: 1
    i: "?"
    kind: design
    rigour: 2
---

# Higher mastery thresholds improve post-mastery score at the cost of higher effort, and a reasonable threshold is where the effort-score curve levels off

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 1 causal `r1`, 1 design `r2` · `q1`
> **Currency** · no dated study recorded · not yet checked against its sources · not reviewed by a person
> **Design limits** · Pelánek and & Řihák 2017: no comparison group (read from the study by two models, 2026-12-10)

## Subclaims
`q1 i?` In effort-score graphs over simulated data, using higher mastery thresholds improves the score of learners who achieved mastery, but at the cost of higher effort. [→ Pelánek and & Řihák 2017](#pelanek-and-rihak-2017)
`q1 i?` A reasonable choice of threshold is the point at which the effort-score curve starts to level off, where additional effort does not bring improvement in performance. [→ Pelánek and & Řihák 2017 (2)](#pelanek-and-rihak-2017-2)

## Evidence

### Pelánek and & Řihák 2017

Radek Pelánek and Jiří Řihák. 2017. Experimental Analysis of Mastery Learning Criteria. In Proceedings of UMAP '17, Bratislava, Slovakia. https://doi.org/10.1145/3079628.3079667

`q1 · i?` · `causal · r1`

Effort-score analysis of simulated logistic-model data using the NCC criterion with variable thresholds, plotting the trade-off between effort and score. Raising mastery thresholds improves post-mastery score 'but at the cost of higher eﬀort'.

> "By using higher mastery thresholds, the score of learners who achieved mastery improves, but at the cost of higher eﬀort."

### Pelánek and & Řihák 2017 (2)

Radek Pelánek and Jiří Řihák. 2017. Experimental Analysis of Mastery Learning Criteria. In Proceedings of UMAP '17, Bratislava, Slovakia. https://doi.org/10.1145/3079628.3079667

`q1 · i?` · `design · r2`

Same effort-score analysis of simulated data; the authors propose choosing the threshold where the curve 'starts to level oﬀ' as a heuristic for threshold setting.

> "A reasonable choice of threshold is the point at which the eﬀort-score curve starts to level oﬀ, i.e., where additional eﬀort does not bring improvement in performance."

## Discussion

## Related Claims

- [Across studies, larger mastery learning effects go with group pacing, higher standards and locally made tests, but one trial found no effect of the standard](mastery-learning-effects-vary-with-standard-pacing-and-test-type.md) — the general claim this finding bears on, with the studies behind it
- [Effort-score graph analysis of real data suggests a mastery threshold of 0.95 is a reasonable compromise for the Czech grammar and spelling system.](effort-score-graphs-threshold-0-95.md) — related
- [For difficult knowledge components in real grammar-practice data, the effort-score analysis suggests a mastery threshold of 0.95 is a reasonable compromise](threshold-0-95-reasonable-compromise.md) — possibly the same claim (merge candidate)
- [Commonly used mastery thresholds conflate the degree of achieved knowledge with the uncertainty of the knowledge estimate](mastery-threshold-conflates-knowledge-and-uncertainty.md) — related
