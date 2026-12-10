---
type: claim
title: Zero-shot INSTRUCTKG surpasses the training-free baseline on the MOOC prerequisite benchmark but stays below supervised classifiers
description: Zero-shot INSTRUCTKG surpasses the training-free baseline on the MOOC prerequisite benchmark but stays below supervised classifiers
id: instructkg-zero-shot-mooc-prerequisite-benchmark
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: mixed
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
  - id: alrabah-et-al-2026-2
    resource: "https://arxiv.org/abs/2602.17111"
    title: "Abdulrahman AlRabah, Priyanka Kargupta, Jiawei Han, Abdussalam Alawini. (2026). Instructor-Aligned Knowledge Graphs for Personalized Learning. arXiv preprint arXiv:2602.17111. https://arxiv.org/abs/2602.17111"
    author: Abdulrahman AlRabah, Priyanka Kargupta, Jiawei Han, Abdussalam Alawini
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: alrabah-et-al-2026-3
    resource: "https://arxiv.org/abs/2602.17111"
    title: "Abdulrahman AlRabah, Priyanka Kargupta, Jiawei Han, Abdussalam Alawini. (2026). Instructor-Aligned Knowledge Graphs for Personalized Learning. arXiv preprint arXiv:2602.17111. https://arxiv.org/abs/2602.17111"
    author: Abdulrahman AlRabah, Priyanka Kargupta, Jiawei Han, Abdussalam Alawini
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Zero-shot INSTRUCTKG surpasses the training-free baseline on the MOOC prerequisite benchmark but stays below supervised classifiers

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (3 entries) · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Zero-shot, without observing any label, INSTRUCTKG reaches F1 0.35 on ML and 0.29 on DSA, rising to 0.38 on ML when two-hop paths are counted. [→ AlRabah et al. 2026](#alrabah-et-al-2026)
`q2 i?` INSTRUCTKG surpasses the only training-free baseline (0.29 and 0.25) on both domains, while supervised classifiers trained on the labels reach 0.59 to 0.73. [→ AlRabah et al. 2026 (2)](#alrabah-et-al-2026-2)
`q2 i?` Correcting edge directions that contradict teaching order improves direction accuracy on DSA (0.62 to 0.66) but slightly decreases it on ML (0.63 to 0.62). [→ AlRabah et al. 2026 (3)](#alrabah-et-al-2026-3)

## Evidence

### AlRabah et al. 2026

Abdulrahman AlRabah, Priyanka Kargupta, Jiawei Han, Abdussalam Alawini. (2026). Instructor-Aligned Knowledge Graphs for Personalized Learning. arXiv preprint arXiv:2602.17111. https://arxiv.org/abs/2602.17111

`q2 · i?` · `design · r2`

Zero-shot evaluation on the MOOC prerequisite benchmark of Pan et al. (2017), five released Coursera courses, unmodified pipeline with Qwen2.5-14B. INSTRUCTKG "reaches F1 0.35 on ML and 0.29 on DSA" without observing any label.

> "INSTRUCTKG never observes a label, yet reaches F1 0.35 on ML and 0.29 on DSA, rising to 0.38 on ML when two hop paths are counted."

### AlRabah et al. 2026 (2)

Abdulrahman AlRabah, Priyanka Kargupta, Jiawei Han, Abdussalam Alawini. (2026). Instructor-Aligned Knowledge Graphs for Personalized Learning. arXiv preprint arXiv:2602.17111. https://arxiv.org/abs/2602.17111

`q2 · i?` · `design · r2`

Same benchmark comparison. INSTRUCTKG "surpasses on both domains" the only training-free baseline (0.29 and 0.25), while supervised classifiers trained on the labels reach 0.59 to 0.73.

> "Supervised classifiers reach 0.59 to 0.73 and the only training-free baseline reaches 0.29 and 0.25, which INSTRUCTKG surpasses on both domains."

### AlRabah et al. 2026 (3)

Abdulrahman AlRabah, Priyanka Kargupta, Jiawei Han, Abdussalam Alawini. (2026). Instructor-Aligned Knowledge Graphs for Personalized Learning. arXiv preprint arXiv:2602.17111. https://arxiv.org/abs/2602.17111

`q2 · i?` · `design · r2`

Direction-correction analysis on the same benchmark. Correcting edges contradicting teaching order improves DSA direction accuracy from 0.62 to 0.66 but "slightly decreases it on ML (0.63 to 0.62)".

> "Correcting edge directions that contradict teaching order improves direction accuracy on DSA (0.62 to 0.66) but slightly decreases it on ML (0.63 to 0.62)."

## Discussion


## Related Claims
- [Modern LLMs can, to a significant extent, infer prerequisite skill relationships from skill names and descriptions alone in a zero-shot setting](llms-infer-prerequisite-relationships-zero-shot.md) — a broader claim this one bears on
- [Zero-shot GPT-4 and GPT-4o surpass the best supervised baseline on NLP prerequisite link prediction, and RAG yields further improvement](zero-shot-llm-link-prediction-beats-supervised.md) — reports the opposite
- [Expert human evaluators judge most INSTRUCTKG nodes and triplets correct, with substantial inter-annotator agreement](instructkg-human-evaluation-node-triplet-accuracy.md) — related
