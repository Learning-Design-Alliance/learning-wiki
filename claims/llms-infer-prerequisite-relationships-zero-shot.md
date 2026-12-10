---
type: claim
title: Modern LLMs can, to a significant extent, infer prerequisite skill relationships from skill names and descriptions alone in a zero-shot setting
description: Modern LLMs can, to a significant extent, infer prerequisite skill relationships from skill names and descriptions alone in a zero-shot setting
id: llms-infer-prerequisite-relationships-zero-shot
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: le-and-abel-2025
    resource: "https://arxiv.org/abs/2507.18479"
    title: "Ngoc Luyen Le and Marie-Hélène Abel. (2025). How Well Do LLMs Predict Prerequisite Skills? Zero-Shot Comparison to Expert-Defined Concepts. arXiv:2507.18479 [cs.IR]. https://arxiv.org/abs/2507.18479"
    author: Ngoc Luyen Le and Marie-Hélène Abel
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Modern LLMs can, to a significant extent, infer prerequisite skill relationships from skill names and descriptions alone in a zero-shot setting

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Across the 13-model evaluation, the authors conclude that modern LLMs can, to a significant extent, infer prerequisite skill relationships from skill names and descriptions alone, without labeled training examples. [→ Le and & Abel 2025](#le-and-abel-2025)

## Evidence

### Le and & Abel 2025

Ngoc Luyen Le and Marie-Hélène Abel. (2025). How Well Do LLMs Predict Prerequisite Skills? Zero-Shot Comparison to Expert-Defined Concepts. arXiv:2507.18479 [cs.IR]. https://arxiv.org/abs/2507.18479

`q2 · i?` · `design · r2`

The authors' summary interpretation of the full quantitative evaluation in Table II and Figure 4, in which 13 LLMs generated prerequisite lists zero-shot that were scored against expert-defined ESCO ground truth. The text states that "Modern LLMs can, to a significant extent, infer prerequisite skill relationships from skill names and descriptions alone". No effect size is printed.

> "Modern LLMs can, to a significant extent, infer prerequisite skill relationships from skill names and descriptions alone."

## Discussion


## Related Claims
- [Llama4 Maverick Highest F1 Zero Shot Prereq](llama4-maverick-highest-f1-zero-shot-prereq.md)
- [The framework generalizes under automatically generated Q-matrices without requiring expert annotation](automatic-qmatrix-extraction-generalization.md) — related
- [Several strong prerequisite-predicting LLMs respond in under 2 seconds on average, and top performers combine high accuracy with low-to-moderate latency](llm-prereq-latency-under-two-seconds.md) — related
- [Zero-shot GPT-4 and GPT-4o surpass the best supervised baseline on NLP prerequisite link prediction, and RAG yields further improvement](zero-shot-llm-link-prediction-beats-supervised.md) — related
- [Divergence between BERTScore and semantic similarity suggests some LLMs rely on surface-level lexical matching rather than conceptual understanding of prerequisites](bertscore-semantic-similarity-divergence-llm-prereq.md) — related
- [In zero-shot evaluation, GPT-4's multi-label classification results were similar to what might be expected of fine-tuned classifiers, with SetFit and GPT-3.5 showing contrasting precision/recall patterns](gpt4-zero-shot-comparable-finetuned-classifiers.md) — related
- [Zero-shot INSTRUCTKG surpasses the training-free baseline on the MOOC prerequisite benchmark but stays below supervised classifiers](instructkg-zero-shot-mooc-prerequisite-benchmark.md) — a narrower finding that bears on this claim
- [Lower-triangular sparse transition matrices let prerequisite relationships among concepts be extracted purely from learner response data](prerequisite-relationships-from-response-data.md) — related
