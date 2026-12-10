---
type: claim
title: Several strong prerequisite-predicting LLMs respond in under 2 seconds on average, and top performers combine high accuracy with low-to-moderate latency
description: Several strong prerequisite-predicting LLMs respond in under 2 seconds on average, and top performers combine high accuracy with low-to-moderate latency
id: llm-prereq-latency-under-two-seconds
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
  - id: le-and-abel-2025-2
    resource: "https://arxiv.org/abs/2507.18479"
    title: "Ngoc Luyen Le and Marie-Hélène Abel. (2025). How Well Do LLMs Predict Prerequisite Skills? Zero-Shot Comparison to Expert-Defined Concepts. arXiv:2507.18479 [cs.IR]. https://arxiv.org/abs/2507.18479"
    author: Ngoc Luyen Le and Marie-Hélène Abel
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Several strong prerequisite-predicting LLMs respond in under 2 seconds on average, and top performers combine high accuracy with low-to-moderate latency

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Gemini-2.0-Flash, GPT-4o, and LLaMA4-Maverick delivered prerequisite predictions in under 2 seconds on average, which the authors deem viable for interactive educational systems. [→ Le and & Abel 2025](#le-and-abel-2025)
`q2 i?` Claude-3-Opus, LLaMA4-Maverick, and Qwen2-72B achieve both high accuracy and low-to-moderate latency, indicating good prerequisite reasoning does not require slow inference. [→ Le and & Abel 2025 (2)](#le-and-abel-2025-2)

## Evidence

### Le and & Abel 2025

Ngoc Luyen Le and Marie-Hélène Abel. (2025). How Well Do LLMs Predict Prerequisite Skills? Zero-Shot Comparison to Expert-Defined Concepts. arXiv:2507.18479 [cs.IR]. https://arxiv.org/abs/2507.18479

`q2 · i?` · `design · r2`

Latency analysis across the 13 evaluated models, reported in Figure 4 on a log scale with minimum, mean, and maximum inference times. The text states some models "delivered predictions in under 2 seconds on average".

> "Some models, such as Gemini-2.0-Flash, GPT-4o, and LLaMA4-Maverick, delivered predictions in under 2 seconds on average, making them viable for interactive educational systems."

### Le and & Abel 2025 (2)

Ngoc Luyen Le and Marie-Hélène Abel. (2025). How Well Do LLMs Predict Prerequisite Skills? Zero-Shot Comparison to Expert-Defined Concepts. arXiv:2507.18479 [cs.IR]. https://arxiv.org/abs/2507.18479

`q2 · i?` · `design · r2`

Same latency analysis joined to the Table II accuracy results: "several top-performing models - Claude-3-Opus, LLaMA4-Maverick, and Qwen2-72B - achieve both high accuracy and low-to-moderate latency", linking prediction quality to practical deployability.

> "Importantly, several top-performing models - Claude-3-Opus, LLaMA4-Maverick, and Qwen2-72B - achieve both high accuracy and low-to-moderate latency, showing that good prerequisite reasoning doesn't have to slow down inference."

## Discussion


## Related Claims
- [Llama4 Maverick Highest F1 Zero Shot Prereq](llama4-maverick-highest-f1-zero-shot-prereq.md)
- [Reasoning models performed best for case generation but were unsuitable for real-time patient simulation due to long response latency](reasoning-models-latency-unsuitable-simulator.md) — related
- [Modern LLMs can, to a significant extent, infer prerequisite skill relationships from skill names and descriptions alone in a zero-shot setting](llms-infer-prerequisite-relationships-zero-shot.md) — related
