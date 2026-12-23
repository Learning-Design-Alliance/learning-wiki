---
type: claim
title: "Retrieval augmentation significantly improved educational response accuracy from 94.2% to 95.5% (a 1.3 percentage-point gain) over baseline"
description: "Retrieval augmentation significantly improved educational response accuracy from 94.2% to 95.5% (a 1.3 percentage-point gain) over baseline"
id: rag-improves-educational-response-accuracy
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

# Retrieval augmentation significantly improved educational response accuracy from 94.2% to 95.5% (a 1.3 percentage-point gain) over baseline

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` RAG-only raised overall educational accuracy by a statistically significant 1.3 percentage points; pruning alone caused only a small (0.3 pp) accuracy decrease. [→ Iván Miguel García-López 2026](#ivan-miguel-garcia-lopez-2026)

## Evidence

### Iván Miguel García-López 2026

Iván Miguel García-López, José-Martín Molina-Espinosa, and María-Soledad Ramírez-Montoya. (2026). Optimizing Open Large Language Models for Equity and Accessibility in Higher Education Through Pruning and Retrieval-Augmented Generation. IEEE Revista Iberoamericana de Tecnologias del Aprendizaje. https://doi.org/10.1109/RITA.2026.3701046

`q2 · i?` · `causal · r2`

Educational response accuracy was rated by three independent raters using a rubric (Fleiss' kappa 0.68–0.74, average 0.71). The article reports the RAG-only condition "increased this value to 95.5%" as a significant 1.3 percentage-point gain; no standardized effect size is printed.

> "The baseline condition yielded an overall educational accuracy of 94.2%, whereas the RAG-only condition increased this value to 95.5%, corresponding to a statistically significant gain of 1.3 percentage points."

## Discussion


## Related Claims
- [Pruning reduced RAM/VRAM consumption by 18.9% on average across models, while RAG-only produced only marginal, non-significant memory changes](pruning-reduces-memory-usage-ollm-education.md) — related
- [Pruning across the evaluated OLLMs significantly reduced response time, from 13.62 s at baseline to 12.16 s with pruning only, a 10.7% improvement](pruning-reduces-response-time-ollm-education.md) — related
- [Retrieval augmentation's accuracy gains were strongest for factual queries (93.8% to 96.0%), with more moderate gains for conceptual and procedural queries](rag-accuracy-gains-strongest-factual-queries.md) — a narrower finding that bears on this claim
- [The combined pruning-plus-RAG condition offered the most balanced configuration for realistic educational deployment, though it did not outperform the best isolated strategy on every metric](combined-pruning-rag-balanced-deployment-profile.md) — related
