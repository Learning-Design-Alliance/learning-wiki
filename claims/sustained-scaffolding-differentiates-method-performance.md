---
type: claim
title: "In LLM tutoring of a simulated student, higher-scoring prompt-optimization methods kept scaffolding across turns while lower-scoring ones did more of the work for the student"
description: "In LLM tutoring of a simulated student, higher-scoring prompt-optimization methods kept scaffolding across turns while lower-scoring ones did more of the work for the student"
id: sustained-scaffolding-differentiates-method-performance
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-21
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: unggi-lee-2026
    resource: "https://doi.org/10.48550/arXiv.2605.27088"
    title: "Unggi Lee, Minchul Shin, Yeil Jeong, Sookbun Lee, Jeongsu Moon, Kyungtae Joo, Eunjoo Lee, Hoilym Kwon. (2026). LLMs Are Already Good Tutors: Training-Free Prompt Optimization for Pedagogical Math Tutoring. arXiv preprint. [doi:10.48550/arXiv.2605.27088](https://doi.org/10.48550/arXiv.2605.27088)"
    author: Unggi Lee, Minchul Shin, Yeil Jeong, Sookbun Lee, Jeongsu Moon, Kyungtae Joo, Eunjoo Lee, Hoilym Kwon
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# In LLM tutoring of a simulated student, higher-scoring prompt-optimization methods kept scaffolding across turns while lower-scoring ones did more of the work for the student

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` With a simulated student, high-performance methods (top 6 of the compared methods on the reward score Rtotal) maintain consistently higher Scaffold codes than low-performance methods (+9.8pp at T1, +8.8pp at T5), while low performers substitute direct Execution codes by 3–5pp across mid-late turns. [→ Unggi Lee 2026](#unggi-lee-2026)

## Evidence

### Unggi Lee 2026

Unggi Lee, Minchul Shin, Yeil Jeong, Sookbun Lee, Jeongsu Moon, Kyungtae Joo, Eunjoo Lee, Hoilym Kwon. (2026). LLMs Are Already Good Tutors: Training-Free Prompt Optimization for Pedagogical Math Tutoring. arXiv preprint. [doi:10.48550/arXiv.2605.27088](https://doi.org/10.48550/arXiv.2605.27088)

`q2 · i?` · `causal · r1`

Polya phase progression analysis (§4.3, Figure 4 right): 82 codes mapped to Polya's problem-solving phases and tracked across dialog turns for top-6 vs. bottom-6 methods by Rtotal under NoThink. Scaffold codes dominate every turn (49–73%). All dialogs used a simulated student, not real learners.

> "Sustained scaffold-ing-continuing to guide rather than execute on the student's behalf-is the key behavioral differentiator between high- and low-performing optimization methods."

## Discussion


## Related Claims
- [In LLM tutoring of a simulated student, higher-scoring dialogs used fewer step-by-step instructions and more exploratory questions, with more praise in the last turn](successful-dialogs-fewer-stepwise-more-exploratory.md) — related
- [Scaffolded assistant support marks richer constructive participation at the conversation level across all six task settings](scaffolded-support-constructive-participation.md) — related
- [Each agent role produces a distinct qualitative interaction pattern: Tutee elicits scaffolded cognitive acts, Peer sustains collaborative elaboration, Challenger prompts metacognitive self-monitoring, and Control collapses into turn-closing](role-specific-interaction-patterns.md) — related
