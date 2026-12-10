---
type: claim
title: Zero-shot GPT-4 and GPT-4o surpass the best supervised baseline on NLP prerequisite link prediction, and RAG yields further improvement
description: Zero-shot GPT-4 and GPT-4o surpass the best supervised baseline on NLP prerequisite link prediction, and RAG yields further improvement
id: zero-shot-llm-link-prediction-beats-supervised
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2024
recheck_by: 2027
sources:
  - id: yang-et-al-2024
    resource: "https://arxiv.org/abs/2407.10794"
    title: "Rui Yang, Boming Yang, Sixun Ouyang, Tianwei She, Aosong Feng, Yuang Jiang, Freddy Lecue, Jinghui Lu, Irene Li. (2024). Graphusion: Leveraging Large Language Models for Scientific Knowledge Graph Fusion and Construction in NLP Education. https://arxiv.org/abs/2407.10794"
    author: Rui Yang, Boming Yang, Sixun Ouyang, Tianwei She, Aosong Feng, Yuang Jiang, Freddy Lecue, Jinghui Lu, Irene Li
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: yang-et-al-2024-2
    resource: "https://arxiv.org/abs/2407.10794"
    title: "Rui Yang, Boming Yang, Sixun Ouyang, Tianwei She, Aosong Feng, Yuang Jiang, Freddy Lecue, Jinghui Lu, Irene Li. (2024). Graphusion: Leveraging Large Language Models for Scientific Knowledge Graph Fusion and Construction in NLP Education. https://arxiv.org/abs/2407.10794"
    author: Rui Yang, Boming Yang, Sixun Ouyang, Tianwei She, Aosong Feng, Yuang Jiang, Freddy Lecue, Jinghui Lu, Irene Li
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# Zero-shot GPT-4 and GPT-4o surpass the best supervised baseline on NLP prerequisite link prediction, and RAG yields further improvement

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r1` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Zero-shot GPT-4 and GPT-4o surpass the best traditional supervised baseline on the LectureBankCD-NLP link prediction test set. [→ Yang et al. 2024](#yang-et-al-2024)
`q2 i?` Adding retrieval-augmented generation to the zero-shot setting yields significant further improvements for GPT-4o on link prediction. [→ Yang et al. 2024 (2)](#yang-et-al-2024-2)

## Evidence

### Yang et al. 2024

Rui Yang, Boming Yang, Sixun Ouyang, Tianwei She, Aosong Feng, Yuang Jiang, Freddy Lecue, Jinghui Lu, Irene Li. (2024). Graphusion: Leveraging Large Language Models for Scientific Knowledge Graph Fusion and Construction in NLP Education. https://arxiv.org/abs/2407.10794

`q2 · i?` · `design · r2`

Benchmark evaluation on the LectureBankCD-NLP test set against supervised baselines including BERT, DeepWalk, Node2vec and P2V. The article reports that zero-shot GPT-4 and GPT-4o "surpasses that of the best traditional supervised baseline", suggesting LLMs can recover a domain-specific concept graph without expert annotations.

> "the zero-shot performance of GPT-4 and GPT-4o surpasses that of the best traditional supervised baseline. This suggests that LLMs can recover a domain-specific concept graph without relying on expert annotations."

### Yang et al. 2024 (2)

Rui Yang, Boming Yang, Sixun Ouyang, Tianwei She, Aosong Feng, Yuang Jiang, Freddy Lecue, Jinghui Lu, Irene Li. (2024). Graphusion: Leveraging Large Language Models for Scientific Knowledge Graph Fusion and Construction in NLP Education. https://arxiv.org/abs/2407.10794

`q2 · i?` · `causal · r1`

Same link prediction benchmark with Retrieval Augmented Generation added to the zero-shot prompt. The article reports that with RAG incorporating more domain-specific data, GPT-4o "achieves significant improvements".

> "With the aid of RAG, which incorporates more domain-specific data, GPT-4o achieves significant improvements."

## Discussion


## Related Claims
- [CoT prompting more frequently results in negative predictions in concept graph recovery, which the authors identify as a drawback that suppresses performance.](cot-prompting-hurts-concept-graph-recovery.md) — related
- [Appending LectureBankCD documents diminishes zero-shot concept graph recovery, while incorporating Wikipedia content yields improvements and outperforms LectureBankCD.](external-data-effects-concept-graph-recovery.md) — related
- [GPT4's zero-shot concept graph recovery exceeds the best traditional supervised baseline, Node2vec, without relying on expert annotations.](gpt4-zeroshot-concept-graph-recovery-exceeds-supervised-baselines.md) — possibly the same claim (merge candidate)
- [Modern LLMs can, to a significant extent, infer prerequisite skill relationships from skill names and descriptions alone in a zero-shot setting](llms-infer-prerequisite-relationships-zero-shot.md) — related
- [Zero-shot INSTRUCTKG surpasses the training-free baseline on the MOOC prerequisite benchmark but stays below supervised classifiers](instructkg-zero-shot-mooc-prerequisite-benchmark.md) — reports the opposite
- [Students' performance on prerequisite skills significantly predicts their performance on post-requisite skills for a subset of the examined prerequisite links](prerequisite-mastery-speed-predicts-postrequisite-performance.md) — related
- [PSI-KT's inferred prerequisite graphs best align with annotated ground truth, and their edge probabilities positively and significantly predict causal support](psi-kt-prerequisite-graph-interpretability.md) — related
