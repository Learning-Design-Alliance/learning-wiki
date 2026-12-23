---
type: claim
title: Personalized responses remain semantically grounded in the shared knowledge base while varying in surface-level expression and structure
description: Personalized responses remain semantically grounded in the shared knowledge base while varying in surface-level expression and structure
id: semantic-grounding-with-surface-variation
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: weak
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: saptarshi-basu-2026
    resource: "https://doi.org/10.48550/arxiv.2609.03402"
    title: "Saptarshi Basu, Sandeep Kakar, Ashok Goel. (2026). A Prompt-Engineering Approach to Develop Scalable, Flexible, and Real-Time Hybrid Micro-Level Personalization in a General Purpose AI Teaching Assistant. https://arxiv.org/abs/2609.03402 [doi:10.48550/arxiv.2609.03402](https://doi.org/10.48550/arxiv.2609.03402)"
    author: Saptarshi Basu, Sandeep Kakar, Ashok Goel
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Personalized responses remain semantically grounded in the shared knowledge base while varying in surface-level expression and structure

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Pairwise cosine similarity and ROUGE comparisons of 97 responses to a representative question showed high semantic similarity but substantially lower lexical similarity. [→ Saptarshi Basu 2026](#saptarshi-basu-2026)

## Evidence

### Saptarshi Basu 2026

Saptarshi Basu, Sandeep Kakar, Ashok Goel. (2026). A Prompt-Engineering Approach to Develop Scalable, Flexible, and Real-Time Hybrid Micro-Level Personalization in a General Purpose AI Teaching Assistant. https://arxiv.org/abs/2609.03402 [doi:10.48550/arxiv.2609.03402](https://doi.org/10.48550/arxiv.2609.03402)

`q2 · i?` · `design · r2`

Numerical result shown in Figure 1: all-MiniLM-L6-v2 embeddings with pairwise cosine similarity and ROUGE scores computed for the 97 responses to one representative question. Qualitative snippets also illustrated strategy differences between beginner and advanced profiles.

> "Fig- ure 1 shows high semantic similarity but substantially lower lexical similarity, indicating that responses remain semanti- callygroundedwhilevaryinginsurface-levelexpressionand structure."

## Discussion


## Related Claims
- [Prompt-based personalization of an LLM/RAG teaching assistant produces measurable variation in response expression, length, and complexity across personalization conditions](prompt-personalization-measurable-response-variation.md) — a broader claim this one bears on
- [Cluster membership showed a strong multivariate effect on standard text-similarity metrics (Pillai's trace = 0.85, F(12, 248) = 15.31, p < 0.001)](manova-cluster-effect-text-metrics.md) — related
- [Gemini-1.5-flash and Coral were the most semantically consistent across repeated prompts, and ChatGPT4.0 the most lexically consistent by cosine similarity](llm-response-similarity-measures.md) — related
- [Pairwise semantic distance between embedded responses can audit previously human-coded datasets, flagging near-identical responses that received different codes](embedding-audit-coding-inconsistencies.md) — related
- [Divergence between BERTScore and semantic similarity suggests some LLMs rely on surface-level lexical matching rather than conceptual understanding of prerequisites](bertscore-semantic-similarity-divergence-llm-prereq.md) — related
- [GPT-4 essays from phase-guided and holistic prompts remain semantically very similar overall](guided-and-holistic-gpt-4-essays-stay-semantically-similar.md) — related
