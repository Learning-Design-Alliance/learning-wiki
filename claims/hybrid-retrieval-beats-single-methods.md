---
type: claim
title: Hybrid BM25-plus-dense retrieval outperformed either single retrieval method, and adding a cross-encoder reranker raised recall further at a latency cost
description: Hybrid BM25-plus-dense retrieval outperformed either single retrieval method, and adding a cross-encoder reranker raised recall further at a latency cost
id: hybrid-retrieval-beats-single-methods
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: xiaohua-xu-2026
    resource: "https://doi.org/10.1038/s41598-026-66721-9"
    title: "Xiaohua Xu. (2026). RAG-enhanced large language model for ideological and political education: an intelligent Q&A system and its impact on college students' employment cognition. Scientific Reports. https://doi.org/10.1038/s41598-026-66721-9"
    author: Xiaohua Xu
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Hybrid BM25-plus-dense retrieval outperformed either single retrieval method, and adding a cross-encoder reranker raised recall further at a latency cost

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Adding the bge-reranker-large cross-encoder on top of the hybrid retriever pushed recall@5 to 0.96 at the cost of an extra 180 ms per query. [→ Xiaohua Xu 2026](#xiaohua-xu-2026)

## Evidence

### Xiaohua Xu 2026

Xiaohua Xu. (2026). RAG-enhanced large language model for ideological and political education: an intelligent Q&A system and its impact on college students' employment cognition. Scientific Reports. https://doi.org/10.1038/s41598-026-66721-9

`q2 · i?` · `causal · r2`

Extended-baseline retriever comparison in the system performance section; "Adding the bge-reranker-large cross-encoder on top of the hybrid retriever" raised recall@5 to 0.96 with a per-query latency penalty.

> "Adding the bge-reranker-large cross-encoder on top of the hybrid retriever (System E in Table 8) further pushed recall@5 to 0.96 at the cost of an extra 180 ms per query."

## Discussion


## Related Claims
- [Initial retrieval ranking in CARES was weak, with a pooled Retrieval Precision Proxy@4 of 0.17](cares-retrieval-precision-proxy-017.md) — related
- [LLM reranking of retrieved misconception candidates improves performance, promoting the correct misconception to rank 1 in 73 of 229 reranked cases for Claude](llm-reranking-improves-misconception-retrieval.md) — related
- [Keyword matching outperforms zero-shot LLM classification and direct embedding on top-1-prioritising metrics for misconception diagnosis from dialogue](keyword-matching-beats-zeroshot-llm-top1-misconception.md) — related
