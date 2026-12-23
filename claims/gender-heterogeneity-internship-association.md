---
type: claim
title: Accreditation-performance associations are larger and more precisely estimated for female students than for male students
description: Accreditation-performance associations are larger and more precisely estimated for female students than for male students
id: gender-heterogeneity-internship-association
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: mixed
newest_evidence: 2026
sources:
  - id: xu-c-2026
    title: Xu C 2026
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Accreditation-performance associations are larger and more precisely estimated for female students than for male students

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person
> **Design limits** · Xu C 2026: the intervention came bundled with another change; groups were assigned but students were analysed as independent (read from the study by two models, 2026-12-23)

## Subclaims
`q2 i?` The association is statistically significant among female students, while the coefficient for male students is comparatively smaller and less precisely estimated. [→ Xu C 2026](#xu-c-2026)

## Evidence

### Xu C 2026

Xu C, Duan Y, Tan Y and Chen X (2026) Beyond quality labels: do international accreditation–driven reforms improve internship performance? Evidence from China. Front. Educ. 11:1738688. https://doi.org/10.3389/feduc.2026.1738688

`q2 · i?` · `causal · r2`

Gender-stratified DID regressions (Table 4, columns 7–8) report did = 0.070*** (SE 0.012) for female students (n = 1,870) and did = 0.062* (SE 0.032) for male students (n = 495).

> "indicate that the association between accreditation exposure and supervisor-evaluated internship perfor- mance is statistically significant among female students, while the cor- responding coefficient for male students is comparatively smaller"

## Discussion
Problems in the article itself, found on checking this page against it: The models are said to include individual fixed effects, but each student is rated once (one senior-year internship), so such effects could not be estimated beside the program-by-period term; and the PSM-DID robustness column (Table 3, column 2) is identical to the baseline (0.0723, constant -0.9299, N = 2,487, R2 = 0.311).

## Related Claims
- [International accreditation-driven reforms are associated with higher internship performance in structured placement contexts](accreditation-reforms-higher-internship-performance.md) — a broader claim this one bears on
- [Male students show stronger causal effects of motivational climate on anxiety and average mark than female students](male-stronger-climate-effects.md) — related
- [Treatment effects on evaluations of female instructors appear concentrated among male students, though the male-versus-female difference is not statistically significant](student-sex-moderation-female-instructor-ratings.md) — related
- [Pre-reform parallel trends hold, with significant performance differences emerging only from 2020 onward, suggesting cumulative effects](parallel-trends-cumulative-effects.md) — related
