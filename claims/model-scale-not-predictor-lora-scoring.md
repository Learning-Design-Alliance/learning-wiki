---
type: claim
title: Under identical LoRA hyperparameters and training data, the 27B Gemma model outperforms the 70B LLaMA model on every computed essay-scoring metric
description: Under identical LoRA hyperparameters and training data, the 27B Gemma model outperforms the 70B LLaMA model on every computed essay-scoring metric
id: model-scale-not-predictor-lora-scoring
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: john-maurice-gayed-2026
    resource: "https://doi.org/10.48550/arxiv.2606.12801"
    title: "John Maurice Gayed. (2026). AiAWE: An Open-Source LLM Automated Writing Evaluation System Using LoRA-Adapted Instruction-Tuned Models. A PREPRINT. https://arxiv.org/abs/2606.12801 [doi:10.48550/arxiv.2606.12801](https://doi.org/10.48550/arxiv.2606.12801)"
    author: John Maurice Gayed
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Under identical LoRA hyperparameters and training data, the 27B Gemma model outperforms the 70B LLaMA model on every computed essay-scoring metric

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` With identical training data (120 essays) and identical LoRA hyperparameters, Gemma-3-27B achieves lower RMSE (0.474 vs. 0.512), lower MAE (0.335 vs. 0.379), higher QWK (0.828 vs. 0.777), and higher ±0.5 agreement (90.56% vs. 87.22%) than LLaMA-3.3-70B. [→ John Maurice Gayed 2026](#john-maurice-gayed-2026)

## Evidence

### John Maurice Gayed 2026

John Maurice Gayed. (2026). AiAWE: An Open-Source LLM Automated Writing Evaluation System Using LoRA-Adapted Instruction-Tuned Models. A PREPRINT. https://arxiv.org/abs/2606.12801 [doi:10.48550/arxiv.2606.12801](https://doi.org/10.48550/arxiv.2606.12801)

`q2 · i?` · `causal · r2`

Head-to-head comparison of the two LoRA-adapted open-weight models on the 360-essay held-out test set, both evaluated under the same Q4_K_M quantisation. The article reports that "the 27B-parameter Gemma model outperforms the 70B-parameter LLaMA model across every metric we computed."

> "Under identical training data (120 essays) and identical LoRA hyperparameters, the 27B-parameter Gemma model outperforms the 70B-parameter LLaMA model across every metric we computed: lower RMSE (0.474 vs. 0.512), lower MAE (0.335 vs. 0.379), higher QWK (0.828 vs. 0.777), and higher±0.5 agreement (90.56% vs. 87.22%)."

## Discussion


## Related Claims
- [A LoRA-adapted open-weight Gemma-3-27B model fine-tuned on 120 essays outperforms a fine-tuned GPT-3.5 baseline on TOEFL essay scoring across all reported metrics](gemma-27b-lora-beats-gpt35-essay-scoring.md) — related
- [LLaMA's LoRA adaptation compresses its prediction range to roughly 2.0–4.0, while Gemma maintains a broader distribution closer to the ground truth](llama-prediction-range-compression.md) — related
- [LoRA fine-tuning hyperparameters are not model-agnostic: increasing rank above 64 destroyed LLaMA's feedback generation while Gemma remained robust](lora-rank-sensitivity-architecture-dependent.md) — related
- [Both fine-tuned models show regression toward the mean in score-wise bias, and error rises monotonically above score 3.0, with high scores hardest to predict](score-wise-bias-regression-to-mean-awe.md) — related
- [CDPK performance scales with model size, with a sharp Pareto-frontier drop-off below around 8B parameters](cdpk-scales-with-model-size-dropoff-below-8b.md) — related
- [LoRA adaptation adds only 0.6M trainable parameters on an 86.4M frozen backbone, keeping methods lightweight relative to LLM-based scoring](lora-parameter-efficiency-drawing-scoring.md) — related
- [Model family and instruction-tuning approach appear better predictors of tutoring quality than parameter count alone](model-family-beats-parameter-count-for-tutoring-quality.md) — a broader claim this one bears on
- [Model size is not the primary factor in outcome-prediction performance](model-size-not-primary-outcome-prediction-factor.md) — related
- [Among the three 8B LLMs, Llama 3 underperforms Apertus and Granite 3.3 on most evaluation metrics](llama-3-underperforms-other-8b-models.md) — related
- [Self-hosted open-weight LLMs offer privacy, reproducibility, and environmental advantages over commercial LLM interfaces in educational ITSs](self-hosted-llm-advantages-education.md) — related
- [Fine-tuned GPT-4o achieves state-of-the-art scoring of TOEFL argumentative essays with QWK 0.84 and RMSE 0.44 against official scores](wraft-finetuned-gpt4o-scoring-qwk-084.md) — related
- [Adaptation gains grow monotonically with model capacity under the same LoRA recipe, though three data points cannot establish a scaling law](adaptation-gains-grow-with-model-capacity.md) — related
- [Carbon per Accuracy as a sustainability metric likely rewards under-trained models because accuracy scales non-linearly with compute](carbon-per-accuracy-rewards-undertrained-models.md) — related
- [A fine-tuned DistilRoBERTa recipe-quality predictor achieves a test-set MAE of 0.39, slightly better than but not significantly different from a mean-prediction baseline of 0.42.](relexset-predictor-mae-better-than-baseline.md) — related
- [A shared-backbone framework with task-specific LoRA adapters achieves average QWK of 0.848 across 27 scoring tasks versus 0.888 for fully fine-tuned models](shared-backbone-lora-qwk-0-848-vs-0-888.md) — related
- [LLM grading performance generally correlates with parameter count, and 4-bit quantization has negligible effect on grading performance](llm-grading-performance-scales-with-parameters.md) — reports the opposite
- [LLM accuracy on physics equation extraction increases with model size but plateaus at approximately 85% around 70B parameters for thinking models](llm-accuracy-plateaus-70b-physics-equation-extraction.md) — related
- [LoRA fine-tuning a small LLM significantly improves answer correctness classification over prompted baselines, with the single-task model with rationale significantly outperforming Llama3 70B without rationale](mathedu-finetuning-improves-correctness-classification.md) — related
- [LoRA fine-tuning improves generated misconception style and raises cosine similarity with expert labels, letting small open-source models rival larger closed-source ones](lora-finetuning-improves-misconception-generation-style.md) — related
- [EME grading improves with larger underlying LLM parameter counts, and correlation gains from ensemble size plateau after roughly three to four high-parameter models](eme-model-size-and-ensemble-plateau.md) — reports the opposite
- [Cloud-hosted GPT-5 reproduced expert misconception mappings with higher recall and F1 than local Llama-3.1-8B](cloud-gpt5-higher-expert-alignment-than-local-llama.md) — related
- [A LoRA fine-tuned Gemma 2 2B model earned 83.4% of the maximum rubric score on a 200-task held-out benchmark versus 43.8% for the base model](lora-gemma2-spec-benchmark-gain.md) — related
