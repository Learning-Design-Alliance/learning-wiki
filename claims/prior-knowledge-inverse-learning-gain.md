---
type: claim
title: Prior knowledge was strongly inversely correlated with knowledge gain, with a more predictable prior-knowledge-to-gain relationship in the VR group than the lecture group
description: Prior knowledge was strongly inversely correlated with knowledge gain, with a more predictable prior-knowledge-to-gain relationship in the VR group than the lecture group
id: prior-knowledge-inverse-learning-gain
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: yang-2026
    resource: "https://doi.org/10.1007/s10639-026-13972-8"
    title: "Yang, Y., Kobir, M. H., Ahmed, T., Olsen, A. A., Deb, S., & Jones, J. (2026). Virtual reality vs. lecture-based learning in additive manufacturing: A quasi-experimental analysis using FABRICATE. Education and Information Technologies. https://doi.org/10.1007/s10639-026-13972-8"
    author: "Yang, Y., Kobir, M. H., Ahmed, T., Olsen, A. A., Deb, S., & Jones, J."
    q: 2
    i: 3
    kind: causal
    rigour: 2
  - id: yang-2026-2
    resource: "https://doi.org/10.1007/s10639-026-13972-8"
    title: "Yang, Y., Kobir, M. H., Ahmed, T., Olsen, A. A., Deb, S., & Jones, J. (2026). Virtual reality vs. lecture-based learning in additive manufacturing: A quasi-experimental analysis using FABRICATE. Education and Information Technologies. https://doi.org/10.1007/s10639-026-13972-8"
    author: "Yang, Y., Kobir, M. H., Ahmed, T., Olsen, A. A., Deb, S., & Jones, J."
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# Prior knowledge was strongly inversely correlated with knowledge gain, with a more predictable prior-knowledge-to-gain relationship in the VR group than the lecture group

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r1`–`r2` · `q2` · `i3` large
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person
> **Design limits** · Yang 2026 (2): the intervention came bundled with another change; groups were assigned but students were analysed as independent (read from the study by two models, 2026-12-23)

## Subclaims
`q2 i3` Pre-learning performance and knowledge gain showed a strong negative Pearson correlation (r = -0.88), suggesting a ceiling effect. [→ Yang 2026](#yang-2026)
`q2 i?` The OLS model for the VR group explained 90.6% of gain variance versus 68.5% for the lecture group, with the lecture group showing a steeper negative coefficient (β = -0.9219 vs. β = -0.8103). [→ Yang 2026 (2)](#yang-2026-2)

## Evidence

### Yang 2026

Yang, Y., Kobir, M. H., Ahmed, T., Olsen, A. A., Deb, S., & Jones, J. (2026). Virtual reality vs. lecture-based learning in additive manufacturing: A quasi-experimental analysis using FABRICATE. Education and Information Technologies. https://doi.org/10.1007/s10639-026-13972-8

`q2 · i3` · `causal · r2`

Pearson correlation matrices (Fig. 4) computed over combined VR and lecture data on pre-learning performance and percentage knowledge gain; the article reports r = -0.88 and attributes the pattern to a possible ceiling effect regardless of modality.

> "the Pearson correlation matrix revealed a strong, negative linear relationship between pre-learning performance and knowledge gain (r = -0.88), indicating that participants with greater prior knowledge tended to exhibit smaller improvements in learning outcomes."

### Yang 2026 (2)

Yang, Y., Kobir, M. H., Ahmed, T., Olsen, A. A., Deb, S., & Jones, J. (2026). Virtual reality vs. lecture-based learning in additive manufacturing: A quasi-experimental analysis using FABRICATE. Education and Information Technologies. https://doi.org/10.1007/s10639-026-13972-8

`q2 · i?` · `causal · r1`

Separate OLS regressions of prior knowledge on knowledge gain per modality: VR group R² = 0.906 (F-statistic 183.1000, 21 observations) versus lecture group R² = 0.685; both relationships were statistically significant (p < .001). R² values are variance explained, not effect sizes.

> "The regression model for the VR group explained 90.6% variability (R² = 0.906), meaning existing knowledge accounted for 90.6% of the variance in learning outcomes, which suggests a highly consistent relationship between these two factors."

## Discussion
Problems in the article itself, found on checking this page against it: Table 3's standard deviations for the declarative and procedural percentages (1.03% to 2.95%) cannot be SDs: the printed t of 2.0974 only follows if they are variances. The text says only pre-learning total score predicted a post-learning outcome, but Table 7 shows pre-learning declarative score also did (p < 0.01).

## Related Claims
- [GPA is strongly positively correlated with knowledge gain across all three teaching methods (r = 0.708)](gpa-strong-positive-correlation-knowledge-gain.md) — related
- [Ergonomics-course knowledge correlated significantly with education level and work experience, while other courses' correlations were non-significant](ergonomics-course-knowledge-demographic-correlations.md) — related
- [Self-rated technical familiarity did not reliably predict pre-learning performance](self-rated-familiarity-null-predictor.md) — related
