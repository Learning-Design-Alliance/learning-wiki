---
type: claim
title: "Pruning across the evaluated OLLMs significantly reduced response time, from 13.62 s at baseline to 12.16 s with pruning only, a 10.7% improvement"
description: "Pruning across the evaluated OLLMs significantly reduced response time, from 13.62 s at baseline to 12.16 s with pruning only, a 10.7% improvement"
id: pruning-reduces-response-time-ollm-education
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

# Pruning across the evaluated OLLMs significantly reduced response time, from 13.62 s at baseline to 12.16 s with pruning only, a 10.7% improvement

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Across all evaluated models, pruning-only produced statistically significant latency reductions averaging 10.7%. [→ Iván Miguel García-López 2026](#ivan-miguel-garcia-lopez-2026)

## Evidence

### Iván Miguel García-López 2026

Iván Miguel García-López, José-Martín Molina-Espinosa, and María-Soledad Ramírez-Montoya. (2026). Optimizing Open Large Language Models for Equity and Accessibility in Higher Education Through Pruning and Retrieval-Augmented Generation. IEEE Revista Iberoamericana de Tecnologias del Aprendizaje. https://doi.org/10.1109/RITA.2026.3701046

`q2 · i?` · `causal · r2`

Comparison of response time across five OLLMs in four conditions (C0–C3), each with 50 educational queries over four repetitions; the article reports the pruning latency reduction as statistically significant, with response time having "decreased from 13.62 s in the baseline condition to 12.16 s in the pruning-only condition".

> "On average, response time decreased from 13.62 s in the baseline condition to 12.16 s in the pruning-only condition, corresponding to an overall improvement of 10.7%."

## Discussion


## Related Claims
- [Pruning reduced RAM/VRAM consumption by 18.9% on average across models, while RAG-only produced only marginal, non-significant memory changes](pruning-reduces-memory-usage-ollm-education.md) — related
- [The combined pruning-plus-RAG condition offered the most balanced configuration for realistic educational deployment, though it did not outperform the best isolated strategy on every metric](combined-pruning-rag-balanced-deployment-profile.md) — related
- [Retrieval augmentation significantly improved educational response accuracy from 94.2% to 95.5% (a 1.3 percentage-point gain) over baseline](rag-improves-educational-response-accuracy.md) — related
- [An ablation across 10–40% sparsity identified 20% unstructured pruning as the best trade-off between efficiency and educational response quality](twenty-percent-sparsity-best-tradeoff-ablation.md) — related
- [Qwen 7B and Mistral Nemo 12B passed the classroom speed gate in round 2 and were retained as candidates pending faculty review](round2-candidates-pass-speed-gate.md) — related
