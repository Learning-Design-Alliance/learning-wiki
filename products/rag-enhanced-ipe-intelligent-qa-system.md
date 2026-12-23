---
type: product
id: rag-enhanced-ipe-intelligent-qa-system
title: "RAG-enhanced IPE intelligent Q&A system"
description: "A campus-hosted intelligent question-answering system developed by Xiaohua Xu and collaborators for Chinese undergraduates' ideological-political education and employment guidance, using LoRA-fine-tuned ChatGLM3-6B with hybrid BM25–dense retrieval."
product_kind: software
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
---

# RAG-enhanced IPE intelligent Q&A system

> **Product or Programme** · [All products and programmes](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A campus-hosted intelligent question-answering system developed by Xiaohua Xu and collaborators for Chinese undergraduates' ideological-political education and employment guidance, using LoRA-fine-tuned ChatGLM3-6B with hybrid BM25–dense retrieval.

## Components
<!-- A programme's own frameworks, tools, indicators and instruments, as its sources describe them -->
- **RAG-enhanced IPE intelligent Q&A system (four-layer architecture with hybrid retrieval and LoRA-fine-tuned ChatGLM3-6B)**: An intelligent question-answering system for IPE and employment guidance built on "a four-layer architecture—user interaction layer, application service layer, model inference layer, and data resource layer". Its generator is a ChatGLM3-6B model LoRA-fine-tuned on 8,200 instruction–response pairs; retrieval fuses BM25 with dense BGE-large-zh v1.5 vectors via reciprocal rank fusion over a Milvus index, guided by a BERT intent classifier routing queries to an employment-cognition sub-library; a three-block prompt template binds cited policy evidence to value-oriented guidance. The stack (Vue 3, FastAPI, vLLM, Milvus, PostgreSQL, Redis) is containerized and campus-hosted, with prompts, retrieval scripts, LoRA configurations and questionnaire items released as supplementary material. (Xiaohua Xu (2026))

### Claims
- [A fine-tuned, RAG-enhanced IPE Q&A system answered 89.4% of test questions correctly, ahead of the unaugmented base LLM and a keyword-matching FAQ baseline](../claims/rag-ipe-qa-outperforms-base-and-faq.md) [+M]
- [Hybrid BM25-plus-dense retrieval outperformed either single retrieval method, and adding a cross-encoder reranker raised recall further at a latency cost](../claims/hybrid-retrieval-beats-single-methods.md) [+M]

## Related Products and Programmes
-

## Key Sources
- Xiaohua Xu. (2026). RAG-enhanced large language model for ideological and political education: an intelligent Q&A system and its impact on college students' employment cognition. Scientific Reports. https://doi.org/10.1038/s41598-026-66721-9
