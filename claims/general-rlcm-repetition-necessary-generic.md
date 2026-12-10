---
type: claim
title: Under general RLCMs, each attribute being required by at least three items is necessary for generic identifiability of the Q-matrix and model parameters
description: Under general RLCMs, each attribute being required by at least three items is necessary for generic identifiability of the Q-matrix and model parameters
id: general-rlcm-repetition-necessary-generic
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: weak
newest_evidence: 2019
sources:
  - id: gu-and-xu-2019
    resource: "https://arxiv.org/abs/1810.03819"
    title: "Yuqi Gu and Gongjun Xu. (2019). Suﬃcient and Necessary Conditions for the Identiﬁability of the Q-matrix. https://arxiv.org/abs/1810.03819"
    author: Yuqi Gu and Gongjun Xu
    q: 2
    i: "?"
    kind: theoretical
    rigour: "?"
---

# Under general RLCMs, each attribute being required by at least three items is necessary for generic identifiability of the Q-matrix and model parameters

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · theoretical `r?` · `q2`
> **Currency** · newest study 2019 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Under a general RLCM, Condition C (repetition) from Theorem 1 is necessary for generic identifiability of (Q, Θ, p); violating it makes the model not generically identifiable. [→ Gu and & Xu 2019](#gu-and-xu-2019)

## Evidence

### Gu and & Xu 2019

Yuqi Gu and Gongjun Xu. (2019). Suﬃcient and Necessary Conditions for the Identiﬁability of the Q-matrix. https://arxiv.org/abs/1810.03819

`q2 · i?` · `theoretical · r?`

Theorem 3, an analytical result in Section 5, establishes that under a general RLCM "Condition C in Theorem 1 is necessary for generic identiﬁability of (Q, Θ,p)", so the repetition requirement cannot be relaxed when the Q-matrix is unknown.

> "Under a general RLCM, Condition C in Theorem 1 is necessary for generic identiﬁability of (Q, Θ,p)."

## Discussion


## Related Claims
- [Under the DINA model, an attribute required by only one item precludes generic identifiability, while identifiability with two-attribute measurement depends on Q-matrix structure](dina-generic-identifiability-attribute-repetition.md) — a narrower finding that bears on this claim
- [Under the DINA model, Q-matrix completeness, distinctness, and at least three 1s per column are necessary and sufficient for strict joint identifiability of the Q-matrix and model parameters](dina-strict-identifiability-abc-conditions.md) — related
- [Under general RLCMs, two nonoverlapping generically complete submatrices plus an extra 1 per column suffice for generic identifiability, and generic completeness of Q is necessary](general-rlcm-generic-completeness-conditions.md) — related
- [With partial Q-matrix information, items whose learned row requires more attributes are harder to estimate](partial-information-q-matrix-item-recovery.md) — related
- [Q-matrix identifiability weakens without a complete matrix or known guessing parameters, and some Q-matrices cannot be distinguished from alternatives](q-matrix-identifiability-weaker-conditions.md) — related
