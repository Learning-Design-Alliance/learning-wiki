---
type: research-method
id: cgprompt-zero-shot-llm-prompting-for-concept-graph-recovery
title: "CGPrompt: zero-shot LLM prompting for concept graph recovery"
description: CGPrompt (Concept Graph Prompt) recovers a domain-specific concept graph from a predefined concept set using LLMs in a zero-shot setting.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-10
---

# CGPrompt: zero-shot LLM prompting for concept graph recovery

> **Research Method** · [All research methods](index.md)
> **Evidence** · 3 claims (1 for, 2 mixed) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 3 claims rest on one study

## Description
CGPrompt (Concept Graph Prompt) recovers a domain-specific concept graph from a predefined concept set using LLMs in a zero-shot setting. Its core prompt provides 'the domain name, the definition and description of the dependency relation to be predicted, and the query concepts', asking whether learning one concept helps in understanding another. The article used GPT4 with CGPrompt to recover the full NLP concept set later queried by CGLLM.

## Accounts
<!-- How each source describes or uses the method -->
- **CGPrompt: zero-shot LLM prompting for concept graph recovery**: CGPrompt (Concept Graph Prompt) recovers a domain-specific concept graph from a predefined concept set using LLMs in a zero-shot setting. Its core prompt provides 'the domain name, the definition and description of the dependency relation to be predicted, and the query concepts', asking whether learning one concept helps in understanding another. The article used GPT4 with CGPrompt to recover the full NLP concept set later queried by CGLLM. (Rui Yang et al. (2024))

### Claims
- [GPT4's zero-shot concept graph recovery exceeds the best traditional supervised baseline, Node2vec, without relying on expert annotations.](../claims/gpt4-zeroshot-concept-graph-recovery-exceeds-supervised-baselines.md) [+M]
- [CoT prompting more frequently results in negative predictions in concept graph recovery, which the authors identify as a drawback that suppresses performance.](../claims/cot-prompting-hurts-concept-graph-recovery.md) [~M]
- [Appending LectureBankCD documents diminishes zero-shot concept graph recovery, while incorporating Wikipedia content yields improvements and outperforms LectureBankCD.](../claims/external-data-effects-concept-graph-recovery.md) [~M]

## Related Research Methods
-

## Key Sources
- Rui Yang, Boming Yang, Sixun Ouyang, Tianwei She, Aosong Feng, Yuang Jiang, Freddy Lecue, Jinghui Lu, Irene Li. (2024). Leveraging Large Language Models for Concept Graph Recovery and Question Answering in NLP Education. https://arxiv.org/abs/2402.14293
