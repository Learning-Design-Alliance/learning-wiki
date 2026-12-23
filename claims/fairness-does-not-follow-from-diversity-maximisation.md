---
type: claim
title: Two-stage baselines reach higher raw diversity than the joint methods but reduce demographic imbalance far less, indicating fairness must enter the objective
description: Two-stage baselines reach higher raw diversity than the joint methods but reduce demographic imbalance far less, indicating fairness must enter the objective
id: fairness-does-not-follow-from-diversity-maximisation
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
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

# Two-stage baselines reach higher raw diversity than the joint methods but reduce demographic imbalance far less, indicating fairness must enter the objective

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The two-stage baselines reach higher raw diversity but reduce imbalance far less than the joint methods, so fairness does not follow from diversity maximisation. [→ Hucumenoglu 2026](#hucumenoglu-2026)

## Evidence

### Hucumenoglu 2026

Hucumenoglu, E.; Chiu, C.-E.; Rainbow, E.; Akhtar, Z.; Jaimoukha, I.; Mandic, D.; and Mandic, D. P. (2026). Opposites Attract: Deep Graph Anticlustering for Fair Student Group Formation. arXiv preprint. https://arxiv.org/abs/2612.22471

`q2 · i?` · `design · r2`

Comparison from Table 1 results on the two retrospective cohorts: the spectral and joint-embedding two-stage baselines are compared against the joint methods in the common profile space; the authors interpret that fairness "must enter the objective".

> "the two-stage baselines reach higher raw diversity but reduce the imbalance far less thanthejointmethods,whichindicatesthatfairnessdoesnot follow from diversity maximisation and must enter the objective."

## Discussion


## Related Claims
- [Deep graph anticlustering reduces demographic imbalance relative to manual allocations by 64% (EIE) and 76% (EEE) on two retrospective cohorts](deep-graph-anticlustering-reduces-demographic-imbalance.md) — related
- [On the incoming 2026/27 cohorts, the deployed allocation reduces demographic imbalance relative to the spectral stage it replaces by 22% and 38%](incoming-cohorts-imbalance-reduction-vs-spectral.md) — related
- [Learned, baseline, and manual allocations show no statistically detectable differences in mean attainment across groups (ANOVA p-values 0.39–1.00)](group-attainment-anova-null-all-methods.md) — related
