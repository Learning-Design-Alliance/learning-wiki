---
type: claim
title: "Source validation established location, not answer validity: a genuine quote with a wrong key was accepted, and a wrong explanation containing rubric terms received a maximal overlap hint"
description: "Source validation established location, not answer validity: a genuine quote with a wrong key was accepted, and a wrong explanation containing rubric terms received a maximal overlap hint"
id: source-validation-versus-answer-validity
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

# Source validation established location, not answer validity: a genuine quote with a wrong key was accepted, and a wrong explanation containing rubric terms received a maximal overlap hint

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q1`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q1 i?` The structural validator accepted a genuine source quote paired with a wrong answer key and rejected a fabricated quote or incorrect locator. [→ Sun 2026](#sun-2026)
`q1 i?` A deliberately incorrect short answer containing all rubric terms received a maximal concept-overlap hint but correctly remained pending human review. [→ Sun 2026 (2)](#sun-2026-2)

## Evidence

### Sun 2026

Sun, Zihao. (2026). From Source-Based Quizzes to Reteaching Decisions: A Practitioner Guide to ClassQuest. https://arxiv.org/abs/2611.02590

`q1 · i?` · `design · r2`

Source-validation audit cases varying a quote, locator, prompt or answer key while holding other properties fixed. Substring validation establishes only that "the quoted text occurs at the stated location", not entailment between passage, prompt and answer.

> "The structural validator accepted a genuine source quote paired with a wrong answer key, and accepted a genuine quote paired with an unrelated question. It rejected a fabricated quote and an incorrect locator."

### Sun 2026 (2)

Sun, Zihao. (2026). From Source-Based Quizzes to Reteaching Decisions: A Practitioner Guide to ClassQuest. https://arxiv.org/abs/2611.02590

`q1 · i?` · `design · r2`

A constructed case testing whether concept overlap is treated as final correctness: a wrong explanation with rubric words got the maximal hint score yet stayed pending, so it is not evidence of accurate automated semantic grading.

> "A deliberately incorrect short answer containing all rubric terms received a maximal overlap hint, but correctly remained pending review. This is evidence that the review boundary is preserved in that case."

## Discussion


## Related Claims
- [Validator false-negative cases reveal structural reasoning weaknesses, including answer-schema misinterpretation and internal inconsistency](code-gen-validator-fn-reasoning-weaknesses.md) — related
- [Injected provider failures produced recorded unavailability and zero fabricated hints, while valid and reentrant conditions stored 30 synthetic hints each](praxis-provider-failure-no-fabricated-hints.md) — related
