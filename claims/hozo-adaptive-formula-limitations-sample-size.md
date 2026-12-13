---
type: claim
title: "Hozo et al.'s adaptive standard deviation formula is limited because it does not incorporate the sample size and rests on arbitrary thresholds and a restrictive non-negative data assumption"
description: "Hozo et al.'s adaptive standard deviation formula is limited because it does not incorporate the sample size and rests on arbitrary thresholds and a restrictive non-negative data assumption"
id: hozo-adaptive-formula-limitations-sample-size
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-13
evidence_strength: weak
newest_evidence: 2014
sources:
  - id: wan-et-al-2014
    resource: "https://doi.org/10.1186/1471-2288-14-135"
    title: "Xiang Wan, Wenqian Wang, Jiming Liu and Tiejun Tong. (2014). Estimating the sample mean and standard deviation from the sample size, median, range and/or interquartile range. BMC Medical Research Methodology. https://doi.org/10.1186/1471-2288-14-135"
    author: Xiang Wan, Wenqian Wang, Jiming Liu and Tiejun Tong
    q: 1
    i: "?"
    kind: theoretical
    rigour: 3
---

# Hozo et al.'s adaptive standard deviation formula is limited because it does not incorporate the sample size and rests on arbitrary thresholds and a restrictive non-negative data assumption

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · theoretical `r3` · `q1`
> **Currency** · newest study 2014 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q1 i?` The adaptive formula's threshold values 15 and 70 are arbitrary, its large-sample behavior contradicts a finite sigma, and its non-negative data assumption is restrictive. [→ Wan et al. 2014](#wan-et-al-2014)

## Evidence

### Wan et al. 2014

Xiang Wan, Wenqian Wang, Jiming Liu and Tiejun Tong. (2014). Estimating the sample mean and standard deviation from the sample size, median, range and/or interquartile range. BMC Medical Research Methodology. https://doi.org/10.1186/1471-2288-14-135

`q1 · i?` · `theoretical · r3`

Analytical argument in the Methods section identifying three limitations of Hozo et al.'s adaptive formula (6): arbitrary thresholds, divergence of (b-a)/6 as n grows, and the restrictive non-negative data assumption; the new estimator removes that assumption.

> "First, the threshold values 15 and 70 are suggested somewhat arbitrarily. Second, given the normal data N(μ, σ 2) with σ>0 being a finite value, we know that σ ≈ (b − a)/6 →∞as n →∞."

## Discussion


## Related Claims
- [The new sample-size-incorporating range-based estimator provides a nearly unbiased estimate of the sample standard deviation for normal data, while Hozo et al.'s adaptive formula fluctuates from -20% to 20%](sample-size-incorporating-range-estimator-nearly-unbiased-normal.md) — related
