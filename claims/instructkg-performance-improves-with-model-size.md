---
type: claim
title: INSTRUCTKG performance improves with model size, with the largest gains between 8B and 14B
description: INSTRUCTKG performance improves with model size, with the largest gains between 8B and 14B
id: instructkg-performance-improves-with-model-size
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: alrabah-et-al-2026
    resource: "https://arxiv.org/abs/2602.17111"
    title: "Abdulrahman AlRabah, Priyanka Kargupta, Jiawei Han, Abdussalam Alawini. (2026). Instructor-Aligned Knowledge Graphs for Personalized Learning. arXiv preprint arXiv:2602.17111. https://arxiv.org/abs/2602.17111"
    author: Abdulrahman AlRabah, Priyanka Kargupta, Jiawei Han, Abdussalam Alawini
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# INSTRUCTKG performance improves with model size, with the largest gains between 8B and 14B

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Across methods, performance improves with model size, with the largest gains between 8B and 14B, most pronounced for INSTRUCTKG's triplet accuracy (e.g., 34% to 52% on Algorithms). [→ AlRabah et al. 2026](#alrabah-et-al-2026)

## Evidence

### AlRabah et al. 2026

Abdulrahman AlRabah, Priyanka Kargupta, Jiawei Han, Abdussalam Alawini. (2026). Instructor-Aligned Knowledge Graphs for Personalized Learning. arXiv preprint arXiv:2602.17111. https://arxiv.org/abs/2602.17111

`q2 · i?` · `design · r2`

Model-scale comparison across the five-course LLM-judged benchmark (Table 2). The article reports performance "improves with model size, with the largest gains between 8B and 14B", e.g., INSTRUCTKG triplet accuracy rising "34% to 52% on Algorithms".

> "Across methods, performance improves with model size, with the largest gains between 8B and 14B, most pronounced for INSTRUCTKG's triplet accuracy (e.g., 34% to 52% on Algorithms, 43% to 61% on Database Systems)"

## Discussion


## Related Claims
- [In the fine-tuning experiments, increasing base model size up to 32B parameters improved performance, and larger LLMs consistently outperformed smaller MLMs](model-size-and-llm-vs-mlm-performance-vocabulary-difficulty.md) — related
- [CDPK performance scales with model size, with a sharp Pareto-frontier drop-off below around 8B parameters](cdpk-scales-with-model-size-dropoff-below-8b.md) — related
- [Smaller LLMs more often used undefined symbols, missed equations, and hallucinated equations; a 14B parameter model (Phi4) achieved only about 70% accuracy on the task](small-llms-undefined-symbols-phi4-70-percent.md) — related
- [INSTRUCTKG achieves higher triplet accuracy than the best baseline on Algorithms, NLP, and Database Systems](instructkg-triplet-accuracy-beats-baseline.md) — related
