---
type: claim
title: CoT prompting more frequently results in negative predictions in concept graph recovery, which the authors identify as a drawback that suppresses performance.
description: CoT prompting more frequently results in negative predictions in concept graph recovery, which the authors identify as a drawback that suppresses performance.
id: cot-prompting-hurts-concept-graph-recovery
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
---

# CoT prompting more frequently results in negative predictions in concept graph recovery, which the authors identify as a drawback that suppresses performance.

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Comparing CoT and zero-shot prompts with GPT4 on NLP and CV concept graph recovery, CoT Prompting more frequently results in negative predictions, a drawback the authors say somewhat suppresses system performance. [→ Yang et al. 2024](#yang-et-al-2024)

## Evidence

### Yang et al. 2024

Rui Yang, Boming Yang, Sixun Ouyang, Tianwei She, Aosong Feng, Yuang Jiang, Freddy Lecue, Jinghui Lu, Irene Li. (2024). Leveraging Large Language Models for Concept Graph Recovery and Question Answering in NLP Education. https://arxiv.org/abs/2402.14293

`q2 · i?` · `causal · r2`

Ablation comparing zero-shot and CoT prompts with GPT4 across NLP and CV concept graph recovery (Table 5) finds that 'CoT Prompting more fre- quently results in negative predictions', which the authors call 'a drawback for our study'.

> "We further find that CoT Prompting more fre- quently results in negative predictions. This finding serves as a drawback for our study, as it somewhat suppresses the performance of our system."

## Discussion


## Related Claims
- [GPT4's zero-shot concept graph recovery exceeds the best traditional supervised baseline, Node2vec, without relying on expert annotations.](gpt4-zeroshot-concept-graph-recovery-exceeds-supervised-baselines.md) — related
- [Appending LectureBankCD documents diminishes zero-shot concept graph recovery, while incorporating Wikipedia content yields improvements and outperforms LectureBankCD.](external-data-effects-concept-graph-recovery.md) — related
- [Zero-shot GPT-4 and GPT-4o surpass the best supervised baseline on NLP prerequisite link prediction, and RAG yields further improvement](zero-shot-llm-link-prediction-beats-supervised.md) — related
- [Curricular chain-of-thought prompting improves competency-classification accuracy over zero-shot, with gains concentrated in larger models, while definition-based prompting does not improve performance](curricular-cot-improves-accuracy-larger-models.md) — related
- [Chain-of-thought prompting increases recall at the expense of precision for GPT-4 but lowers GPT-3.5 performance](cot-recall-precision-tradeoff-socratic.md) — related
