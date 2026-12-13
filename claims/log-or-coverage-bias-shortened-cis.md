---
type: claim
title: Low CI coverage for the log OR under small samples stems from bias persisting while CIs shorten as the number of studies increases
description: Low CI coverage for the log OR under small samples stems from bias persisting while CIs shorten as the number of studies increases
id: log-or-coverage-bias-shortened-cis
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-13
evidence_strength: moderate
newest_evidence: 2018
sources:
  - id: lin-l-2018
    title: Lin L 2018
    q: 2
    i: "?"
    kind: theoretical
    rigour: 3
---

# Low CI coverage for the log OR under small samples stems from bias persisting while CIs shorten as the number of studies increases

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · theoretical `r3` · `q2`
> **Currency** · newest study 2018 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` For the log OR, CI coverage dropped dramatically when the number of studies and between-study variance were large, because bias remained while CIs became shorter. [→ Lin L 2018](#lin-l-2018)

## Evidence

### Lin L 2018

Lin L (2018) Bias caused by sampling error in meta-analysis with small sample sizes. PLoS ONE 13(9): e0204056. https://doi.org/10.1371/journal.pone.0204056

`q2 · i?` · `theoretical · r3`

Simulation results for the log OR (Table 2, Fig 3); with τ = 0, θ = 1.5, and sample sizes 5–10, bias was −0.30 and coverage fell from 97.8% (N = 5) to 82.5% (N = 50), with non-covering CIs "all below θ" — the log OR underestimated the true value.

> "As the number of studies increased to N = 50 and other parameters unchanged, the bias was still −0.30, but the CI coverage decreased to 82.5%. The CIs of the meta-analyses not covering θ were all below θ. Therefore, the low CI coverage was likely because the CI became shorter as the number of studies N increased while the bias remained."

## Discussion


## Related Claims
- [In simulation, pooled and linear trend HETOP models reduce standard deviation estimate bias relative to separate HETOP models at group sample sizes of 10 and 25](pooled-hetop-reduces-sd-bias-small-samples.md) — related
- [In simulation, the fully pooled HETOP model had the lowest SD RMSEs under constant SD conditions and the trend HETOP model the lowest under trend SD conditions](pooled-hetop-rmse-lowest-under-matching-sd-structure.md) — related
