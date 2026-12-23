---
type: claim
title: "An ablation across 10–40% sparsity identified 20% unstructured pruning as the best trade-off between efficiency and educational response quality"
description: "An ablation across 10–40% sparsity identified 20% unstructured pruning as the best trade-off between efficiency and educational response quality"
id: twenty-percent-sparsity-best-tradeoff-ablation
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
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

# An ablation across 10–40% sparsity identified 20% unstructured pruning as the best trade-off between efficiency and educational response quality

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` 10% pruning yielded only modest efficiency gains; 30% and 40% caused pronounced degradation in educational response quality; 20% provided the most favorable balance. [→ Iván Miguel García-López 2026](#ivan-miguel-garcia-lopez-2026)

## Evidence

### Iván Miguel García-López 2026

Iván Miguel García-López, José-Martín Molina-Espinosa, and María-Soledad Ramírez-Montoya. (2026). Optimizing Open Large Language Models for Equity and Accessibility in Higher Education Through Pruning and Retrieval-Augmented Generation. IEEE Revista Iberoamericana de Tecnologias del Aprendizaje. https://doi.org/10.1109/RITA.2026.3701046

`q2 · i?` · `causal · r2`

Ablation study across four sparsity rates (10%, 20%, 30%, 40%) applying magnitude-based unstructured pruning; the article identifies 20% as "the most favorable balance between computational eﬃciency and answer quality", limiting pruning-alone accuracy loss to 0.3 percentage points.

> "The 20% sparsity conﬁguration provided the most favorable balance between computational eﬃciency and answer quality, with a 10.7% reduction in response time, an 18.9% reduction in memory usage, and a 33.2% increase in throughput"

## Discussion


## Related Claims
- [The combined pruning-plus-RAG condition offered the most balanced configuration for realistic educational deployment, though it did not outperform the best isolated strategy on every metric](combined-pruning-rag-balanced-deployment-profile.md) — related
- [Pruning across the evaluated OLLMs significantly reduced response time, from 13.62 s at baseline to 12.16 s with pruning only, a 10.7% improvement](pruning-reduces-response-time-ollm-education.md) — related
