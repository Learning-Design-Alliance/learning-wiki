---
type: claim
title: Appending LectureBankCD documents diminishes zero-shot concept graph recovery, while incorporating Wikipedia content yields improvements and outperforms LectureBankCD.
description: Appending LectureBankCD documents diminishes zero-shot concept graph recovery, while incorporating Wikipedia content yields improvements and outperforms LectureBankCD.
id: external-data-effects-concept-graph-recovery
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
    kind: causal
    rigour: 2
  - id: yang-et-al-2024-2
    resource: "https://arxiv.org/abs/2402.14293"
    title: "Rui Yang, Boming Yang, Sixun Ouyang, Tianwei She, Aosong Feng, Yuang Jiang, Freddy Lecue, Jinghui Lu, Irene Li. (2024). Leveraging Large Language Models for Concept Graph Recovery and Question Answering in NLP Education. https://arxiv.org/abs/2402.14293"
    author: Rui Yang, Boming Yang, Sixun Ouyang, Tianwei She, Aosong Feng, Yuang Jiang, Freddy Lecue, Jinghui Lu, Irene Li
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Appending LectureBankCD documents diminishes zero-shot concept graph recovery, while incorporating Wikipedia content yields improvements and outperforms LectureBankCD.

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Incorporating LectureBankCD documents as additional information in CGPrompt significantly diminishes concept graph recovery performance. [→ Yang et al. 2024](#yang-et-al-2024)
`q2 i?` Incorporating Wikipedia introductory paragraphs yields improvements and outperforms the use of LectureBankCD documents. [→ Yang et al. 2024 (2)](#yang-et-al-2024-2)

## Evidence

### Yang et al. 2024

Rui Yang, Boming Yang, Sixun Ouyang, Tianwei She, Aosong Feng, Yuang Jiang, Freddy Lecue, Jinghui Lu, Irene Li. (2024). Leveraging Large Language Models for Concept Graph Recovery and Question Answering in NLP Education. https://arxiv.org/abs/2402.14293

`q2 · i?` · `causal · r2`

External-data ablation with LLaMa as base model on the NLP domain (Fig. 4) shows that 'incorporating LectureBankCD documents (Doc.) significantly diminishes performance', attributed to 'the introduction of noise and excessively lengthy content'.

> "our findings indicate that incorporating LectureBankCD documents (Doc.) significantly diminishes performance. This decline can be attributed to the introduction of noise and excessively lengthy content, which proves challenging for the LLM to process effectively."

### Yang et al. 2024 (2)

Rui Yang, Boming Yang, Sixun Ouyang, Tianwei She, Aosong Feng, Yuang Jiang, Freddy Lecue, Jinghui Lu, Irene Li. (2024). Leveraging Large Language Models for Concept Graph Recovery and Question Answering in NLP Education. https://arxiv.org/abs/2402.14293

`q2 · i?` · `design · r2`

In the same NLP-domain external-data ablation with LLaMa as base model (Fig. 4), incorporating Wikipedia content 'also yields improve- ments and outperforms the use of LectureBankCD', which the authors attribute to likely higher text quality.

> "Incorporating Wikipedia content (Wiki.), on the other hand, also yields improve- ments and outperforms the use of LectureBankCD,"

## Discussion


## Related Claims
- [CoT prompting more frequently results in negative predictions in concept graph recovery, which the authors identify as a drawback that suppresses performance.](cot-prompting-hurts-concept-graph-recovery.md) — related
- [GPT4's zero-shot concept graph recovery exceeds the best traditional supervised baseline, Node2vec, without relying on expert annotations.](gpt4-zeroshot-concept-graph-recovery-exceeds-supervised-baselines.md) — related
- [Zero-shot GPT-4 and GPT-4o surpass the best supervised baseline on NLP prerequisite link prediction, and RAG yields further improvement](zero-shot-llm-link-prediction-beats-supervised.md) — related
