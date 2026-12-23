---
type: claim
title: FSM-based evaluation discriminates interactive quality across models, with GPT-5 Mini scoring highest and most tiers significantly separated
description: FSM-based evaluation discriminates interactive quality across models, with GPT-5 Mini scoring highest and most tiers significantly separated
id: fsm-eval-discriminates-model-quality
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: xiaozao-wang-2026
    resource: "https://doi.org/10.48550/arxiv.2606.31012"
    title: "Xiaozao Wang, Zhewei Wang, Hongyi Wen. (2026). Evaluating Interactivity: Toward Automated Assessment of AI-Generated Explorable Explanations. https://arxiv.org/abs/2606.31012 [doi:10.48550/arxiv.2606.31012](https://doi.org/10.48550/arxiv.2606.31012)"
    author: Xiaozao Wang, Zhewei Wang, Hongyi Wen
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: xiaozao-wang-2026-2
    resource: "https://arxiv.org/abs/2606.31012"
    title: "Xiaozao Wang, Zhewei Wang, Hongyi Wen. (2026). Evaluating Interactivity: Toward Automated Assessment of AI-Generated Explorable Explanations. https://arxiv.org/abs/2606.31012"
    author: Xiaozao Wang, Zhewei Wang, Hongyi Wen
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# FSM-based evaluation discriminates interactive quality across models, with GPT-5 Mini scoring highest and most tiers significantly separated

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` FSM metrics significantly separate models: GPT-5 Mini achieves the highest overall score (78.85%) and behavioral coherence (33.13%), significantly outperforming GPT-3.5-Turbo (Δµ = 8.54, p < 0.0001). [→ Xiaozao Wang 2026](#xiaozao-wang-2026)
`q2 i?` FSM evaluation reveals content-dependent interaction demands: structured topics yield more stable transitions, whereas procedural topics show greater variance. [→ Xiaozao Wang 2026 (2)](#xiaozao-wang-2026-2)

## Evidence

### Xiaozao Wang 2026

Xiaozao Wang, Zhewei Wang, Hongyi Wen. (2026). Evaluating Interactivity: Toward Automated Assessment of AI-Generated Explorable Explanations. https://arxiv.org/abs/2606.31012 [doi:10.48550/arxiv.2606.31012](https://doi.org/10.48550/arxiv.2606.31012)

`q2 · i?` · `design · r2`

Two-sample Student's t-tests over FSM scores for the six-model study of 2497 generated explanations, reported in Results. GPT-5 Mini scored highest, with a significant separation from GPT-3.5-Turbo; GPT-3.5-Turbo and DeepSeek-V3 showed no significant difference (Δµ = 0.18, p = 0.884).

> "FSM metrics clearly separate models: GPT-5 Mini achieves the highest overall score (78.85%) and behavioral coherence (33.13%), significantly outperforming GPT-3.5-Turbo ( ∆µ= 8.54 , p <0.0001 )."

### Xiaozao Wang 2026 (2)

Xiaozao Wang, Zhewei Wang, Hongyi Wen. (2026). Evaluating Interactivity: Toward Automated Assessment of AI-Generated Explorable Explanations. https://arxiv.org/abs/2606.31012

`q2 · i?` · `design · r2`

Same discriminative-power analysis (RQ2, Fig. 4) reporting that interaction quality varies by content type: structured topics produced more stable transitions while procedural topics showed greater variance in FSM-based scores.

> "FSM evaluation further reveals content-dependent interaction demands: structured topics yield more stable transitions, whereas procedural topics show greater variance."

## Discussion


## Related Claims
- [FSM-based evaluation aligns with human judgments of interactivity, functional correctness, and visual quality more strongly than VLM and unit-test baselines on balanced data](fsm-eval-aligns-with-human-interactivity-judgments.md) — related
- [Under FSM metrics, GPT-3.5-Turbo outperforms GPT-4o-Mini, reversing that model's higher rank on coding-oriented leaderboards](fsm-gpt35-outperforms-gpt4o-mini-reversal.md) — related
- [The OpenAI gpt-4o reference model outperformed all quantised models on human-rated coherence, fluency, relevance and cultural appropriateness, serving as an upper benchmark](gpt-4o-reference-outperformed-quantised-models-human-ratings.md) — related
- [HAL's text-based human-likeness advantage did not transfer to embodied audiovisual interaction, and measured 3E performance was virtually identical between models](hal-human-likeness-did-not-transfer-embodied.md) — related
- [ChatGPT sustains coherent, human-like multi-topic conversation and produces convincing creative content, as shown by the authors' own prompting test](chatgpt-interactive-conversational-capability.md) — related
- [No significant differences emerged between GPT-3.5 Turbo and Claude 3 Opus on affective, collaborative, or performance measures](no-difference-gpt35-turbo-claude3-opus.md) — related
- [Under multi-strategy attack on a role-playing healthcare agent, overall robustness scores were 0.63 to 0.71 across three LLM families, with Claude-3.5-Haiku significantly more robust than Llama-3.3-70B](cross-model-rpla-degradation-consistent.md) — related
- [Prompting alone could not keep the gpt-3.5-turbo model on-topic, while the text-davinci-002 engine stayed on-topic in the deployed chatbot](gpt35-turbo-off-topic-prompting-insufficient.md) — related
- [Cost and performance are correlated but not proportional: GPT-5 mini scored 75% at $0.26 while Claude Opus 4 underperformed at 57.0% despite high cost](mllm-cost-performance-not-proportional.md) — related
- [Transfer effects are context-dependent: task-based and self-narrative indicators show ceiling effects or limited group differences, while behavioral-interaction measures discriminate more strongly](transfer-context-dependence-measurement.md) — related
