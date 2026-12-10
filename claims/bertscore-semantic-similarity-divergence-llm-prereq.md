---
type: claim
title: Divergence between BERTScore and semantic similarity suggests some LLMs rely on surface-level lexical matching rather than conceptual understanding of prerequisites
description: Divergence between BERTScore and semantic similarity suggests some LLMs rely on surface-level lexical matching rather than conceptual understanding of prerequisites
id: bertscore-semantic-similarity-divergence-llm-prereq
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: weak
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: le-and-abel-2025
    resource: "https://arxiv.org/abs/2507.18479"
    title: "Ngoc Luyen Le and Marie-Hélène Abel. (2025). How Well Do LLMs Predict Prerequisite Skills? Zero-Shot Comparison to Expert-Defined Concepts. arXiv:2507.18479 [cs.IR]. https://arxiv.org/abs/2507.18479"
    author: Ngoc Luyen Le and Marie-Hélène Abel
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Divergence between BERTScore and semantic similarity suggests some LLMs rely on surface-level lexical matching rather than conceptual understanding of prerequisites

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Gemini-2.0-Flash achieves a high BERTScore F1 but lower semantic similarity (0.6049), which the authors interpret as surface-level lexical matching rather than true conceptual understanding. [→ Le and & Abel 2025](#le-and-abel-2025)

## Evidence

### Le and & Abel 2025

Ngoc Luyen Le and Marie-Hélène Abel. (2025). How Well Do LLMs Predict Prerequisite Skills? Zero-Shot Comparison to Expert-Defined Concepts. arXiv:2507.18479 [cs.IR]. https://arxiv.org/abs/2507.18479

`q2 · i?` · `design · r2`

Authors' interpretation of the Table II results from the same 13-model zero-shot evaluation: Gemini-2.0-Flash "achieves a high F 1BERT score but lower semantic similarity (0.6049)". The printed divergence between metrics is factual; the surface-level-matching reading is the authors' untested interpretation.

> "Gemini-2.0-Flash achieves a high F 1BERT score but lower semantic similarity (0.6049), suggesting surface-level lexical matching rather than true conceptual understanding."

## Discussion


## Related Claims
- [Llama4 Maverick Highest F1 Zero Shot Prereq](llama4-maverick-highest-f1-zero-shot-prereq.md)
- [Personalized responses remain semantically grounded in the shared knowledge base while varying in surface-level expression and structure](semantic-grounding-with-surface-variation.md) — related
- [Modern LLMs can, to a significant extent, infer prerequisite skill relationships from skill names and descriptions alone in a zero-shot setting](llms-infer-prerequisite-relationships-zero-shot.md) — related
