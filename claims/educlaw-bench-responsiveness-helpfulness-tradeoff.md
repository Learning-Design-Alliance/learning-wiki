---
type: claim
title: "In a benchmark with simulated learners, AI tutor agents on frontier models that answered nearly every help request were rated lowest on helpfulness, while agents that withheld some answers were rated highest"
description: "In a benchmark with simulated learners, AI tutor agents on frontier models that answered nearly every help request were rated lowest on helpfulness, while agents that withheld some answers were rated highest"
id: educlaw-bench-responsiveness-helpfulness-tradeoff
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: lee-2026
    resource: "https://doi.org/10.48550/arxiv.2608.03206"
    title: "Lee, U.; Lee, S.; Jeong, Y.; Lee, E.; Shin, M.; Kwon, H. (2026). EduClaw-Bench: A Long-Horizon Benchmark for Pedagogical LLM Agents with Simulated Learners. https://arxiv.org/abs/2608.03206 [doi:10.48550/arxiv.2608.03206](https://doi.org/10.48550/arxiv.2608.03206)"
    author: Lee, U.; Lee, S.; Jeong, Y.; Lee, E.; Shin, M.; Kwon, H.
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# In a benchmark with simulated learners, AI tutor agents on frontier models that answered nearly every help request were rated lowest on helpfulness, while agents that withheld some answers were rated highest

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` On the frontier tiers, the always-answer adapters (picoclaw, deeptutor, ironclaw) score lowest on Helpfulness (3.8–4.6) while the withholding adapters (openclaw, zeroclaw) score highest (5.6–6.1), with direct leakage staying negligible (0.05% hand-over). [→ Lee 2026](#lee-2026)

## Evidence

### Lee 2026

Lee, U.; Lee, S.; Jeong, Y.; Lee, E.; Shin, M.; Kwon, H. (2026). EduClaw-Bench: A Long-Horizon Benchmark for Pedagogical LLM Agents with Simulated Learners. https://arxiv.org/abs/2608.03206 [doi:10.48550/arxiv.2608.03206](https://doi.org/10.48550/arxiv.2608.03206)

`q2 · i?` · `design · r2`

Benchmark results on frontier tiers showing the inverse relationship between responsiveness (fraction of help-requests answered) and helpfulness (29-item LearnLM rubric). Always-answer adapters reach 99-100% responsiveness and score 3.76-4.58 on helpfulness, against 5.63-6.11 for the withholding adapters, which still answer about 90% of requests. Learners were simulated and helpfulness was scored by a panel of LLM judges.

> "Responsiveness spans25–100%and runs inversely to Helpfulness on the frontier tiers, where the always-answer adapters (picoclaw, deeptutor, ironclaw) scorelowestonHelp(3.8–4.6)andthewithholdingadapters (openclaw,zeroclaw)highest(5.6–6.1),whiledirectleakage staysnegligible(0.05%hand-over)."

## Discussion


## Related Claims
- [LoRA RFT with a helpfulness-weighted composite reward can collapse an adapter's pedagogy mid-training while responsiveness stays intact](educlaw-bench-rft-helpfulness-collapse.md) — related
- [Using the directness penalty Rdir as a GRPO reward is counterproductive: it lowers SE by 0.200 and raises leakage by 10 percentage points relative to omitting it](directness-penalty-harmful-as-grpo-reward.md) — related
- [Increasing the reward weight λ raises predicted student correctness while generally lowering rubric score, with the tradeoff saturating between λ = 0.75 and 1.0](lambda-tradeoff-student-outcome-versus-pedagogy.md) — related
- [Optimizing immediate task success trades off against pedagogical support: pushing solve rate raises answer leakage](solve-rate-pedagogy-tradeoff-answer-leakage.md) — related
