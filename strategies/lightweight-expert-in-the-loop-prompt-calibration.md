---
type: strategy
id: lightweight-expert-in-the-loop-prompt-calibration
title: Lightweight Expert-in-the-Loop prompt calibration for Q-matrix generation
description: "A protocol that shifts the expert \"from a high-volume annotator to an LLM proctor\": a small panel of domain experts annotates a shared subset of items with reasoning, synthesized into few-shot examples that calibrate..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
sources:
  - id: ying-zhang-2026
    resource: "https://arxiv.org/abs/2604.16398"
    title: "Ying Zhang, Ningxi Cheng, Yizhu Gao, Hongmei Li, Lehong Shi, Nicholas Young, Geng Yuan, and Xiaoming Zhai. (2026). A Framework for Human-AI Q-Matrix Refinement: A NeuralCDM Evaluation. https://arxiv.org/abs/2604.16398"
    author: Ying Zhang, Ningxi Cheng, Yizhu Gao, Hongmei Li, Lehong Shi, Nicholas Young, Geng Yuan, and Xiaoming Zhai
---

# Lightweight Expert-in-the-Loop prompt calibration for Q-matrix generation

> **Strategy** · [All strategies](index.md)
> **Evidence** · 7 claims (5 for, 2 mixed) · 3 studies (2 design, 1 associational), `q2` · 0 of 3 report an effect size · 7 claims rest on one study

## Description
A protocol that shifts the expert "from a high-volume annotator to an LLM proctor": a small panel of domain experts annotates a shared subset of items with reasoning, synthesized into few-shot examples that calibrate LLM prompting. Experts target "systematic reasoning errors (e.g., keyword-driven over-tagging)", and "expert effort does not scale linearly with the number of items", instead concentrating on high-leverage prompt failures and ambiguous cases.

## Design Implications

### Context
#### Requirements
- A small panel of domain experts annotating the same item subset with reasoning (five physics education researchers annotated the same five items, 25 response options)
- A structured misconception library and few-shot examples synthesized from expert annotations
#### Constraints
- Prompt variants and model families "are not exhaustive"; additional prompt controls (e.g., self-consistency, retrieval-augmented prompts) may further affect outcomes

### Target Learners
- High school and introductory university students (approx. ages 15 to 19)

### Target Learning Goals
- Accurate item–misconception mapping for cognitive diagnosis and diagnostic feedback

### Affordances
- [Generate And Validate Qmatrix Refinement Framework](../research-methods/generate-and-validate-framework-for-human-ai-q-matrix-refinement.md)

## Claims

- [Cloud-hosted GPT-5 reproduced expert misconception mappings with higher recall and F1 than local Llama-3.1-8B](../claims/cloud-gpt5-higher-expert-alignment-than-local-llama.md) [+W]
- [Early prompt versions produced diagnostically unusable outputs through severe hallucinations (V0) and keyword-driven over-tagging (V1)](../claims/early-prompt-versions-hallucination-overtagging.md) [~W]
- [A GPT-5 (V3) high-confidence Q-matrix achieved the best NeuralCDM fit, exceeding the expert baseline (AUC 0.780 vs 0.717)](../claims/gpt5-v3-high-confidence-qmatrix-exceeds-expert-baseline-fit.md) [+W]
- [Iterative prompt refinement from V1 to V3 improved NeuralCDM model fit across both cloud and local model classes](../claims/prompt-refinement-v1-v3-improves-neuralcdm-fit.md) [+W]
- [Locally deployed Qwen3-8B (V3, High-Only) surpassed the expert baseline AUC (0.752 vs 0.717) despite far fewer parameters](../claims/qwen3-8b-v3-high-only-surpasses-expert-baseline-auc.md) [+W]
- [The LLM judge agrees with human annotators at 87.7% (κ = 0.842) on consensus pairs, but severity-rating agreement is uneven and medium-tier boundaries are uncertain](../claims/judge-calibration-labels-strong-severity-uneven.md) [~W]
- [The framework generalizes under automatically generated Q-matrices without requiring expert annotation](../claims/automatic-qmatrix-extraction-generalization.md) [+W]

## Related Strategies

- [Instruction-guided LLM annotation with human-in-the-loop prompt refinement for large-scale interaction labeling](instruction-guided-llm-annotation-interaction-labels.md)
- [Six-step human-LLM collaborative annotation framework for large-scale emotion dataset construction](human-llm-collaborative-annotation-framework-t-med.md)

## Examples
-

## Key Sources
- Ying Zhang, Ningxi Cheng, Yizhu Gao, Hongmei Li, Lehong Shi, Nicholas Young, Geng Yuan, and Xiaoming Zhai. (2026). A Framework for Human-AI Q-Matrix Refinement: A NeuralCDM Evaluation. https://arxiv.org/abs/2604.16398
