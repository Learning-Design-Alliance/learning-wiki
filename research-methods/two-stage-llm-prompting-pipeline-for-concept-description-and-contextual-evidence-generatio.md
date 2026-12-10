---
type: research-method
id: two-stage-llm-prompting-pipeline-for-concept-description-and-contextual-evidence-generatio
title: Two-stage LLM prompting pipeline for concept description and contextual evidence generation
description: "A prompting recipe creating each concept's semantic text: stage one summarizes core content from Wikipedia articles; stage two casts the LLM as a teacher judging learning order from raw descriptions and documents."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-10
---

# Two-stage LLM prompting pipeline for concept description and contextual evidence generation

> **Research Method** · [All research methods](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A prompting recipe creating each concept's semantic text: stage one summarizes core content from Wikipedia articles; stage two casts the LLM as a teacher judging learning order from raw descriptions and documents. The article aims to 'generate effective text content for the current concept through a two-stage prompt learning with LLMs', then average-pools word vectors into a 300-dimensional embedding.

## Accounts
<!-- How each source describes or uses the method -->
- **Two-stage LLM prompting pipeline for concept description and contextual evidence generation**: A prompting recipe creating each concept's semantic text: stage one summarizes core content from Wikipedia articles; stage two casts the LLM as a teacher judging learning order from raw descriptions and documents. The article aims to 'generate effective text content for the current concept through a two-stage prompt learning with LLMs', then average-pools word vectors into a 300-dimensional embedding. (Kui Xiao et al. (2026))

### Claims
- [On LectureBank, LECDPR's two-stage prompting retains strong performance with a 1.5B LLM, while marginal gains vanish once the Qwen2 family exceeds 7B parameters](../claims/two-stage-prompting-robust-across-llm-scales.md) [+M]
- [Ablation on UCD shows every LECDPR module contributes, with graph embedding and fusion removal reducing the model to a pure text-matching classifier](../claims/lecdpr-ablation-module-contributions.md) [+M]

## Related Research Methods
-

## Key Sources
- Kui Xiao, Lele Zheng, Xiaoxue He, Miao Zhang, Zhifang Huang, Yan Zhang. (2026). LECDPR: LLM Enhancement and Concept-Document Interactive Modeling for Prerequisite Relation Prediction. Proceedings of the Thirty-Fifth International Joint Conference on Artificial Intelligence (IJCAI-26). https://github.com/lecdpr/LECDPR
