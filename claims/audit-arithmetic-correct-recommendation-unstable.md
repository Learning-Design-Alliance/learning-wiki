---
type: claim
title: "Enumerated audit: counting logic matched the oracle in all 5,456 configurations, yet 4,141 of 5,278 recommendations crossed a category between extreme completions of unknown outcomes"
description: "Enumerated audit: counting logic matched the oracle in all 5,456 configurations, yet 4,141 of 5,278 recommendations crossed a category between extreme completions of unknown outcomes"
id: audit-arithmetic-correct-recommendation-unstable
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: weak
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: sun-2026
    resource: "https://arxiv.org/abs/2611.02590"
    title: "Sun, Zihao. (2026). From Source-Based Quizzes to Reteaching Decisions: A Practitioner Guide to ClassQuest. https://arxiv.org/abs/2611.02590"
    author: Sun, Zihao
    q: 1
    i: "?"
    kind: design
    rigour: 2
  - id: sun-2026-2
    resource: "https://arxiv.org/abs/2611.02590"
    title: "Sun, Zihao. (2026). From Source-Based Quizzes to Reteaching Decisions: A Practitioner Guide to ClassQuest. https://arxiv.org/abs/2611.02590"
    author: Sun, Zihao
    q: 1
    i: "?"
    kind: design
    rigour: 2
---

# Enumerated audit: counting logic matched the oracle in all 5,456 configurations, yet 4,141 of 5,278 recommendations crossed a category between extreme completions of unknown outcomes

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q1`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q1 i?` All 5,456 single-item configurations matched the independent arithmetic oracle. [→ Sun 2026](#sun-2026)
`q1 i?` Of the 5,278 configurations with at least three scored answers, 4,141 crossed a recommendation category between the two extreme completions of pending and missing outcomes. [→ Sun 2026 (2)](#sun-2026-2)

## Evidence

### Sun 2026

Sun, Zihao. (2026). From Source-Based Quizzes to Reteaching Decisions: A Practitioner Guide to ClassQuest. https://arxiv.org/abs/2611.02590

`q1 · i?` · `design · r2`

An exhaustive enumeration of non-negative count tuples for one item at roster size 30, checked against an independent oracle on a Linux VM without model inference. Zero mismatches were found across 5,456 configurations.

> "All 5,456 single-item configurations matched the arithmetic oracle. This provides evidence that the audited counting logic handles the enumerated states as intended. It does not establish that a recommendation based on those counts is justified."

### Sun 2026 (2)

Sun, Zihao. (2026). From Source-Based Quizzes to Reteaching Decisions: A Practitioner Guide to ClassQuest. https://arxiv.org/abs/2611.02590

`q1 · i?` · `design · r2`

The same enumerated artificial state space, comparing recommendation categories under all-incorrect versus all-correct completions of pending and missing outcomes for configurations with at least three scored answers. The authors warn these counts "should not be reported as a classroom error rate."

> "Of the 5,278 configurations with at least three scored answers, 4,141 crossed a recommendation category between the two extreme completions of unknown outcomes."

## Discussion


## Related Claims
- The companion's completion-sensitivity and opportunity checks matched independent oracles across all tested configurations — related
- [In a constructed test case, three correct answers from one learner were enough for the ClassQuest report to suggest moving the class on](three-answers-one-learner-progression-suggestion.md) — a narrower finding that bears on this claim
- [Numeral comparison, but not quantity enumeration, uniquely accounts for variation in basic calculation fluency](numeral-comparison-unique-calculation-fluency.md) — related
- [In a constructed test case, the ClassQuest report labelled learners missing on an item that was never offered to them](unoffered-item-labelled-missing.md) — related
