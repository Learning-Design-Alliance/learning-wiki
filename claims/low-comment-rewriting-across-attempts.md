---
type: claim
title: "Students rarely rewrite specification comments: within the first 10 attempts, Unchanged (48.4%) and New (41.3%) dominate while substantial revisions total only 4.4%"
description: "Students rarely rewrite specification comments: within the first 10 attempts, Unchanged (48.4%) and New (41.3%) dominate while substantial revisions total only 4.4%"
id: low-comment-rewriting-across-attempts
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
sources:
  - id: rq2-mod
    title: rq2-mod
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# Students rarely rewrite specification comments: within the first 10 attempts, Unchanged (48.4%) and New (41.3%) dominate while substantial revisions total only 4.4%

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · no dated study recorded · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Most comment writing and modification occurred early; within the first 10 attempts, Unchanged comments were 48.4%, New 41.3%, Deleted 6.0%, and Light Modification, Heavy Modification, and Full Rewrite together only 4.4%. [→ rq2-mod](#rq2-mod)

## Evidence

### rq2-mod

Nasser Giacaman, Valerio Terragni, Paul Denny, and Viraj Kumar. 2026. Commenting with Copilot: A Taxonomy and Multi-Year Analysis of Student Code-Generation Specifications. Proceedings of the 2nd ACM Virtual Global Computing Education Conference (SIGCSE Virtual 2026). https://doi.org/10.48550/arXiv.2607.10674

`q2 · i?` · `associational · r2`

Pooled modification analysis across all three exercises and four yearly cohorts (Figure 1), covering 124,201 extracted comments (91.0% overall) in the first 10 attempts, with modification levels assigned automatically using Levenshtein similarity thresholds. No effect size is printed.

> "Within this window,Unchanged(48.4%) andNew(41.3%) dominate, followed byDeleted(6.0%);Light Modification,Heavy Modification, andFull Rewritetogether account for only 4.4%."

## Discussion

## Related Claims

- [Diagnostic Review revisions contained larger shares of meaning-change, organization, and content/argument work, while Control revisions remained more dependent on surface-level editing](revision-architecture-meaning-change-versus-surface.md) — the general claim this finding bears on, with the studies behind it
- [Comment revision effort concentrates on Multi-Step-Block and other procedural constructs, with the widest flows ending in Heavy Modification](revision-hotspots-multi-step-block-heavy-modification.md) — a narrower finding that bears on this claim
- [Low comment rewriting does not imply a smooth process: students describe the main effort as verifying generated code rather than revising prompts](verification-burden-shifts-work-from-rewriting-to-reviewing.md) — related
- [Student comments directing AI code generation are dominated by What comments, with How comments second and Why comments rare](what-comments-dominate-student-ai-specifications.md) — related
- [Most adopters report unchanged or reduced grading time, while designing a specifications grading system requires substantial time](specs-grading-instructor-time-investment.md) — related
