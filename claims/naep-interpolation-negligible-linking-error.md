---
type: claim
title: Interpolating NAEP state parameters between years and grades adds no appreciable error to linked district estimates
description: Interpolating NAEP state parameters between years and grades adds no appreciable error to linked district estimates
id: naep-interpolation-negligible-linking-error
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2021
recheck_by: 2024
sources:
  - id: reardon-et-al-2021
    resource: "https://doi.org/10.3102/1076998619874089"
    title: "Sean F. Reardon, Demetra Kalogrides, and Andrew D. Ho. (2021). Validation Methods for Aggregate-Level Test Scale Linking: A Case Study Mapping School District Test Score Distributions to a Common Scale. Journal of Educational and Behavioral Statistics. https://doi.org/10.3102/1076998619874089"
    author: Sean F. Reardon, Demetra Kalogrides, and Andrew D. Ho
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: reardon-et-al-2021-2
    resource: "https://doi.org/10.3102/1076998619874089"
    title: "Sean F. Reardon, Demetra Kalogrides, and Andrew D. Ho. (2021). Validation Methods for Aggregate-Level Test Scale Linking: A Case Study Mapping School District Test Score Distributions to a Common Scale. Journal of Educational and Behavioral Statistics. https://doi.org/10.3102/1076998619874089"
    author: Sean F. Reardon, Demetra Kalogrides, and Andrew D. Ho
    q: 2
    i: 3
    kind: design
    rigour: 2
---

# Interpolating NAEP state parameters between years and grades adds no appreciable error to linked district estimates

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2` · `i3` large
> **Currency** · newest study 2021 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2024**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Recovery using a 4-year-interpolated 2011 NAEP scale yields RMSE 3.8 and bias 1.4, approximately the same as the non-interpolated 2011 values (3.8 and 1.6). [→ Reardon et al. 2021](#reardon-et-al-2021)
`q2 i3` Precision-adjusted correlations with MAP means are almost identical, around .93, across no, single, and double interpolation. [→ Reardon et al. 2021 (2)](#reardon-et-al-2021-2)

## Evidence

### Reardon et al. 2021

Sean F. Reardon, Demetra Kalogrides, and Andrew D. Ho. (2021). Validation Methods for Aggregate-Level Test Scale Linking: A Case Study Mapping School District Test Score Distributions to a Common Scale. Journal of Educational and Behavioral Statistics. https://doi.org/10.3102/1076998619874089

`q2 · i?` · `design · r2`

Validation exercise pretending 2011 NAEP state data are unavailable, interpolating between 2009 and 2013 and comparing linked estimates with actual 2011 TUDA results (Table 4); recovery is 'approximately the same' as non-interpolated 2011 recovery. RMSE and bias are NAEP scale points, not effect sizes.

> "the average RMSE of 3.8 and bias of 1.4 in Table 4 are approximately the same as the average RMSE of 3.8 and bias of 1.6 shown for 2011 in Table 1"

### Reardon et al. 2021 (2)

Sean F. Reardon, Demetra Kalogrides, and Andrew D. Ho. (2021). Validation Methods for Aggregate-Level Test Scale Linking: A Case Study Mapping School District Test Score Distributions to a Common Scale. Journal of Educational and Behavioral Statistics. https://doi.org/10.3102/1076998619874089

`q2 · i3` · `design · r2`

MAP-based check comparing precision-adjusted correlations at no, single, and double interpolation (Table 5). The printed effect size is a correlation of approximately r = .93, 'almost identical across different degrees of interpolation'.

> "precision-adjusted correlations between linked NAEP means and MAP means are almost identical across different degrees of interpolation, around .93"

## Discussion


## Related Claims
- [Linked district means correlate more strongly with NWEA MAP district means (.93) than unlinked HETOP estimates do (.87)](linked-district-means-map-correlation-93.md) — related
- [Linked estimates reproduce within-district across-grade differences in TUDA means, but neither linked nor TUDA year trends are reliable enough to be useful](linked-grade-trends-accurate-year-trends-unreliable.md) — related
- [State-test district means linked to the NAEP scale recover NAEP TUDA district means with a precision-adjusted correlation of .95 and a small positive bias of roughly .05 standard deviation units](naep-linked-district-means-recover-tuda-means.md) — related
- [The NAEP-scale linking recovers district means similarly across gender and racial/ethnic subgroups](linking-population-invariance-subgroups.md) — related
