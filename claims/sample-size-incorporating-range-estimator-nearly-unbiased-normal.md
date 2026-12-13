---
type: claim
title: "The new sample-size-incorporating range-based estimator provides a nearly unbiased estimate of the sample standard deviation for normal data, while Hozo et al.'s adaptive formula fluctuates from -20% to 20%"
description: "The new sample-size-incorporating range-based estimator provides a nearly unbiased estimate of the sample standard deviation for normal data, while Hozo et al.'s adaptive formula fluctuates from -20% to 20%"
id: sample-size-incorporating-range-estimator-nearly-unbiased-normal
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
    kind: design
    rigour: 2
  - id: wan-et-al-2014-2
    resource: "https://doi.org/10.1186/1471-2288-14-135"
    title: "Xiang Wan, Wenqian Wang, Jiming Liu and Tiejun Tong. (2014). Estimating the sample mean and standard deviation from the sample size, median, range and/or interquartile range. BMC Medical Research Methodology. https://doi.org/10.1186/1471-2288-14-135"
    author: Xiang Wan, Wenqian Wang, Jiming Liu and Tiejun Tong
    q: 1
    i: "?"
    kind: design
    rigour: 2
---

# The new sample-size-incorporating range-based estimator provides a nearly unbiased estimate of the sample standard deviation for normal data, while Hozo et al.'s adaptive formula fluctuates from -20% to 20%

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q1`
> **Currency** · newest study 2014 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q1 i?` For normal data, the proposed estimator (9) gives a nearly unbiased estimate of the true sample standard deviation, whereas Hozo et al.'s method's estimate always fluctuates from -20% to 20% of the true value. [→ Wan et al. 2014](#wan-et-al-2014)
`q1 i?` For skewed data, the proposed estimator makes a slightly biased estimate with relative errors about 5% of the true sample standard deviation, still much better than Hozo et al.'s method. [→ Wan et al. 2014 (2)](#wan-et-al-2014-2)

## Evidence

### Wan et al. 2014

Xiang Wan, Wenqian Wang, Jiming Liu and Tiejun Tong. (2014). Estimating the sample mean and standard deviation from the sample size, median, range and/or interquartile range. BMC Medical Research Methodology. https://doi.org/10.1186/1471-2288-14-135

`q1 · i?` · `design · r2`

Simulation study for Scenario C1 (1000 simulations, sample sizes 5 to 1001, normal distribution with mean 50 and SD 17) comparing formulas (6) and (9) by relative error; the article reports the new method "provides a nearly unbiased estimate of the true sample standard deviation".

> "For normal data which are most commonly assumed in meta-analysis, our new method provides a nearly unbiased estimate of the true sample standard deviation."

### Wan et al. 2014 (2)

Xiang Wan, Wenqian Wang, Jiming Liu and Tiejun Tong. (2014). Estimating the sample mean and standard deviation from the sample size, median, range and/or interquartile range. BMC Medical Research Methodology. https://doi.org/10.1186/1471-2288-14-135

`q1 · i?` · `design · r2`

Numerical simulation results shown in Figure 2 for four non-normal distributions (log-normal, beta, exponential, Weibull), sample sizes 5 to 101; the new method's relative errors are "about 5%" and it is "much better compared to Hozo et al.'s method".

> "From Figure 2 with the skewed data, our proposed method (9) makes a slightly biased estimate with the relative errors about 5% of the true sample standard deviation."

## Discussion


## Related Claims
- [Hozo et al.'s adaptive standard deviation formula is limited because it does not incorporate the sample size and rests on arbitrary thresholds and a restrictive non-negative data assumption](hozo-adaptive-formula-limitations-sample-size.md) — related
- [The proposed quartile-based estimator (13) outperforms Bland's method for Scenario C2, where Bland's estimator overestimates the standard deviation at large sample sizes and underestimates it at small ones](quartile-estimator-outperforms-bland-c2.md) — related
