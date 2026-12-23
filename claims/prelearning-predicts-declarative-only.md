---
type: claim
title: "Pre-learning scores predicted post-learning declarative knowledge, but not procedural or total post-learning performance"
description: "Pre-learning scores predicted post-learning declarative knowledge, but not procedural or total post-learning performance"
id: prelearning-predicts-declarative-only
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
    i: "?"
    kind: causal
    rigour: 1
  - id: yang-2026-2
    resource: "https://doi.org/10.1007/s10639-026-13972-8"
    title: "Yang, Y., Kobir, M. H., Ahmed, T., Olsen, A. A., Deb, S., & Jones, J. (2026). Virtual reality vs. lecture-based learning in additive manufacturing: A quasi-experimental analysis using FABRICATE. Education and Information Technologies. https://doi.org/10.1007/s10639-026-13972-8"
    author: "Yang, Y., Kobir, M. H., Ahmed, T., Olsen, A. A., Deb, S., & Jones, J."
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# Pre-learning scores predicted post-learning declarative knowledge, but not procedural or total post-learning performance

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r1` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person
> **Design limits** · Yang 2026: no comparison group · Yang 2026 (2): no comparison group (read from the study by two models, 2026-12-23)

## Subclaims
`q2 i?` Pre-learning total score significantly predicted post-learning declarative percentage scores, accounting for approximately 9.1% of the variance; models predicting procedural and total post-learning scores were not significant. [→ Yang 2026](#yang-2026)
`q2 i?` Added interaction terms assessing moderating effects were not statistically significant. [→ Yang 2026 (2)](#yang-2026-2)

## Evidence

### Yang 2026

Yang, Y., Kobir, M. H., Ahmed, T., Olsen, A. A., Deb, S., & Jones, J. (2026). Virtual reality vs. lecture-based learning in additive manufacturing: A quasi-experimental analysis using FABRICATE. Education and Information Technologies. https://doi.org/10.1007/s10639-026-13972-8

`q2 · i?` · `causal · r1`

Series of multiple linear regression models on 48 combined-group data points pairing pre-learning metrics with post-learning outcomes; the significant model (Table 6) shows R Square 0.0907 with a positive slope of 0.2113 per pre-learning point.

> "Of all tested predictor-outcome combinations, only one reached statistical significance: pre-learning total score statistically significantly predicted post-learning declarative knowledge percentage scores."

### Yang 2026 (2)

Yang, Y., Kobir, M. H., Ahmed, T., Olsen, A. A., Deb, S., & Jones, J. (2026). Virtual reality vs. lecture-based learning in additive manufacturing: A quasi-experimental analysis using FABRICATE. Education and Information Technologies. https://doi.org/10.1007/s10639-026-13972-8

`q2 · i?` · `causal · r1`

Interaction terms added to the pre/post regression models on the same 48-point combined dataset are reported as producing no statistically significant moderating effects. The example given, Table 7, prints no interaction terms; it shows pre-learning declarative score significantly predicting post-learning declarative score (R² = 0.151, F = 8.2020, p < 0.01), which the article's text does not mention.

> "Furthermore, interaction terms were added to the models to assess potential moderating effects. However, no statistical significance was found."

## Discussion
Problems in the article itself, found on checking this page against it: Table 3's standard deviations for the declarative and procedural percentages (1.03% to 2.95%) cannot be SDs: the printed t of 2.0974 only follows if they are variances. The text says only pre-learning total score predicted a post-learning outcome, but Table 7 shows pre-learning declarative score also did (p < 0.01).

## Related Claims
- [Students' SRL scores significantly predict post-curriculum test performance above and beyond prior knowledge](srl-scores-predict-post-test-above-prior-knowledge.md) — related
- [The proportional frequency of individual argumentative utterances during group work predicted delayed content knowledge scores, even when controlling for pre-test scores and total time devoted to group work](argumentation-frequency-predicts-delayed-dck.md) — related
- [Self-rated technical familiarity did not reliably predict pre-learning performance](self-rated-familiarity-null-predictor.md) — related
