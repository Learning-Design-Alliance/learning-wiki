---
type: claim
title: Self-rated technical familiarity did not reliably predict pre-learning performance
description: Self-rated technical familiarity did not reliably predict pre-learning performance
id: self-rated-familiarity-null-predictor
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: weak
newest_evidence: 2026
sources:
  - id: yang-2026
    resource: "https://doi.org/10.1007/s10639-026-13972-8"
    title: "Yang, Y., Kobir, M. H., Ahmed, T., Olsen, A. A., Deb, S., & Jones, J. (2026). Virtual reality vs. lecture-based learning in additive manufacturing: A quasi-experimental analysis using FABRICATE. Education and Information Technologies. https://doi.org/10.1007/s10639-026-13972-8"
    author: "Yang, Y., Kobir, M. H., Ahmed, T., Olsen, A. A., Deb, S., & Jones, J."
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# Self-rated technical familiarity did not reliably predict pre-learning performance

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person
> **Design limits** · Yang 2026: no comparison group (read from the study by two models, 2026-12-23)

## Subclaims
`q2 i?` Linear regressions of self-rated manufacturing, AM, and PBF familiarity on pre-learning performance were not statistically significant. [→ Yang 2026](#yang-2026)

## Evidence

### Yang 2026

Yang, Y., Kobir, M. H., Ahmed, T., Olsen, A. A., Deb, S., & Jones, J. (2026). Virtual reality vs. lecture-based learning in additive manufacturing: A quasi-experimental analysis using FABRICATE. Education and Information Technologies. https://doi.org/10.1007/s10639-026-13972-8

`q2 · i?` · `causal · r1`

Multiple linear regression on 48 combined-group data points testing three self-rated familiarity predictors against pre-learning total, declarative, and procedural scores; only the R² = 0.0098 total-score model is quoted and the declarative and procedural models were similarly null.

> "The first model with the total score (Table 4) explained only 1% of the variance in pre-learning total scores (R2=0.0098, adjusted R2=-0.0577), and was not statistically significant."

## Discussion
Problems in the article itself, found on checking this page against it: Table 3's standard deviations for the declarative and procedural percentages (1.03% to 2.95%) cannot be SDs: the printed t of 2.0974 only follows if they are variances. The text says only pre-learning total score predicted a post-learning outcome, but Table 7 shows pre-learning declarative score also did (p < 0.01).

## Related Claims
- [In an exploratory clustering of 48 students, the three with the broadest familiarity across manufacturing, 3D printing and powder bed fusion averaged the highest pre-learning scores](hdbscan-familiarity-profiles-prelearning.md) — reports the opposite
- [Pre-learning scores predicted post-learning declarative knowledge, but not procedural or total post-learning performance](prelearning-predicts-declarative-only.md) — related
- [Self-assessment does not statistically significantly predict performance in cybersecurity games](self-assessment-not-reliable-cybersecurity-game-predictor.md) — related
- [A well-designed prerequisite test statistically significantly predicts game score and levels completed in cybersecurity game G1, and adding confidence assessment roughly doubles the model's R²](prerequisite-test-predicts-cybersecurity-game-performance.md) — related
- [Prior knowledge was strongly inversely correlated with knowledge gain, with a more predictable prior-knowledge-to-gain relationship in the VR group than the lecture group](prior-knowledge-inverse-learning-gain.md) — related
