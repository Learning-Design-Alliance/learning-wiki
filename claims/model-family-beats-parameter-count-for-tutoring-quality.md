---
type: claim
title: Model family and instruction-tuning approach appear better predictors of tutoring quality than parameter count alone
description: Model family and instruction-tuning approach appear better predictors of tutoring quality than parameter count alone
id: model-family-beats-parameter-count-for-tutoring-quality
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: weak
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: h-chad-lane-2026
    resource: "https://doi.org/10.48550/arXiv.2607.05571"
    title: "H. Chad Lane, Bryson Kageler. (2026). CSTutorBench: Benchmarking Small Language Models as Tutors for Block-Based Programming. SLM4ED'26: The 1st Workshop of Small Language Models for Education. https://github.com/InviteInstitute/CSTutorBench [doi:10.48550/arXiv.2607.05571](https://doi.org/10.48550/arXiv.2607.05571)"
    author: H. Chad Lane, Bryson Kageler
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Model family and instruction-tuning approach appear better predictors of tutoring quality than parameter count alone

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Within the 11-model sample, qwen3.5 at 9B parameters (79%) outperformed the 120B nemotron-3-super (73%), and deepseek-r1 at 8B (77%) scored well above the 30B qwen3-coder (52%), suggesting family-level differences influence tutoring quality better than size alone. [→ H. Chad Lane 2026](#h-chad-lane-2026)

## Evidence

### H. Chad Lane 2026

H. Chad Lane, Bryson Kageler. (2026). CSTutorBench: Benchmarking Small Language Models as Tutors for Block-Based Programming. SLM4ED'26: The 1st Workshop of Small Language Models for Education. https://github.com/InviteInstitute/CSTutorBench [doi:10.48550/arXiv.2607.05571](https://doi.org/10.48550/arXiv.2607.05571)

`q2 · i?` · `design · r2`

Comparison of overall Trial 2 scores across 11 models from six families (Table 2). The top three were gemma-4:31b (89%), qwen3.5:9b (79%), and qwen3.6 (78%); the weakest included olmo-3:7b (49%) and gemma3:4b (50%). The authors state they cannot cleanly disentangle family, instruction tuning, and parameter count with only 11 models.

> "Notably, qwen3.5 achieves this with only 9B parameters, outperforming the 120B nemotron-3-super (73%) by 6 percentage points."

## Discussion


## Related Claims
- [CDPK performance scales with model size, with a sharp Pareto-frontier drop-off below around 8B parameters](cdpk-scales-with-model-size-dropoff-below-8b.md) — related
- [Under identical LoRA hyperparameters and training data, the 27B Gemma model outperforms the 70B LLaMA model on every computed essay-scoring metric](model-scale-not-predictor-lora-scoring.md) — a narrower finding that bears on this claim
- [A research-grounded prompt revision improved scores for 10 of 11 models, with gains of 6.6 to 16.2 percentage points](prompt-revision-improves-tutoring-scores-ten-of-eleven.md) — related
- [Model scale does not consistently improve pedagogical safety: within the Qwen2.5 family the 72B model beats the 7B on only 17 of 33 subject-dimension pairs](llm-scale-does-not-predict-tutor-safety.md) — a narrower finding that bears on this claim
- [Adaptation gains grow monotonically with model capacity under the same LoRA recipe, though three data points cannot establish a scaling law](adaptation-gains-grow-with-model-capacity.md) — related
- [Education-oriented instruction tuning consistently improves curriculum grounding, K-12 problem solving, and pedagogical tutoring at every evaluated model scale](omniedu-tuning-improves-all-three-educational-capability-groups.md) — related
- [Six AI tutors individually matched human tutoring, with Gemma 4 31B equivalent at 918× lower cost per percentage point of learning gain](gemma-4-31b-equivalent-human-tutoring-918x-cheaper.md) — related
- Scaling model parameters brings only marginal gains in logical reasoning, and even the largest base models fall short of reasoning models — related
