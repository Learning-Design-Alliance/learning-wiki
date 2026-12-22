---
type: claim
title: The human-refined framework improved human agreement substantially but produced only modest gains for ICL-based LLM annotation
description: The human-refined framework improved human agreement substantially but produced only modest gains for ICL-based LLM annotation
id: human-refined-framework-gains-humans-not-llms
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-12-22
recheck_by: 2029
sources:
  - id: lan-anh-do-2026
    resource: "https://doi.org/10.48550/arxiv.2607.28651"
    title: "Lan Anh Do, Hanling Jiang, Shuchin Aeron, Ayanna K. Thomas. (2026). Measuring Cognitive Engagement in Collaborative Discourse with an Extended ICAP Framework: Comparing Human Annotation, In-Context Learning, and Reflective LLM Agents. https://arxiv.org/abs/2607.28651 [doi:10.48550/arxiv.2607.28651](https://doi.org/10.48550/arxiv.2607.28651)"
    author: Lan Anh Do, Hanling Jiang, Shuchin Aeron, Ayanna K. Thomas
    q: 2
    i: "?"
    kind: design
    rigour: 3
---

# The human-refined framework improved human agreement substantially but produced only modest gains for ICL-based LLM annotation

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r3` · `q2`
> **Currency** · newest study 2026 · checked against its sources 2026-12-22 (automated, 1 of 1 entry) · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Moving from Criteria Version 1 to Version 2 raised human–human agreement (QWK from 0.906 to 0.998, about +0.10; Randolph's κ from 0.705 to 0.986) but changed GPT-5.2 (ICL) human–machine QWK little: 0.631 to 0.635 overall, and 0.655 (Version 1, Stages 1–2) to 0.593 (Version 2, Stage 3); the paper's prose summarises the change as ∆QWK ≈ 0.01–0.04. [→ Lan Anh Do 2026](#lan-anh-do-2026)

## Evidence

### Lan Anh Do 2026

Lan Anh Do, Hanling Jiang, Shuchin Aeron, Ayanna K. Thomas. (2026). Measuring Cognitive Engagement in Collaborative Discourse with an Extended ICAP Framework: Comparing Human Annotation, In-Context Learning, and Reflective LLM Agents. https://arxiv.org/abs/2607.28651 [doi:10.48550/arxiv.2607.28651](https://doi.org/10.48550/arxiv.2607.28651)

`q2 · i?` · `design · r3`

Comparative reliability analysis across annotation stages: GPT-5.2 with ICL prompting showed human–machine QWK of 0.593–0.655 across stages and criteria versions, with the human-refined framework yielding "only small changes in reliability" for LLMs. Table 2 prints overall QWK 0.631 (Version 1) and 0.635 (Version 2) for GPT-5.2 with ICL, and 0.607 and 0.589 for GPT-4o with ICL, so the printed overall change is smaller than, or in the opposite direction from, the prose's ∆QWK ≈ 0.01–0.04.

> "The human-refined framework produced only small changes in reliability from Criteria Version 1 to Version 2 (overall ∆QWK≈0.01–0.04), in contrast to the larger gains observed for human–human agreement."

## Discussion


## Related Claims
- [Agent-refined frameworks improved cross-model agreement but remained below the human-refined framework and varied across foundation models](agent-refined-frameworks-below-human-refined.md) — related
- Trained human annotators reach near-perfect agreement on the 7-point engagement scale, improving across refinement stages — related
- [Machine–machine agreement exceeds human–machine agreement but remains below human–human agreement](machine-machine-above-human-machine-below-human-human.md) — related
- [In-context learning did not consistently improve LLM annotation reliability over zero-shot prompting for engagement coding](icl-no-better-than-zero-shot-engagement-coding.md) — related
- [LLM ratings of classroom transcripts are more correlated with each other than with expert human ratings, across the same and different tasks](llm-llm-agreement-exceeds-llm-human-classroom-ratings.md) — related
- [Developmental representations remain relatively stable across translated bilingual narratives](clara-bilingual-translation-consistency.md) — related
- [Prompt refinement significantly improves GPT-3.5 agreement with human rater 1 but not, statistically, with rater 2](scaffolded-cot-significance-by-rater.md) — related
