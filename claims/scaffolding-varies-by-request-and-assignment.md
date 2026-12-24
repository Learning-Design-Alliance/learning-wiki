---
type: claim
title: LLM scaffolding level varies systematically across student request types and across assignments, but high-assistance responses remain dominant
description: LLM scaffolding level varies systematically across student request types and across assignments, but high-assistance responses remain dominant
id: scaffolding-varies-by-request-and-assignment
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: suhyeon-lee-2026
    resource: "https://doi.org/10.48550/arxiv.2608.22993"
    title: "Suhyeon Lee, Juneha Baek, Jaehyeong Park, Donghyuk Shin. (2026). LLM Pedagogical Behavior in AI Tutoring Interactions. https://arxiv.org/abs/2608.22993 [doi:10.48550/arxiv.2608.22993](https://doi.org/10.48550/arxiv.2608.22993)"
    author: Suhyeon Lee, Juneha Baek, Jaehyeong Park, Donghyuk Shin
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# LLM scaffolding level varies systematically across student request types and across assignments, but high-assistance responses remain dominant

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Mean scaffolding level differed across assignments (Kruskal–Wallis H = 336.9, p < .001), e.g. 3.58 for the pandas assignment a3 versus 2.91 for the search-algorithm assignment a1, and among instructional requests ranged from 3.27 for contextual questions to 3.72 for writing requests, on a 0–4 scale where higher means more direct help; off-topic turns averaged 0.87. [→ Suhyeon Lee 2026](#suhyeon-lee-2026)

## Evidence

### Suhyeon Lee 2026

Suhyeon Lee, Juneha Baek, Jaehyeong Park, Donghyuk Shin. (2026). LLM Pedagogical Behavior in AI Tutoring Interactions. https://arxiv.org/abs/2608.22993 [doi:10.48550/arxiv.2608.22993](https://doi.org/10.48550/arxiv.2608.22993)

`q2 · i?` · `associational · r2`

Observational analysis of scaffolding levels across seven programming assignments and student dialogue-act categories in the StudyChat corpus; Figure 1 shows the per-assignment distribution and Table 9 the per-request-type means.

> "Scaffolding also varies across assignments (Kruskal–WallisH= 336.9 ,p<.001 ; Figure 1). For example, the pandas assignment a3 has a mean scaffolding level of 3.58, compared with 2.91 for the search-algorithm assignment a1."

## Discussion

## Related Claims

- [How genAI is used, not who uses it, predicts whether independent performance declines or improves](persistence-costs-concentrated-among-direct-solution-users.md) — the general claim this finding bears on, with the studies behind it
- [LLM scaffolding level is associated with the student's next dialogue act, and the association persists within broad request categories](scaffolding-associated-with-next-student-move.md) — related
- [Within a single LLM session, students' help-seeking shifts toward answer- and verification-seeking while explicit self-regulation modestly increases](within-session-hs-shifts-toward-closure-srl-increases.md) — related
- [LLM assistance value in VR instruction varies with instructional intent type](llm-assistance-value-varies-with-intent-type.md) — related
- [Prompt-count distributions differ significantly across assignments, with moderate prompting most common and extended prompting (10+) rare except in Algorithms (18.0%)](prompt-count-distributions-differ-across-assignments.md) — related
