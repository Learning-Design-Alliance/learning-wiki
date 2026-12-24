---
type: claim
title: "In simulated tests with five-category items, the DFIT framework's NC-DIF index flagged every item whose difficulty differed between groups and at most 1% of unbiased items"
description: "In simulated tests with five-category items, the DFIT framework's NC-DIF index flagged every item whose difficulty differed between groups and at most 1% of unbiased items"
id: polytomous-dfit-effective-dif-detection-simulation
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-09-26
evidence_strength: moderate
newest_evidence: 1996
recheck_by: 1999
sources:
  - id: flowers-1996
    resource: "https://eric.ed.gov/?id=ED401319"
    title: "Claudia P. Flowers, Chris Oshima & Nambury Raju (1996). A Description and Demonstration of the Polytomous-DFIT Framework. Paper presented at the Annual Meeting of the American Educational Research Association, New York. https://eric.ed.gov/?id=ED401319"
    author: "Claudia P. Flowers, Chris Oshima & Nambury Raju"
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# In simulated tests with five-category items, the DFIT framework's NC-DIF index flagged every item whose difficulty differed between groups and at most 1% of unbiased items

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 1996 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 1999**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In a simulation with graded-response data, NC-DIF detected all items that differed between groups in difficulty, with false positive rates of .01 or lower; the C-DIF index was less consistent, and items differing only in discrimination were often missed. [→ Flowers 1996](#flowers-1996)

## Evidence

### Flowers 1996

Claudia P. Flowers, Chris Oshima & Nambury Raju (1996). A Description and Demonstration of the Polytomous-DFIT Framework. Paper presented at the Annual Meeting of the American Educational Research Association, New York. https://eric.ed.gov/?id=ED401319

`q2 · i?` · `causal · r2`

Simulation generating graded-response data (five categories, 1,000 examinees per group, five replications per condition) with 20 or 40 items, equal or lower focal-group ability, 0% to 20% of items with differential item functioning (DIF), and DIF in one or both directions. An item was flagged when its index passed .016, the 99th percentile for 2,000 simulated DIF-free items. The authors note that the cutoff was tuned to this study and that the way DIF was built in may have made detection unusually easy.

> "The.'DFIT framework waseffective in identifyingDTF and DIF in polytomously-scoreddata for the conditionssimulated."

## Discussion


## Related Claims
- [In simulated tests with multi-category items, the NCDIF index of item bias wrongly flagged about 5% of fair items, but more when a fifth of the items were strongly biased or an item discriminated weakly](polytomous-dfit-type-i-error-near-alpha.md) — related
- [In simulated tests with five-category items, the DFIT indices often missed items that differed between groups only in discrimination, especially highly discriminating items](polytomous-dfit-nonuniform-high-a-not-detected.md) — related
- [Test length, focal group distribution, number of DIF items, and direction of DIF had little effect on detection rates](polytomous-dfit-factors-little-effect.md) — related
- [In simulated tests with five-category items, the DFIT framework's C-DIF index flagged biased items less consistently than its NC-DIF index](polytomous-c-dif-less-stable-than-nc-dif.md) — related
- [Type I error rates of all three polytomous DIF indices increase as the number of DIF items and DIF magnitude increase](dif-type-i-error-increases-with-dif-items-and-magnitude.md) — related
- [In simulated tests, three methods for finding biased items detected large bias far more often than small bias, and usually did better with 1000 than with 500 examinees a group](polytomous-dif-detection-rate-factors.md) — related
- [The chi-square significance test for NC-DIF is overly sensitive at large sample sizes, requiring an empirical cutoff value](nc-dif-chi-square-overly-sensitive-large-samples.md) — related
- [In simulated tests, the NCDIF index of item bias kept the same false-alarm rate when the two groups differed in ability, while SIBTEST's false-alarm rate rose](ncdif-type-i-error-robust-to-focal-distribution.md) — related
