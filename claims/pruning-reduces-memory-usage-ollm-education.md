---
type: claim
title: "Pruning reduced RAM/VRAM consumption by 18.9% on average across models, while RAG-only produced only marginal, non-significant memory changes"
description: "Pruning reduced RAM/VRAM consumption by 18.9% on average across models, while RAG-only produced only marginal, non-significant memory changes"
id: pruning-reduces-memory-usage-ollm-education
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: iván-miguel-garcía-lópez-2026
    resource: "https://doi.org/10.1109/RITA.2026.3701046"
    title: "Iván Miguel García-López, José-Martín Molina-Espinosa, and María-Soledad Ramírez-Montoya. (2026). Optimizing Open Large Language Models for Equity and Accessibility in Higher Education Through Pruning and Retrieval-Augmented Generation. IEEE Revista Iberoamericana de Tecnologias del Aprendizaje. https://doi.org/10.1109/RITA.2026.3701046"
    author: Iván Miguel García-López, José-Martín Molina-Espinosa, and María-Soledad Ramírez-Montoya
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Pruning reduced RAM/VRAM consumption by 18.9% on average across models, while RAG-only produced only marginal, non-significant memory changes

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` The pruning-only condition reduced resource consumption by 18.9% on average across models. [→ Iván Miguel García-López 2026](#ivan-miguel-garcia-lopez-2026)

## Evidence

### Iván Miguel García-López 2026

Iván Miguel García-López, José-Martín Molina-Espinosa, and María-Soledad Ramírez-Montoya. (2026). Optimizing Open Large Language Models for Equity and Accessibility in Higher Education Through Pruning and Retrieval-Augmented Generation. IEEE Revista Iberoamericana de Tecnologias del Aprendizaje. https://doi.org/10.1109/RITA.2026.3701046

`q2 · i?` · `causal · r2`

RAM and VRAM usage was measured for each model and condition under the same query load; the article states the pruning-only condition "reduced resource consumption by 18.9% on average" and that RAG-only memory changes were marginal and non-significant.

> "Across models, the pruning-only condition reduced resource consumption by 18.9% on average, which materially improves the feasibility of deployment on modest hardware."

## Discussion


## Related Claims
- [The combined pruning-plus-RAG condition offered the most balanced configuration for realistic educational deployment, though it did not outperform the best isolated strategy on every metric](combined-pruning-rag-balanced-deployment-profile.md) — related
- [Pruning across the evaluated OLLMs significantly reduced response time, from 13.62 s at baseline to 12.16 s with pruning only, a 10.7% improvement](pruning-reduces-response-time-ollm-education.md) — related
- [Retrieval augmentation significantly improved educational response accuracy from 94.2% to 95.5% (a 1.3 percentage-point gain) over baseline](rag-improves-educational-response-accuracy.md) — related
- [NF4 4-bit quantization reduces VRAM usage by 38.7% for Qwen-7B and 37.9% for DeepSeek-MoE while maintaining practical response times](nf4-quantization-vram-reduction.md) — related
- [Retrieval augmentation's accuracy gains were strongest for factual queries (93.8% to 96.0%), with more moderate gains for conceptual and procedural queries](rag-accuracy-gains-strongest-factual-queries.md) — related
