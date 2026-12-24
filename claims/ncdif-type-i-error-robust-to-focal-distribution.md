---
type: claim
title: "In simulated tests, the NCDIF index of item bias kept the same false-alarm rate when the two groups differed in ability, while SIBTEST's false-alarm rate rose"
description: "In simulated tests, the NCDIF index of item bias kept the same false-alarm rate when the two groups differed in ability, while SIBTEST's false-alarm rate rose"
id: ncdif-type-i-error-robust-to-focal-distribution
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-09-26
evidence_strength: moderate
newest_evidence: 1997
recheck_by: 2000
sources:
  - id: flowers-1997
    resource: "https://eric.ed.gov/?id=ED410300"
    title: "Flowers, C. P., Oshima, T. C., & Raju, N. S. (1997). The Relationship between Polytomous DFIT and Other Polytomous DIF Procedures. Paper presented at the NCME Annual Meeting, Chicago. https://eric.ed.gov/?id=ED410300"
    author: "Flowers, C. P., Oshima, T. C., & Raju, N. S."
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# In simulated tests, the NCDIF index of item bias kept the same false-alarm rate when the two groups differed in ability, while SIBTEST's false-alarm rate rose

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 1997 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2000**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` With 1000 examinees a group and no biased items, the rate of fair items wrongly flagged (nominal .05) was .04 for NCDIF whether or not the groups had equal mean ability, but rose from .05 to .15 for SIBTEST when the focal group averaged one standard deviation lower. [→ Flowers 1997](#flowers-1997)

## Evidence

### Flowers 1997

Flowers, C. P., Oshima, T. C., & Raju, N. S. (1997). The Relationship between Polytomous DFIT and Other Polytomous DIF Procedures. Paper presented at the NCME Annual Meeting, Chicago. https://eric.ed.gov/?id=ED410300

`q2 · i?` · `causal · r2`

Simulation of a 20-item test with five score categories an item, 100 replications a condition, comparing a reference group of N(0,1) ability with a focal group of N(0,1) or N(-1,1). NCDIF is the noncompensatory item index of the differential functioning of items and tests (DFIT) framework. SIBTEST's rate rose in every condition with unequal groups, reaching .37 in the most extreme one; the authors point to over-correction in its regression step. Lord's chi-square was above .05 in all conditions and rose slightly with unequal groups in almost all of them. The authors warn against ranking the three methods, because only NCDIF used cutoffs set from simulated data.

> "NCDIF was not affected by the focal group distribution. The Type I error rates were almost identical in all conditions. Focal group distribution had the most noticeable effect on SIBTEST. In all canteens the Type I error rate increased in the Focal:N(-1,1) condition."

## Discussion


## Related Claims
- [In simulated tests with multi-category items, the NCDIF index of item bias wrongly flagged about 5% of fair items, but more when a fifth of the items were strongly biased or an item discriminated weakly](polytomous-dfit-type-i-error-near-alpha.md) — related
- [Test length, focal group distribution, number of DIF items, and direction of DIF had little effect on detection rates](polytomous-dfit-factors-little-effect.md) — related
- [In simulated tests with five-category items, the DFIT framework's NC-DIF index flagged every item whose difficulty differed between groups and at most 1% of unbiased items](polytomous-dfit-effective-dif-detection-simulation.md) — related
- [Type I error rates of all three polytomous DIF indices increase as the number of DIF items and DIF magnitude increase](dif-type-i-error-increases-with-dif-items-and-magnitude.md) — related
- [In simulated tests, three methods for finding biased items detected large bias far more often than small bias, and usually did better with 1000 than with 500 examinees a group](polytomous-dif-detection-rate-factors.md) — related
