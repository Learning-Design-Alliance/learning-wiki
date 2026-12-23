---
type: claim
title: Pre-reform parallel trends hold, with significant performance differences emerging only from 2020 onward, suggesting cumulative effects
description: Pre-reform parallel trends hold, with significant performance differences emerging only from 2020 onward, suggesting cumulative effects
id: parallel-trends-cumulative-effects
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: xu-c-2026
    title: Xu C 2026
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Pre-reform parallel trends hold, with significant performance differences emerging only from 2020 onward, suggesting cumulative effects

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: local conditions change quickly
> **Design limits** · Xu C 2026: groups were assigned but students were analysed as independent (read from the study by two models, 2026-12-23)

## Subclaims
`q2 i?` Event-study coefficients are insignificant before accreditation and become significant at the 1% level from 2020, with effects potentially cumulative over exposure years. [→ Xu C 2026](#xu-c-2026)

## Evidence

### Xu C 2026

Xu C, Duan Y, Tan Y and Chen X (2026) Beyond quality labels: do international accreditation–driven reforms improve internship performance? Evidence from China. Front. Educ. 11:1738688. https://doi.org/10.3389/feduc.2026.1738688

`q2 · i?` · `causal · r2`

Event-study parallel trend test (Figure 1) aggregating pre-periods to t = −3 and post-periods to t = 3 with 95% confidence intervals; coefficients are "not significant when t < 0", supporting the parallel-trends assumption.

> "Starting from the internship of senior students in 2020, the esti- mated coefficient becomes statistically significant at the 1% level, sug- gesting that international accreditation-driven reforms are associated with improved internship performance and may exhibit cumulative effects over time"

## Discussion
Problems in the article itself, found on checking this page against it: The models are said to include individual fixed effects, but each student is rated once (one senior-year internship), so such effects could not be estimated beside the program-by-period term; and the PSM-DID robustness column (Table 3, column 2) is identical to the baseline (0.0723, constant -0.9299, N = 2,487, R2 = 0.311).

## Related Claims
- [International accreditation-driven reforms are associated with higher internship performance in structured placement contexts](accreditation-reforms-higher-internship-performance.md) — a broader claim this one bears on
- [Cognitive flexibility's unique contribution to academic marks emerges only once EF components become differentiated, around Grades 4–6](flexibility-contribution-emerges-with-ef-differentiation.md) — related
- [Positive average grade effects appear only under COVID-laden treatment anchors, indicating such readings reflect the COVID shock rather than ChatGPT](covid-laden-anchors-produce-spurious-positive-grade-effect.md) — related
- [Accreditation-performance associations are significant in finance, trade, manufacturing, and technology placements but not in education and healthcare placements](industry-heterogeneity-internship-association.md) — related
- [Accreditation-performance associations are larger and more precisely estimated for female students than for male students](gender-heterogeneity-internship-association.md) — related
