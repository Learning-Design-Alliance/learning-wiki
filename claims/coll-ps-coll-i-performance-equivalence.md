---
type: claim
title: "Performance did not differ reliably between the COLL-PS and COLL-I variants of the 4F model, but equivalence tests gave mixed results"
description: "Performance did not differ reliably between the COLL-PS and COLL-I variants of the 4F model, but equivalence tests gave mixed results"
id: coll-ps-coll-i-performance-equivalence
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: mixed
newest_evidence: 2026
sources:
  - id: conrardy-r-2026
    resource: "https://doi.org/10.3389/feduc.2026.1743287"
    title: "Conrardy R, Spannagel C and Stocker SR (2026). Fail, flip, fix, feed: impact on engagement and learning outcomes. Front. Educ. 11:1743287. https://doi.org/10.3389/feduc.2026.1743287"
    author: Conrardy R, Spannagel C and Stocker SR
    q: 3
    i: "?"
    kind: causal
    rigour: 2
  - id: conrardy-r-2026-2
    resource: "https://doi.org/10.3389/feduc.2026.1743287"
    title: "Conrardy R, Spannagel C and Stocker SR (2026). Fail, flip, fix, feed: impact on engagement and learning outcomes. Front. Educ. 11:1743287. https://doi.org/10.3389/feduc.2026.1743287"
    author: Conrardy R, Spannagel C and Stocker SR
    q: 3
    i: "?"
    kind: causal
    rigour: 2
---

# Performance did not differ reliably between the COLL-PS and COLL-I variants of the 4F model, but equivalence tests gave mixed results

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i?` TOST equivalence testing on Knowledge Test 1 showed COLL-PS and COLL-I performance was statistically equivalent (mean difference M = 0.983, p = .020, bounds ±2.776 points). [→ Conrardy R 2026](#conrardy-r-2026)
`q3 i?` After all four phases, three-sided equivalence testing on Knowledge Test 2 was inconclusive, with no reliable performance difference between conditions. [→ Conrardy R 2026 (2)](#conrardy-r-2026-2)

## Evidence

### Conrardy R 2026

Conrardy R, Spannagel C and Stocker SR (2026). Fail, flip, fix, feed: impact on engagement and learning outcomes. Front. Educ. 11:1743287. https://doi.org/10.3389/feduc.2026.1743287

`q3 · i?` · `causal · r2`

Randomized control experiment in Swiss secondary mathematics (221 students; n = 106 COLL-PS, n = 115 COLL-I) with equivalence margin ±0.5 SD. The TOST on Knowledge Test 1 found the groups "can be considered statistically equivalent" (M = 0.983, p = .020); a three-sided robustness check on the same test was inconclusive.

> "TOST results from the first performance test revealed a mean difference of M = 0.983 between both groups. The TOST procedure yielded a p-value of.020 (α = 0.05) with equivalence bounds of [−2.776,+2.776], providing evidence that performance in the two groups can be considered statistically equivalent."

### Conrardy R 2026 (2)

Conrardy R, Spannagel C and Stocker SR (2026). Fail, flip, fix, feed: impact on engagement and learning outcomes. Front. Educ. 11:1743287. https://doi.org/10.3389/feduc.2026.1743287

`q3 · i?` · `causal · r2`

Randomized control experiment, second performance test after all four phases; a class-level random intercept significantly improved model fit (χ2(1) = 15.218, p < 0.001) and the three-sided test outcome was "inconclusive", so no reliable difference between conditions was established; a TOST on the same test did support equivalence (mean difference 0.78, bounds ±3.986, p = .006).

> "Performing a three-sided equivalence test (Isager & Fitzgerald, 2025) again revealed inconclusive outcomes with equivalence CI spanning beyond ROPE (−0.866, 0.254) but neither estimate bounded above ROPE [t(−2.377), p = 1] nor below ROPE [t(0.575), p = 1] being significant."

## Discussion
Problems in the article itself, found on checking this page against it: The equivalence statistics cannot be right as printed: the text gives a Knowledge Test 1 mean difference of 0.983 but Table 3 gives 3.63 vs 3.19 (0.44); bounds of ±2.776 are said to be ±0.5 SD but the SD is 2.06 (±1.03); a p value of −0.005 is printed; and the engagement and effort rows for phases 3 and 4 in Table 4 are identical.

## Related Claims
- [In a Bayesian-reasoning replication, problem-solving prior to instruction (PS-I) showed no significant advantage over instruction-first (I-PS) on conceptual knowledge](ps-i-no-effect-conceptual-bayesian-replication.md) — related
- [No significant effect of order of phases on procedural knowledge in the Bayesian-reasoning replication](ps-i-no-effect-procedural-bayesian.md) — related
- [Self-reported mental effort did not reliably predict performance in the 4F-type design, and equivalence testing was inconclusive](mental-effort-no-performance-effect.md) — related
- [Self-reported engagement predicted performance on both posttests, explaining 7–11% of variance on day 1 and 6–17% on day 2](engagement-predicts-4f-performance.md) — related
