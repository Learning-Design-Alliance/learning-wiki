---
type: claim
title: Learned, baseline, and manual allocations show no statistically detectable differences in mean attainment across groups (ANOVA p-values 0.39–1.00)
description: Learned, baseline, and manual allocations show no statistically detectable differences in mean attainment across groups (ANOVA p-values 0.39–1.00)
id: group-attainment-anova-null-all-methods
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: weak
newest_evidence: 2026
sources:
  - id: hucumenoglu-2026
    resource: "https://arxiv.org/abs/2612.22471"
    title: "Hucumenoglu, E.; Chiu, C.-E.; Rainbow, E.; Akhtar, Z.; Jaimoukha, I.; Mandic, D.; and Mandic, D. P. (2026). Opposites Attract: Deep Graph Anticlustering for Fair Student Group Formation. arXiv preprint. https://arxiv.org/abs/2612.22471"
    author: Hucumenoglu, E.; Chiu, C.-E.; Rainbow, E.; Akhtar, Z.; Jaimoukha, I.; Mandic, D.; and Mandic, D. P.
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Learned, baseline, and manual allocations show no statistically detectable differences in mean attainment across groups (ANOVA p-values 0.39–1.00)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` One-way ANOVA on mean marks across groups yields p-values between 0.39 and 1.00 for every method, providing no evidence of differences in overall group strength. [→ Hucumenoglu 2026](#hucumenoglu-2026)

## Evidence

### Hucumenoglu 2026

Hucumenoglu, E.; Chiu, C.-E.; Rainbow, E.; Akhtar, Z.; Jaimoukha, I.; Mandic, D.; and Mandic, D. P. (2026). Opposites Attract: Deep Graph Anticlustering for Fair Student Group Formation. arXiv preprint. https://arxiv.org/abs/2612.22471

`q2 · i?` · `design · r2`

Descriptive/secondary analysis of the retrospective-cohort comparison: one-way ANOVA on mean marks across groups for manual, spectral, joint-embedding, and both proposed variants; no p-value reaches significance. Equivalence was not tested.

> "The p-values of the analysis of variance lie between 0.39 and 1.00, far from significance for every method, provid- ing no evidence of statistically significant differences in mean marks across groups."

## Discussion


## Related Claims
- [Deep graph anticlustering reduces demographic imbalance relative to manual allocations by 64% (EIE) and 76% (EEE) on two retrospective cohorts](deep-graph-anticlustering-reduces-demographic-imbalance.md) — related
- [Post-test content acquisition favoured the MIT-based group descriptively, but the reported ANOVA p-value of 0.34 does not reach significance](mit-knowledge-posttest-not-significant.md) — related
- [Instructional sequence led to statistically significant posttest differences at the .01 level, accounting for an estimated .39 of posttest variance](instructional-sequence-significant-posttest-effect.md) — reports the opposite
- [A one-way ANOVA on the same data verified the t-test finding that the experimental group outperformed the control group on total marks](anova-verifies-prw-total-score-advantage.md) — reports the opposite
- [Allocation to Medly improved post-test GCSE science attainment relative to business-as-usual self-directed revision (Hedges' g = 0.33)](medly-micro-rct-improves-gcse-science-attainment.md) — reports the opposite
- [Two-stage baselines reach higher raw diversity than the joint methods but reduce demographic imbalance far less, indicating fairness must enter the objective](fairness-does-not-follow-from-diversity-maximisation.md) — related
