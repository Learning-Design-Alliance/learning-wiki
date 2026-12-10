---
type: claim
title: "GPT4's zero-shot concept graph recovery exceeds the best traditional supervised baseline, Node2vec, without relying on expert annotations."
description: "GPT4's zero-shot concept graph recovery exceeds the best traditional supervised baseline, Node2vec, without relying on expert annotations."
id: gpt4-zeroshot-concept-graph-recovery-exceeds-supervised-baselines
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2024
recheck_by: 2027
sources:
  - id: yang-et-al-2024
    resource: "https://arxiv.org/abs/2402.14293"
    title: "Rui Yang, Boming Yang, Sixun Ouyang, Tianwei She, Aosong Feng, Yuang Jiang, Freddy Lecue, Jinghui Lu, Irene Li. (2024). Leveraging Large Language Models for Concept Graph Recovery and Question Answering in NLP Education. https://arxiv.org/abs/2402.14293"
    author: Rui Yang, Boming Yang, Sixun Ouyang, Tianwei She, Aosong Feng, Yuang Jiang, Freddy Lecue, Jinghui Lu, Irene Li
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# GPT4's zero-shot concept graph recovery exceeds the best traditional supervised baseline, Node2vec, without relying on expert annotations.

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In zero-shot concept graph recovery on LectureBankCD test sets, GPT4-zs's overall performance exceeds the best traditional supervised baseline, Node2vec. [→ Yang et al. 2024](#yang-et-al-2024)

## Evidence

### Yang et al. 2024

Rui Yang, Boming Yang, Sixun Ouyang, Tianwei She, Aosong Feng, Yuang Jiang, Freddy Lecue, Jinghui Lu, Irene Li. (2024). Leveraging Large Language Models for Concept Graph Recovery and Question Answering in NLP Education. https://arxiv.org/abs/2402.14293

`q2 · i?` · `design · r2`

Zero-shot experiments with CGPrompt on the LectureBankCD test sets across NLP, CV and BIO domains (Table 1) show GPT4-zs's overall performance 'even exceeds that of the best traditional supervised baseline, Node2vec', suggesting LLMs can recover a domain-specific concept graph 'without relying on expert annotations'.

> "Notably, GPT4-zs's overall performance even exceeds that of the best traditional supervised baseline, Node2vec. This suggests that LLMs are capable of recovering a domain-specific concept graph without relying on expert annotations."

## Discussion


## Related Claims
- [CoT prompting more frequently results in negative predictions in concept graph recovery, which the authors identify as a drawback that suppresses performance.](cot-prompting-hurts-concept-graph-recovery.md) — related
- [Appending LectureBankCD documents diminishes zero-shot concept graph recovery, while incorporating Wikipedia content yields improvements and outperforms LectureBankCD.](external-data-effects-concept-graph-recovery.md) — related
- [Zero-shot GPT-4 and GPT-4o surpass the best supervised baseline on NLP prerequisite link prediction, and RAG yields further improvement](zero-shot-llm-link-prediction-beats-supervised.md) — possibly the same claim (merge candidate)
- [PSI-KT's inferred prerequisite graphs best align with annotated ground truth, and their edge probabilities positively and significantly predict causal support](psi-kt-prerequisite-graph-interpretability.md) — related
