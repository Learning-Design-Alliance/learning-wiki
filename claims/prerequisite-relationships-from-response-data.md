---
type: claim
title: Lower-triangular sparse transition matrices let prerequisite relationships among concepts be extracted purely from learner response data
description: Lower-triangular sparse transition matrices let prerequisite relationships among concepts be extracted purely from learner response data
id: prerequisite-relationships-from-response-data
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

# Lower-triangular sparse transition matrices let prerequisite relationships among concepts be extracted purely from learner response data

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q1`
> **Currency** · newest study 2013 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2016**: tool and model accuracy changes quickly

## Subclaims
`q1 i?` Under the lower-triangularity assumption on the knowledge state transition matrix, prerequisite relationships among concepts can be extracted purely from learner response data. [→ Lan 2013](#lan-2013)

## Evidence

### Lan 2013

Lan, Andrew S.; Studer, Christoph; Baraniuk, Richard G. (2013). Time-varying Learning and Content Analytics via Sparse Factor Analysis. https://arxiv.org/abs/1312.5734v1

`q1 · i?` · `design · r2`

Modeling statement tied to assumption A4, under which upper entries in the prior knowledge state represent 'pre-requisite concepts that are covered early in the course'; the article states extraction is 'possible to extract prerequisite relationships among concepts purely from learner response data'.

> "Using this assumption, it is possible to extract prerequisite relationships among concepts purely from learner response data."

## Discussion


## Related Claims
- [The framework generalizes under automatically generated Q-matrices without requiring expert annotation](automatic-qmatrix-extraction-generalization.md) — related
- [A prerequisite score derived from HawkesKT's mutual excitation parameters automatically discovers skill prerequisite relationships consistent with expert annotations](prerequisite-score-skill-relation-discovery.md) — related
- [DKVMN's correlation weights automatically discover underlying concepts of exercises without expert annotation](dkvmn-automatic-concept-discovery.md) — related
- [Modern LLMs can, to a significant extent, infer prerequisite skill relationships from skill names and descriptions alone in a zero-shot setting](llms-infer-prerequisite-relationships-zero-shot.md) — related
