---
type: claim
title: "On newer course content, Diagnostic and General LLM feedback were associated with fewer attempts than no feedback and Single-Issue feedback was not; Single-Issue feedback reduced attempts more on older content"
description: "On newer course content, Diagnostic and General LLM feedback were associated with fewer attempts than no feedback and Single-Issue feedback was not; Single-Issue feedback reduced attempts more on older content"
id: attempt-reduction-varies-by-course-part
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: weak
newest_evidence: 2026
sources:
  - id: tsvetomila-mihaylova-2026
    resource: "https://doi.org/10.48550/arxiv.2605.16933"
    title: "Tsvetomila Mihaylova, Evanfiya Logacheva, Arto Hellas, Jing Fan, Francisco Castro, Bita Akram, Narges Norouzi, Peter Brusilovsky, Juho Leinonen. (2026). The Effects of Structured LLM-Generated Feedback on Programming Assignment Performance. https://arxiv.org/abs/2605.16933 [doi:10.48550/arxiv.2605.16933](https://doi.org/10.48550/arxiv.2605.16933)"
    author: Tsvetomila Mihaylova, Evanfiya Logacheva, Arto Hellas, Jing Fan, Francisco Castro, Bita Akram, Narges Norouzi, Peter Brusilovsky, Juho Leinonen
    q: 3
    i: "?"
    kind: causal
    rigour: 2
---

# On newer course content, Diagnostic and General LLM feedback were associated with fewer attempts than no feedback and Single-Issue feedback was not; Single-Issue feedback reduced attempts more on older content

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i?` For New Content, Diagnostic Feedback and General Feedback were associated with fewer attempts than No Feedback and Single-Issue Feedback was not; Single-Issue Feedback reduced attempts more for Old Content than for New Content; no significant attempt difference between parts appeared in the No Feedback condition. [→ Tsvetomila Mihaylova 2026](#tsvetomila-mihaylova-2026)

## Evidence

### Tsvetomila Mihaylova 2026

Tsvetomila Mihaylova, Evanfiya Logacheva, Arto Hellas, Jing Fan, Francisco Castro, Bita Akram, Narges Norouzi, Peter Brusilovsky, Juho Leinonen. (2026). The Effects of Structured LLM-Generated Feedback on Programming Assignment Performance. https://arxiv.org/abs/2605.16933 [doi:10.48550/arxiv.2605.16933](https://doi.org/10.48550/arxiv.2605.16933)

`q3 · i?` · `causal · r2`

NB-GLMM on attempts with hint type × course part interaction (Table 3). Single-Issue × Old Content β=−0.131 (HDI [−0.248, −0.018]); General × Old Content β=−0.107 (HDI including zero). For New Content the coefficients were −0.217 for Diagnostic, −0.129 for General and −0.034 for Single-Issue (HDI including zero). Feedback type was assigned at random for each assignment a student attempted. Unlike time to success, no significant between-part difference appeared without feedback.

> "For the New Content , again the Diagnostic Feedback is associated with fewer attempts, but interestingly, the General Feedback , which also hints to solution, shows a reduced number of attempts. For the Old Content , the Single-Issue Feedback is associated with fewer Attempts to Success."

## Discussion


## Related Claims
- [Advanced students showed reduced attempts with all hint types, while novices did not clearly benefit and made slightly more submissions with Single-Issue Feedback](advanced-students-attempt-reduction-novices-not.md) — related
- [All three LLM feedback types credibly reduced attempts to success relative to the baseline, with the largest reduction for Diagnostic Feedback](llm-feedback-fewer-attempts.md) — a broader claim this one bears on
- [On newer course material only diagnostic LLM feedback, which names errors without suggesting fixes, significantly shortened time to a correct solution, while single-issue feedback worked better on older material](content-recency-moderates-feedback-effectiveness.md) — related
- [All three LLM-generated feedback types are associated with faster time to solution than a compiler-errors-only baseline, with Single-Issue Feedback showing the largest reduction](llm-feedback-faster-time-to-solution.md) — related
- [Student-voted Good feedback was associated with far fewer attempts and shorter solution times than Poor feedback, and thematic analysis identified outdated references and false positives as common failure modes](student-voted-poor-feedback-failure-modes.md) — related
- [Feedback type did not affect whether students solved assignments; solution rates were very similar across all conditions](feedback-type-no-effect-solution-rates.md) — related
- [All feedback conditions, including performance-unrelated feedback, speed 3-year-olds' responding relative to no feedback](any-feedback-speeds-3-year-old-flanker-responses.md) — related
