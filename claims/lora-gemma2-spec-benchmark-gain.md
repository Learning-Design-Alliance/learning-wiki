---
type: claim
title: "A LoRA fine-tuned Gemma 2 2B model earned 83.4% of the maximum rubric score on a 200-task held-out benchmark versus 43.8% for the base model"
description: "A LoRA fine-tuned Gemma 2 2B model earned 83.4% of the maximum rubric score on a 200-task held-out benchmark versus 43.8% for the base model"
id: lora-gemma2-spec-benchmark-gain
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: mzwri-et-al-2026
    resource: "https://doi.org/10.48550/arXiv.2612.20965"
    title: "Mzwri, K., Turcsányi-Szabó, M., & Pluhár, Z. (2026). Curriculum-Aligned Formal Program Specification Using a Locally Fine-Tuned Small Language Model: Benchmark Evaluation and Student Perceptions. arXiv. [doi:10.48550/arXiv.2612.20965](https://doi.org/10.48550/arXiv.2612.20965)"
    author: "Mzwri, K., Turcsányi-Szabó, M., & Pluhár, Z."
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: mzwri-et-al-2026-2
    resource: "https://doi.org/10.48550/arXiv.2612.20965"
    title: "Mzwri, K., Turcsányi-Szabó, M., & Pluhár, Z. (2026). Curriculum-Aligned Formal Program Specification Using a Locally Fine-Tuned Small Language Model: Benchmark Evaluation and Student Perceptions. arXiv. [doi:10.48550/arXiv.2612.20965](https://doi.org/10.48550/arXiv.2612.20965)"
    author: "Mzwri, K., Turcsányi-Szabó, M., & Pluhár, Z."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# A LoRA fine-tuned Gemma 2 2B model earned 83.4% of the maximum rubric score on a 200-task held-out benchmark versus 43.8% for the base model

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On a 200-task expert-curated benchmark of summation and counting specification tasks, the fine-tuned model obtained 2,002.5 of 2,400 points (83.4%) versus 1,051.5 (43.8%) for the base Gemma 2 2B model, a difference of 951.0 points (4.76 per task). [→ Mzwri et al. 2026](#mzwri-et-al-2026)
`q2 i?` Annotator agreement on the rubric was substantial: quadratically weighted Cohen's kappa was 0.78 for semantic correctness and 0.86 for formal representation. [→ Mzwri et al. 2026 (2)](#mzwri-et-al-2026-2)

## Evidence

### Mzwri et al. 2026

Mzwri, K., Turcsányi-Szabó, M., & Pluhár, Z. (2026). Curriculum-Aligned Formal Program Specification Using a Locally Fine-Tuned Small Language Model: Benchmark Evaluation and Student Perceptions. arXiv. [doi:10.48550/arXiv.2612.20965](https://doi.org/10.48550/arXiv.2612.20965)

`q2 · i?` · `design · r2`

Expert-rubric benchmark evaluation of 200 held-out expert-curated summation and counting tasks; each model generated one response per task, yielding 400 outputs. The quoted aggregate shows the fine-tuned model at "83.4%" versus "43.8%" for the base, a difference of 951.0 points.

> "The fine-tuned model obtained 2,002.5 of 2,400 possible points (83.4%), compared with 1,051.5 points (43.8%) for the base model, a difference of 951.0 points, equivalent to 4.76 points per task."

### Mzwri et al. 2026 (2)

Mzwri, K., Turcsányi-Szabó, M., & Pluhár, Z. (2026). Curriculum-Aligned Formal Program Specification Using a Locally Fine-Tuned Small Language Model: Benchmark Evaluation and Student Perceptions. arXiv. [doi:10.48550/arXiv.2612.20965](https://doi.org/10.48550/arXiv.2612.20965)

`q2 · i?` · `design · r2`

Two annotators independently scored a stratified shared subset of 160 tasks (80% of the benchmark) covering both models; agreement was assessed from 1,280 paired component-level ratings per dimension. Kappa values are as printed.

> "Inter-rater reliability was 𝜅w = 0.78 for semantic correctness and 𝜅w = 0.86 for formal representation."

## Discussion
Problems in the article itself, found on checking this page against it: The wiki cites this paper as 2024, but its reference list includes 2026 works and web pages retrieved in November 2026; 2024 is the data-collection year, so the citation year and entry anchor are wrong.

## Related Claims
- [Fine-tuning raised combined rubric scores on all four specification components, largest for Postcondition (+258.0 points)](component-level-rubric-gains.md) — possibly the same claim (merge candidate)
- [LoRA fine-tuning chiefly closed the formal-representation gap: 84.9% versus 17.3% for the base model, against a smaller semantic-correctness gain (82.0% vs. 70.4%)](formal-representation-gap-closed.md) — related
- [Under identical LoRA hyperparameters and training data, the 27B Gemma model outperforms the 70B LLaMA model on every computed essay-scoring metric](model-scale-not-predictor-lora-scoring.md) — related
- [A LoRA-adapted open-weight Gemma-3-27B model fine-tuned on 120 essays outperforms a fine-tuned GPT-3.5 baseline on TOEFL essay scoring across all reported metrics](gemma-27b-lora-beats-gpt35-essay-scoring.md) — related
- [LLaMA's LoRA adaptation compresses its prediction range to roughly 2.0–4.0, while Gemma maintains a broader distribution closer to the ground truth](llama-prediction-range-compression.md) — related
- [LoRA fine-tuning hyperparameters are not model-agnostic: increasing rank above 64 destroyed LLaMA's feedback generation while Gemma remained robust](lora-rank-sensitivity-architecture-dependent.md) — related
- [LoRA adaptation adds only 0.6M trainable parameters on an 86.4M frozen backbone, keeping methods lightweight relative to LLM-based scoring](lora-parameter-efficiency-drawing-scoring.md) — related
- [Both fine-tuned models show regression toward the mean in score-wise bias, and error rises monotonically above score 3.0, with high scores hardest to predict](score-wise-bias-regression-to-mean-awe.md) — related
