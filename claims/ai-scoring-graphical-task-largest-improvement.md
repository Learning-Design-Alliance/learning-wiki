---
type: claim
title: The largest improvement in AI–TA agreement occurred for the graphical task, with R2 rising from 0.003 in 2024 to 0.803 in 2026
description: The largest improvement in AI–TA agreement occurred for the graphical task, with R2 rising from 0.003 in 2024 to 0.803 in 2026
id: ai-scoring-graphical-task-largest-improvement
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: gerd-kortemeyer-2026
    resource: "https://arxiv.org/abs/2611.35894"
    title: "Gerd Kortemeyer. (2026). What a difference two years make: AI-assisted scoring of a handwritten physics exam. arXiv. https://arxiv.org/abs/2611.35894"
    author: Gerd Kortemeyer
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# The largest improvement in AI–TA agreement occurred for the graphical task, with R2 rising from 0.003 in 2024 to 0.803 in 2026

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` For the graphical T–s diagram part, 2024 showed almost no linear association (slope 0.056, R2 = 0.003), while 2026 reached slope 0.889 and R2 = 0.803. [→ Gerd Kortemeyer 2026](#gerd-kortemeyer-2026)

## Evidence

### Gerd Kortemeyer 2026

Gerd Kortemeyer. (2026). What a difference two years make: AI-assisted scoring of a handwritten physics exam. arXiv. https://arxiv.org/abs/2611.35894

`q2 · i?` · `design · r2`

Matched-cohort regression of AI on TA scores for the graphical representation part on the same 252 exams at 100% coverage. "The largest change in R2 occurs for the graphical task"; by 2026 the slope was 0.889 and R2 = 0.803, with the offset decreasing from about 1.74 to 0.48 points.

> "The largest change in R2 occurs for the graphical task in Part 2(a). In 2024 the slope is 0.056 and R2 = 0.003, indicating almost no linear association between the AI and TA scores."

## Discussion


## Related Claims
- [The 2026 direct-PDF scoring workflow showed substantially stronger agreement with TA scores for the analytical and numerical selected parts, with R2 rising to 0.888 and 0.743](ai-scoring-agreement-2026-analytical-numerical-parts.md) — related
- [For complete-exam raw totals, the 2026 unfiltered fit reached slope 0.997 and R2 = 0.937, versus R2 of 0.43–0.48 for the earlier systems](ai-scoring-2026-grand-total-unit-slope.md) — related
- [AI grading of hand-drawn graphics shows no correlation with TA grades, unlike mathematical derivation parts](hand-drawn-graphics-ai-grading-unreliable.md) — reports the opposite
- [Automated grading was substantially less reliable for graphical solutions than mathematical derivations, and showed high precision but low recall in identifying passing exam solutions](ethel-grading-reliability-format-precision-recall.md) — a broader claim this one bears on
