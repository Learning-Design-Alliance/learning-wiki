---
type: claim
title: "Retrieval augmentation's accuracy gains were strongest for factual queries (93.8% to 96.0%), with more moderate gains for conceptual and procedural queries"
description: "Retrieval augmentation's accuracy gains were strongest for factual queries (93.8% to 96.0%), with more moderate gains for conceptual and procedural queries"
id: rag-accuracy-gains-strongest-factual-queries
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: weak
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
  - id: iván-miguel-garcía-lópez-2026-2
    resource: "https://doi.org/10.1109/RITA.2026.3701046"
    title: "Iván Miguel García-López, José-Martín Molina-Espinosa, and María-Soledad Ramírez-Montoya. (2026). Optimizing Open Large Language Models for Equity and Accessibility in Higher Education Through Pruning and Retrieval-Augmented Generation. IEEE Revista Iberoamericana de Tecnologias del Aprendizaje. https://doi.org/10.1109/RITA.2026.3701046"
    author: Iván Miguel García-López, José-Martín Molina-Espinosa, and María-Soledad Ramírez-Montoya
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Retrieval augmentation's accuracy gains were strongest for factual queries (93.8% to 96.0%), with more moderate gains for conceptual and procedural queries

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` RAG's educational value is not uniform across task types; factual queries benefited most, conceptual and procedural queries improved more moderately. [→ Iván Miguel García-López 2026](#ivan-miguel-garcia-lopez-2026)
`q2 i?` Factual-query accuracy rose from 93.8% to 96.0% under retrieval augmentation, per the article's discussion. [→ Iván Miguel García-López 2026 (2)](#ivan-miguel-garcia-lopez-2026-2)

## Evidence

### Iván Miguel García-López 2026

Iván Miguel García-López, José-Martín Molina-Espinosa, and María-Soledad Ramírez-Montoya. (2026). Optimizing Open Large Language Models for Equity and Accessibility in Higher Education Through Pruning and Retrieval-Augmented Generation. IEEE Revista Iberoamericana de Tecnologias del Aprendizaje. https://doi.org/10.1109/RITA.2026.3701046

`q2 · i?` · `causal · r2`

Accuracy was analyzed by query type (factual, conceptual, procedural) across models and conditions; the article states gains were "strongest for factual queries". No per-type effect size is printed.

> "The improvement produced by retrieval augmentation was strongest for factual queries, where access to retrieved curricular evidence most directly enhanced answer grounding."

### Iván Miguel García-López 2026 (2)

Iván Miguel García-López, José-Martín Molina-Espinosa, and María-Soledad Ramírez-Montoya. (2026). Optimizing Open Large Language Models for Equity and Accessibility in Higher Education Through Pruning and Retrieval-Augmented Generation. IEEE Revista Iberoamericana de Tecnologias del Aprendizaje. https://doi.org/10.1109/RITA.2026.3701046

`q2 · i?` · `causal · r2`

The article's discussion of the Table VII analysis reports factual-query accuracy under RAG "increased from 93.8% to 96.0%", while noting improvements for conceptual and procedural queries were positive but more moderate.

> "The strongest gains were observed for factual queries, which increased from 93.8% to 96.0%, conﬁrming that the retrieval of relevant curricular content is especially beneﬁcial"

## Discussion


## Related Claims
- [Pruning reduced RAM/VRAM consumption by 18.9% on average across models, while RAG-only produced only marginal, non-significant memory changes](pruning-reduces-memory-usage-ollm-education.md) — related
- [Indexing LLM-generated artifacts nearly doubles retrieval recall on analytical queries compared with transcript-only retrieval, while direct queries perform comparably across configurations](artifact-indexing-improves-analytical-retrieval.md) — related
- [Explanatory inquiries, factual queries, and tutorial requests are the most frequent LLM learning tasks](explanatory-factual-tutorial-top-llm-tasks.md) — related
- [Retrieval augmentation significantly improved educational response accuracy from 94.2% to 95.5% (a 1.3 percentage-point gain) over baseline](rag-improves-educational-response-accuracy.md) — a broader claim this one bears on
