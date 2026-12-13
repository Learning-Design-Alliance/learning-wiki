---
type: claim
title: "The proposed quartile-based estimator (13) outperforms Bland's method for Scenario C2, where Bland's estimator overestimates the standard deviation at large sample sizes and underestimates it at small ones"
description: "The proposed quartile-based estimator (13) outperforms Bland's method for Scenario C2, where Bland's estimator overestimates the standard deviation at large sample sizes and underestimates it at small ones"
id: quartile-estimator-outperforms-bland-c2
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-13
evidence_strength: moderate
newest_evidence: 2014
sources:
  - id: wan-et-al-2014
    resource: "https://doi.org/10.1186/1471-2288-14-135"
    title: "Xiang Wan, Wenqian Wang, Jiming Liu and Tiejun Tong. (2014). Estimating the sample mean and standard deviation from the sample size, median, range and/or interquartile range. BMC Medical Research Methodology. https://doi.org/10.1186/1471-2288-14-135"
    author: Xiang Wan, Wenqian Wang, Jiming Liu and Tiejun Tong
    q: 1
    i: "?"
    kind: causal
    rigour: 2
  - id: wan-et-al-2014-2
    resource: "https://doi.org/10.1186/1471-2288-14-135"
    title: "Xiang Wan, Wenqian Wang, Jiming Liu and Tiejun Tong. (2014). Estimating the sample mean and standard deviation from the sample size, median, range and/or interquartile range. BMC Medical Research Methodology. https://doi.org/10.1186/1471-2288-14-135"
    author: Xiang Wan, Wenqian Wang, Jiming Liu and Tiejun Tong
    q: 1
    i: "?"
    kind: design
    rigour: 3
---

# The proposed quartile-based estimator (13) outperforms Bland's method for Scenario C2, where Bland's estimator overestimates the standard deviation at large sample sizes and underestimates it at small ones

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q1`
> **Currency** · newest study 2014 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q1 i?` For Scenario C2, the new method provides a nearly unbiased estimate of the true sample standard deviation, with relative error less than 10% for most sample sizes even for highly skewed log-normal data with σ = 1. [→ Wan et al. 2014](#wan-et-al-2014)
`q1 i?` Bland's estimator significantly overestimates the sample standard deviation when the sample size is large while seriously underestimating it when the sample size is small. [→ Wan et al. 2014 (2)](#wan-et-al-2014-2)

## Evidence

### Wan et al. 2014

Xiang Wan, Wenqian Wang, Jiming Liu and Tiejun Tong. (2014). Estimating the sample mean and standard deviation from the sample size, median, range and/or interquartile range. BMC Medical Research Methodology. https://doi.org/10.1186/1471-2288-14-135

`q1 · i?` · `causal · r2`

Simulation study for Scenario C2 (1000 simulations, n = 4Q+1 with Q from 1 to 50, normal and three log-normal settings) comparing formula (13) to Bland's formula (11) via relative error, reported in Figure 3.

> "Even for the very highly skewed log-normal data with σ = 1, the relative error of the new method is also less than 10% for most sample sizes."

### Wan et al. 2014 (2)

Xiang Wan, Wenqian Wang, Jiming Liu and Tiejun Tong. (2014). Estimating the sample mean and standard deviation from the sample size, median, range and/or interquartile range. BMC Medical Research Methodology. https://doi.org/10.1186/1471-2288-14-135

`q1 · i?` · `design · r3`

Conclusions-section summary of the C2 simulations: Bland's formula (11) is independent of sample size n, works only for a small range of sample sizes (about 20 to 40 in the simulations), and is thus less satisfactory for general use.

> "Our simulation studies show that Bland's estimator significantly overestimates the sample standard deviation when the sample size is large while seriously underestimating it when the sample size is small."

## Discussion


## Related Claims
- [The new sample-size-incorporating range-based estimator provides a nearly unbiased estimate of the sample standard deviation for normal data, while Hozo et al.'s adaptive formula fluctuates from -20% to 20%](sample-size-incorporating-range-estimator-nearly-unbiased-normal.md) — related
