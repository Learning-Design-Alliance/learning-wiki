---
type: claim
title: "In a benchmark with simulated learners, almost no combination of model and agent harness sustained tutoring gains over 30 virtual days, as accuracy plateaued within 5–10 days"
description: "In a benchmark with simulated learners, almost no combination of model and agent harness sustained tutoring gains over 30 virtual days, as accuracy plateaued within 5–10 days"
id: educlaw-bench-plateau-within-days
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-10-20
recheck_by: 2029
sources:
  - id: lee-2026
    resource: "https://doi.org/10.48550/arxiv.2608.03206"
    title: "Lee, U.; Lee, S.; Jeong, Y.; Lee, E.; Shin, M.; Kwon, H. (2026). EduClaw-Bench: A Long-Horizon Benchmark for Pedagogical LLM Agents with Simulated Learners. https://arxiv.org/abs/2608.03206 [doi:10.48550/arxiv.2608.03206](https://doi.org/10.48550/arxiv.2608.03206)"
    author: Lee, U.; Lee, S.; Jeong, Y.; Lee, E.; Shin, M.; Kwon, H.
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: lee-2026-2
    resource: "https://doi.org/10.48550/arxiv.2608.03206"
    title: "Lee, U.; Lee, S.; Jeong, Y.; Lee, E.; Shin, M.; Kwon, H. (2026). EduClaw-Bench: A Long-Horizon Benchmark for Pedagogical LLM Agents with Simulated Learners. https://arxiv.org/abs/2608.03206. [doi:10.48550/arxiv.2608.03206](https://doi.org/10.48550/arxiv.2608.03206)"
    author: Lee, U.; Lee, S.; Jeong, Y.; Lee, E.; Shin, M.; Kwon, H.
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# In a benchmark with simulated learners, almost no combination of model and agent harness sustained tutoring gains over 30 virtual days, as accuracy plateaued within 5–10 days

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2026 · checked against its sources 2026-10-20 (automated, 2 of 2 entries) · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Every agent plateaus in per-day student accuracy within 5–10 virtual days far below the ideal-learning reference, so almost no combination converts the full 30 days into sustained gain. [→ Lee 2026](#lee-2026)
`q2 i?` 53.3% of runs produce no learning gain (∆Solve ≤ 0) and 48.5% show no curriculum structure (Gagné below 1.5). [→ Lee 2026 (2)](#lee-2026-2)

## Evidence

### Lee 2026

Lee, U.; Lee, S.; Jeong, Y.; Lee, E.; Shin, M.; Kwon, H. (2026). EduClaw-Bench: A Long-Horizon Benchmark for Pedagogical LLM Agents with Simulated Learners. https://arxiv.org/abs/2608.03206 [doi:10.48550/arxiv.2608.03206](https://doi.org/10.48550/arxiv.2608.03206)

`q2 · i?` · `design · r2`

Per-day student accuracy trajectories over 30 virtual days on the Codex tier with three representative adapters. Every adapter plateaus by day 5–10, with openclaw moving only from 0.28 to 0.29.

> "Overthefullhorizonthe leftpanelofFigure2showseveryagentplateauswithin5–10 days far below steady learning (openclaw0.28→0.29)."

### Lee 2026 (2)

Lee, U.; Lee, S.; Jeong, Y.; Lee, E.; Shin, M.; Kwon, H. (2026). EduClaw-Bench: A Long-Horizon Benchmark for Pedagogical LLM Agents with Simulated Learners. https://arxiv.org/abs/2608.03206. [doi:10.48550/arxiv.2608.03206](https://doi.org/10.48550/arxiv.2608.03206)

`q2 · i?` · `design · r2`

Analysis of four pedagogical failure modes across benchmark runs with simulated learners. "thedominantfailuresarestructural" with no-curriculum affecting 48.5% and no-learning-gain affecting 53.3% of runs. metaclaw is the only adapter to mostly escape the no-curriculum mode (10% of runs).

> "butthedominantfailuresarestructural, with48.5%of runs showing no curriculum (Gagné below 1.5) and53.3%producing no learning gain (∆Solve≤0)"

## Discussion


## Related Claims
- [Tutoring quality belongs to the base model and agent harness together rather than either alone, as adapter rankings reorder across tiers](educlaw-bench-model-harness-interaction.md) — related
- [The simulated learner tracks a real-student KT model with calibration error 0.049, and the helpfulness rubric transfers to real classroom transcripts](educlaw-bench-simulator-calibration.md) — related
- [Learning paths used for SRL improved accuracy and performance without increasing effort, and tutoring-system benefits required sustained practice](learning-paths-srl-accuracy-without-effort.md) — related
- [Relearning dynamics depend on unlearning strength: agents with 10% unlearning recover within early interaction rounds, while 30% and 50% agents show prolonged low-accuracy plateaus and delayed improvement](unlearning-ratio-moderates-relearning-trajectory.md) — related
- [LoRA RFT with a helpfulness-weighted composite reward can collapse an adapter's pedagogy mid-training while responsiveness stays intact](educlaw-bench-rft-helpfulness-collapse.md) — related
- [LLM tutors can improve learning, but gains depend conditionally on pedagogical structure, engagement, comparison, and measurement horizon](conditional-yes-llm-tutors-improve-learning.md) — related
