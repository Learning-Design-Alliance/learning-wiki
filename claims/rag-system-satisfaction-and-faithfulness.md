---
type: claim
title: "The RAG-enhanced system got the highest user ratings on helpfulness, fluency and ideological appropriateness, and fewer of its answers contained unsupported assertions than the unaugmented model's"
description: "The RAG-enhanced system got the highest user ratings on helpfulness, fluency and ideological appropriateness, and fewer of its answers contained unsupported assertions than the unaugmented model's"
id: rag-system-satisfaction-and-faithfulness
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: xiaohua-xu-2026
    resource: "https://doi.org/10.1038/s41598-026-66721-9"
    title: "Xiaohua Xu. (2026). RAG-enhanced large language model for ideological and political education: an intelligent Q&A system and its impact on college students' employment cognition. Scientific Reports. https://doi.org/10.1038/s41598-026-66721-9"
    author: Xiaohua Xu
    q: 2
    i: "?"
    kind: causal
    rigour: 1
  - id: xiaohua-xu-2026-2
    resource: "https://doi.org/10.1038/s41598-026-66721-9"
    title: "Xiaohua Xu. (2026). RAG-enhanced large language model for ideological and political education: an intelligent Q&A system and its impact on college students' employment cognition. Scientific Reports. https://doi.org/10.1038/s41598-026-66721-9"
    author: Xiaohua Xu
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# The RAG-enhanced system got the highest user ratings on helpfulness, fluency and ideological appropriateness, and fewer of its answers contained unsupported assertions than the unaugmented model's

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r1`–`r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` System A received the highest mean satisfaction on helpfulness (4.31), fluency (4.18) and ideological appropriateness (4.42), while the base model fell short on helpfulness and ideological appropriateness. [→ Xiaohua Xu 2026](#xiaohua-xu-2026)
`q2 i?` 6.2% of System A answers contained an unsupported assertion versus 27.5% for the unaugmented System B, and 94% of System A answers cited a passage that supported the claim. [→ Xiaohua Xu 2026 (2)](#xiaohua-xu-2026-2)

## Evidence

### Xiaohua Xu 2026

Xiaohua Xu. (2026). RAG-enhanced large language model for ideological and political education: an intelligent Q&A system and its impact on college students' employment cognition. Scientific Reports. https://doi.org/10.1038/s41598-026-66721-9

`q2 · i?` · `causal · r1`

Five-point Likert satisfaction ratings from 144 experimental-group participants using System A and a separate 60-volunteer within-subjects crossover over Systems B and C; "System A received the highest mean satisfaction across all three dimensions". Different people rated System A and Systems B and C.

> "System A received the highest mean satisfaction across all three dimensions (helpfulness: 4.31; fluency: 4.18; ideological appropriateness: 4.42), whereas System B scored reasonably on fluency (3.89) but fell short on helpfulness (3.12) and ideological appropriateness (3.04)"

### Xiaohua Xu 2026 (2)

Xiaohua Xu. (2026). RAG-enhanced large language model for ideological and political education: an intelligent Q&A system and its impact on college students' employment cognition. Scientific Reports. https://doi.org/10.1038/s41598-026-66721-9

`q2 · i?` · `causal · r2`

Grounding-quality audit of generated answers reported in the system performance section; "94% of System A answers cited a passage that actually supported the claim", against a far higher unsupported-assertion rate for the unaugmented model.

> "94% of System A answers cited a passage that actually supported the claim (citation faithfulness), and only 6.2% contained an unsupported assertion, against 27.5% for the unaugmented System B."

## Discussion


## Related Claims
- [A fine-tuned, RAG-enhanced IPE Q&A system answered 89.4% of test questions correctly, ahead of the unaugmented base LLM and a keyword-matching FAQ baseline](rag-ipe-qa-outperforms-base-and-faq.md) — related
- [After eight weeks with a RAG Q&A system, students rated their own employment cognition higher than a lecture-only group on all four dimensions, most on employment policy and least on vocational values](rag-qa-raises-employment-cognition-dimensions.md) — related
- [In an 18-participant user study, the system received a 4.00/5 overall recommendation, with hallucination resistance rated 4.44/5 and highest ratings for ease of starting a conversation (4.39/5) and response relevance and accuracy (4.06/5)](user-study-18-participants-recommendation-4-of-5.md) — related
- [Users rated SAM positively on satisfaction, response quality, and trust in accuracy](sam-positive-usability-ratings.md) — related
