---
type: claim
title: LLM KC extraction produces superfluous labels with slightly different wording for questions a teacher would label with a single KC
description: LLM KC extraction produces superfluous labels with slightly different wording for questions a teacher would label with a single KC
id: llm-kc-labels-superfluous-wording
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: weak
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: wang-et-al-2025
    resource: "https://arxiv.org/abs/2511.09935"
    title: "Canwen Wang, Jionghao Lin, and Kenneth R. Koedinger. (2025). Leveraging Large Language Models for Identifying Knowledge Components. https://arxiv.org/abs/2511.09935"
    author: Canwen Wang, Jionghao Lin, and Kenneth R. Koedinger
    q: 1
    i: "?"
    kind: design
    rigour: 2
---

# LLM KC extraction produces superfluous labels with slightly different wording for questions a teacher would label with a single KC

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q1`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q1 i?` GPT labeled two MCQs both about random assignment with separate KCs because one label carried the extra phrase "in experimental design", which adds no new information. [→ Wang et al. 2025](#wang-et-al-2025)

## Evidence

### Wang et al. 2025

Canwen Wang, Jionghao Lin, and Kenneth R. Koedinger. (2025). Leveraging Large Language Models for Identifying Knowledge Components. https://arxiv.org/abs/2511.09935

`q1 · i?` · `design · r2`

Qualitative inspection of GPT-generated labels for the E-learning MCQs, illustrated in Figure 1 with printed cosine similarities (0.88 between the two random-assignment KCs). "the bottom two MCQs are both about random assignment but GPT labeled one MCQ with the extra phrase" that adds no information, so the two MCQs received separate KCs.

> "the bottom two MCQs are both about random assignment but GPT labeled one MCQ with the extra phrase "in experimental design" that adds no new information, causing the two MCQs to be labeled with separate KCs."

## Discussion


## Related Claims
- [LLM concept extraction produces excessive, redundant KC labels — 4.5 times more labels than the expert Skill model on ScienceQA](concept-extraction-redundant-kc-labels.md) — a broader claim this one bears on
- [Merging semantically similar LLM-generated KC labels at a cosine similarity threshold of 0.8 significantly improves RMSE over the vanilla simulated textbook approach](cosine-similarity-merging-improves-llm-kc-model.md) — related
- [Most author-assigned KCs appeared within the LLM's top five suggestions, but 21% of Chemistry and 38% of E-Learning MCQs matched none](llm-top-five-kc-suggestions-partial-match.md) — related
- [Domain experts preferred LLM-generated KC labels over human-generated ones about two-thirds of the time across both domains](human-experts-prefer-llm-generated-kcs.md) — related
- [LLM simulated textbook KC extraction scaled to 646 MCQs fits student data significantly worse than the expert-designed KC model](llm-simulated-textbook-kc-worse-than-expert-model.md) — related
