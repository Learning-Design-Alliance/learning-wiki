---
type: claim
title: The intervention association was robust to excluding the COVID-disrupted 2024 cohort and to restriction to the propensity-score-matched balanced sample
description: The intervention association was robust to excluding the COVID-disrupted 2024 cohort and to restriction to the propensity-score-matched balanced sample
id: robustness-covid-exclusion-psm-matched-sample
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: zhao-h-2026
    title: Zhao H 2026
    q: 3
    i: "?"
    kind: causal
    rigour: 2
---

# The intervention association was robust to excluding the COVID-disrupted 2024 cohort and to restriction to the propensity-score-matched balanced sample

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person
> **Design limits** · Zhao H 2026: groups were assigned but students were analysed as independent (read from the study by two models, 2026-12-23)

## Subclaims
`q3 i?` Excluding the 2020-intake cohort (N = 609, β = 1.550) and restricting to the PSM-matched sample (N = 244, β = 1.934) both yielded significant positive intervention estimates. [→ Zhao H 2026](#zhao-h-2026)

## Evidence

### Zhao H 2026

Zhao H, Xia L, Yu C and Huang J (2026) Digital scaffolding for sustainable engineering education: sustainability competency performance, relative distributional convergence, and quasi-experimental evidence from five consecutive cohorts. Front. Educ. 11:1985441. https://doi.org/10.3389/feduc.2026.1985441

`q3 · i?` · `causal · r2`

Two robustness tests (Table 6) using the same model specification as the primary CLMM: exclusion of the 2020-intake/2024-graduating cohort and restriction to the 1:1 nearest-neighbor propensity-score-matched sample (122 participants per group, N = 244). All covariates achieved SMD below 0.08 after matching (maximum 0.078).

> "Excluding the 2020-intake/2024-graduating cohort (COVID-19 disruption plus additional sustainability modules) 609 1.550 0.215 <0.001 PSM-matched balanced sample 244 1.934 0.279 <0.001"

## Discussion


## Related Claims
- [Main findings were robust to inverse-probability weighting and propensity-score matching, but the mathematics effect lost significance in the lower-performing-half sample](robustness-ipw-psm-math-null.md) — related
- [The positive association between research participation and competency is robust to using only objective pre-treatment covariates in the propensity score model](psm-robust-objective-covariates-research-participation-competency.md) — related
