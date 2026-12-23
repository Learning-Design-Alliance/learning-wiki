---
type: claim
title: Success rates decrease monotonically from easy to medium to hard difficulty levels across all models
description: Success rates decrease monotonically from easy to medium to hard difficulty levels across all models
id: monotonic-difficulty-decline-turtleai
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: chao-wen-2026
    resource: "https://doi.org/10.48550/arxiv.2606.03626"
    title: "Chao Wen, Jacqueline Staub, and Adish Singla. (2026). TURTLEAI: Benchmarking Multimodal Models for Visual Programming in Turtle Graphics. https://arxiv.org/abs/2606.03626 [doi:10.48550/arxiv.2606.03626](https://doi.org/10.48550/arxiv.2606.03626)"
    author: Chao Wen, Jacqueline Staub, and Adish Singla
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Success rates decrease monotonically from easy to medium to hard difficulty levels across all models

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` All models exhibit a clear monotonic trend, with success rates highest on easy tasks and decreasing on medium and hard tasks. [→ Chao Wen 2026](#chao-wen-2026)

## Evidence

### Chao Wen 2026

Chao Wen, Jacqueline Staub, and Adish Singla. (2026). TURTLEAI: Benchmarking Multimodal Models for Visual Programming in Turtle Graphics. https://arxiv.org/abs/2606.03626 [doi:10.48550/arxiv.2606.03626](https://doi.org/10.48550/arxiv.2606.03626)

`q2 · i?` · `design · r2`

Fine-grained analysis of symbolic success rates across the three labeled difficulty levels (Figure 5b) for representative VLMs. The article reports "a clear monotonic trend, with success rates highest on easy tasks and decreasing on medium and hard tasks", supporting the validity of the difficulty labeling. No effect size is printed.

> "Across difficulty levels (see Figure 5b), all models exhibit a clear monotonic trend, with success rates highest on easy tasks and decreasing on medium and hard tasks, suggesting that the difficulty levels in our datasets capture meaningful differences in task complexity."

## Discussion


## Related Claims
- [LLM difficulty labels track structural question features: stem length, option length, and digits in stems rise monotonically across Easy, Medium, and Hard labels](llm-difficulty-labels-track-structural-item-features.md) — related
- [Editing questions according to a hypothesis shifts measured difficulty in the expected direction](hypothesis-guided-editing-shifts-difficulty-causally.md) — related
- [Across frontier LLMs, Counseling is the easiest educational activity center (average 8.78) while Assessment and Research are hardest (8.42), and performance degrades from Easy to Hard difficulty](center-difficulty-difficulty-degradation-llms.md) — related
- [Task difficulty increases hesitations, with significantly more hesitations on Medium and Hard tasks than Easy tasks](task-difficulty-increases-hesitations-scratch-videos.md) — related
- [Task difficulty increases error counts, with significantly more errors on Medium and Hard tasks than Easy tasks](task-difficulty-increases-errors-scratch-videos.md) — related
- [Goal setting improves performance](goal-setting-improves-performance.md) — related
- [On MedQA, GPT-5.4-mini's accuracy increases monotonically with prompt sophistication across semantically equivalent questions, with generated Low Literacy prompt variants scoring significantly below Prompt Engineer variants](prompt-privilege-monotonic-accuracy-gap-medqa.md) — related
- [Generated hypotheses discriminate hard from easy questions, mostly with medium-to-large effects](hypotheses-discriminate-difficulty-effect-sizes.md) — related
- [LLM accuracy declines steadily as question complexity increases, from roughly 80% on recall questions to 28.6–33.3% on case-analysis questions, mirroring the human trend](llm-accuracy-declines-with-question-complexity.md) — a narrower finding that bears on this claim
- [Expert hints raised GPT-4V's accuracy and flattened its performance across question difficulty levels, while medical students' performance declined with difficulty](expert-hints-raise-gpt4v-accuracy-plateau-difficulty.md) — a narrower finding that bears on this claim
- [Success rates on the three activities were above 80%, 70%, and 60% respectively, indicating progressively challenging tasks](phylogeny-activity-success-rates.md) — a narrower finding that bears on this claim
- [Simulated graduation rates decrease monotonically as curricular structural complexity increases](simulation-graduation-rates-decrease-with-structural-complexity.md) — a narrower finding that bears on this claim
- [AI performance shows no clear trend across degree levels despite increasing question complexity](no-clear-trend-ai-performance-exam-level.md) — reports the opposite
- [GPT-4 performance degrades on harder and cognitively more complex questions](gpt4-performance-degrades-on-harder-questions.md) — a narrower finding that bears on this claim
- [LLM grading bias relative to TAs varies with question difficulty: near-zero on trivial and easy questions, mildly stringent on medium, and more generous than TAs on hard questions](llm-grading-bias-varies-by-question-difficulty.md) — related
- [RAG provides greater benefits on difficult questions, with the largest gains on hard questions](rag-bigger-gains-hard-questions.md) — related
- On AppWorld, REPAIR's combination raises average goal completion from 9.28% to 16.28% over ACE (ADD), but challenge-split SGC stays below 3% for every variant — related
- [Medium-difficulty AI-generated questions showed the highest expert acceptance rate, with easy items accepted least often](medium-difficulty-questions-highest-acceptance-rate.md) — reports the opposite
- [Task complexity exhibits a nonlinear relationship with flow state: high-complexity tasks yield the highest flow scores while medium-complexity tasks show bottleneck effects](task-complexity-nonlinear-flow-relationship.md) — related
