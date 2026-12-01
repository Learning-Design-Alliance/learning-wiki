---
type: claim
title: EME grading improves with larger underlying LLM parameter counts, and correlation gains from ensemble size plateau after roughly three to four high-parameter models
description: EME grading improves with larger underlying LLM parameter counts, and correlation gains from ensemble size plateau after roughly three to four high-parameter models
id: eme-model-size-and-ensemble-plateau
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-01
evidence_strength: weak
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: pathak-2025
    resource: "https://arxiv.org/abs/2503.23989"
    title: "Pathak, Aditya, Gandhi, Rachit, Uttam, Vaibhav, Ramamoorthy, Arnav, Ghosh, Pratyush, Jindal, Aaryan Raj, Verma, Shreyash, Mittal, Aditya, Ased, Aashna, Khatri, Chirag, Nakka, Yashwanth, Devansh, Challa, Jagat Sesh, Kumar, Dhruv. (2025). Rubric Is All You Need: Improving LLM-based Code Evaluation With Question-Specific Rubrics. https://arxiv.org/abs/2503.23989"
    author: Pathak, Aditya, Gandhi, Rachit, Uttam, Vaibhav, Ramamoorthy, Arnav, Ghosh, Pratyush, Jindal, Aaryan Raj, Verma, Shreyash, Mittal, Aditya, Ased, Aashna, Khatri, Chirag, Nakka, Yashwanth, Devansh, Challa, Jagat Sesh, Kumar, Dhruv
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: pathak-2025-2
    resource: "https://arxiv.org/abs/2503.23989"
    title: "Pathak, Aditya, Gandhi, Rachit, Uttam, Vaibhav, Ramamoorthy, Arnav, Ghosh, Pratyush, Jindal, Aaryan Raj, Verma, Shreyash, Mittal, Aditya, Ased, Aashna, Khatri, Chirag, Nakka, Yashwanth, Devansh, Challa, Jagat Sesh, Kumar, Dhruv. (2025). Rubric Is All You Need: Improving LLM-based Code Evaluation With Question-Specific Rubrics. https://arxiv.org/abs/2503.23989"
    author: Pathak, Aditya, Gandhi, Rachit, Uttam, Vaibhav, Ramamoorthy, Arnav, Ghosh, Pratyush, Jindal, Aaryan Raj, Verma, Shreyash, Mittal, Aditya, Ased, Aashna, Khatri, Chirag, Nakka, Yashwanth, Devansh, Challa, Jagat Sesh, Kumar, Dhruv
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# EME grading improves with larger underlying LLM parameter counts, and correlation gains from ensemble size plateau after roughly three to four high-parameter models

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` EME performance improves as the parameter size of the underlying language model increases, with smaller models showing greater inconsistencies and lower correlation. [→ Pathak 2025](#pathak-2025)
`q2 i?` Correlation coefficients increase with ensemble size until an optimal range of about three to four high-parameter models, beyond which gains plateau. [→ Pathak 2025 (2)](#pathak-2025-2)

## Evidence

### Pathak 2025

Pathak, Aditya, Gandhi, Rachit, Uttam, Vaibhav, Ramamoorthy, Arnav, Ghosh, Pratyush, Jindal, Aaryan Raj, Verma, Shreyash, Mittal, Aditya, Ased, Aashna, Khatri, Chirag, Nakka, Yashwanth, Devansh, Challa, Jagat Sesh, Kumar, Dhruv. (2025). Rubric Is All You Need: Improving LLM-based Code Evaluation With Question-Specific Rubrics. https://arxiv.org/abs/2503.23989

`q2 · i?` · `design · r2`

Additional EME experiments (§6.2.4) on model parameter size and ensemble size. The article reports "The performance of EME improves as the parameter size of the underlying language model increases," with lower-parameter models exhibiting greater inconsistencies and lower correlation.

> "The performance of EME improves as the parameter size of the underlying language model increases. Larger models tend to demonstrate enhanced reasoning and evaluation capabilities, resulting in more accurate scoring and feedback generation."

### Pathak 2025 (2)

Pathak, Aditya, Gandhi, Rachit, Uttam, Vaibhav, Ramamoorthy, Arnav, Ghosh, Pratyush, Jindal, Aaryan Raj, Verma, Shreyash, Mittal, Aditya, Ased, Aashna, Khatri, Chirag, Nakka, Yashwanth, Devansh, Challa, Jagat Sesh, Kumar, Dhruv. (2025). Rubric Is All You Need: Improving LLM-based Code Evaluation With Question-Specific Rubrics. https://arxiv.org/abs/2503.23989

`q2 · i?` · `design · r2`

Ensemble-size experiments for EME using high-parameter LLMs: "a significant increase in correlation coefficients is observed as ensemble size increases" until "an optimal range—typically around three to four models," with gains plateauing beyond that threshold.

> "Initially, a significant increase in correlation coefficients is observed as ensemble size increases. This trend continues until the ensemble reaches an optimal range—typically around three to four models when employing high-parameter LLMs, such as GPT-4 and Claude 3."

## Discussion


## Related Claims
- [LLM grading performance generally correlates with parameter count, and 4-bit quantization has negligible effect on grading performance](llm-grading-performance-scales-with-parameters.md) — related
- [Smaller LLMs more often used undefined symbols, missed equations, and hallucinated equations; a 14B parameter model (Phi4) achieved only about 70% accuracy on the task](small-llms-undefined-symbols-phi4-70-percent.md) — related
- [Under identical LoRA hyperparameters and training data, the 27B Gemma model outperforms the 70B LLaMA model on every computed essay-scoring metric](model-scale-not-predictor-lora-scoring.md) — reports the opposite
