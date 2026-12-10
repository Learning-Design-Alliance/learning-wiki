---
type: claim
title: In synthetic experiments, SPARFA-Trace concept knowledge state estimates become increasingly accurate over time and degrade as missing observations increase
description: In synthetic experiments, SPARFA-Trace concept knowledge state estimates become increasingly accurate over time and degrade as missing observations increase
id: sparfa-trace-synthetic-tracing-accuracy
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: weak
newest_evidence: 2013
recheck_by: 2016
sources:
  - id: lan-2013
    resource: "https://arxiv.org/abs/1312.5734v1"
    title: "Lan, Andrew S.; Studer, Christoph; Baraniuk, Richard G. (2013). Time-varying Learning and Content Analytics via Sparse Factor Analysis. https://arxiv.org/abs/1312.5734v1"
    author: Lan, Andrew S.; Studer, Christoph; Baraniuk, Richard G.
    q: 1
    i: "?"
    kind: design
    rigour: 2
---

# In synthetic experiments, SPARFA-Trace concept knowledge state estimates become increasingly accurate over time and degrade as missing observations increase

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q1`
> **Currency** · newest study 2013 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2016**: tool and model accuracy changes quickly

## Subclaims
`q1 i?` With all model parameters known, estimation of latent learner concept knowledge states became increasingly accurate as time proceeded, and performance decreased as the percentage of missing observations increased. [→ Lan 2013](#lan-2013)

## Evidence

### Lan 2013

Lan, Andrew S.; Studer, Christoph; Baraniuk, Richard G. (2013). Time-varying Learning and Content Analytics via Sparse Factor Analysis. https://arxiv.org/abs/1312.5734v1

`q1 · i?` · `design · r2`

Synthetic-data experiment (Fig. 3a) in which all learner, transition, and question parameters were known and only the Kalman filtering and smoothing portion ran, varying the percentage of observed response entries; estimates 'becomes increasingly accurate as time proceeds' while performance 'decreases as the percentage of missing observations increases'.

> "We observe that the estimation of learner concept knowledge states becomes increasingly accurate as time proceeds. The performance of SPARFA-Trace decreases as the percentage of missing observations increases."

## Discussion


## Related Claims
- [Synthetic-data experiments validate SPARFA factor estimation and benchmark against the K-SVD+ dictionary-learning baseline](sparfa-synthetic-validation-ksvd-benchmark.md) — related
- [SPARFA-Trace parameter estimation improves as the number of learners increases, remaining accurate even with 50 learners](sparfa-trace-parameter-estimation-scales-with-learners.md) — related
