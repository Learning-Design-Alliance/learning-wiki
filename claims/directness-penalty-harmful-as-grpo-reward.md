---
type: claim
title: "Using the directness penalty Rdir as a GRPO reward is counterproductive: it lowers SE by 0.200 and raises leakage by 10 percentage points relative to omitting it"
description: "Using the directness penalty Rdir as a GRPO reward is counterproductive: it lowers SE by 0.200 and raises leakage by 10 percentage points relative to omitting it"
id: directness-penalty-harmful-as-grpo-reward
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-12
evidence_strength: mixed
newest_evidence: 2026
sources:
  - id: xiaokun-wang-2026
    resource: "https://doi.org/10.48550/arxiv.2607.22996"
    title: "Xiaokun Wang, Siyu Song, Wentao Liu, Xiaodong Zou. (2026). Beyond Direct Answering: Aligning Educational LLMs as Socratic Guides via Heuristic Reinforcement Learning. arXiv preprint. https://arxiv.org/abs/2607.22996 [doi:10.48550/arxiv.2607.22996](https://doi.org/10.48550/arxiv.2607.22996)"
    author: Xiaokun Wang, Siyu Song, Wentao Liu, Xiaodong Zou
    q: 2
    i: "?"
    kind: causal
    rigour: 1
  - id: xiaokun-wang-2026-2
    resource: "https://arxiv.org/abs/2607.22996"
    title: "Xiaokun Wang, Siyu Song, Wentao Liu, Xiaodong Zou. (2026). Beyond Direct Answering: Aligning Educational LLMs as Socratic Guides via Heuristic Reinforcement Learning. arXiv preprint. https://arxiv.org/abs/2607.22996"
    author: Xiaokun Wang, Siyu Song, Wentao Liu, Xiaodong Zou
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# Using the directness penalty Rdir as a GRPO reward is counterproductive: it lowers SE by 0.200 and raises leakage by 10 percentage points relative to omitting it

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r1` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person
> **Design limits** · Xiaokun Wang 2026 (2): the intervention came bundled with another change (read from the study by two models, 2026-10-25)

## Subclaims
`q2 i?` Adding Rdir with γ=0.2 during GRPO reduces SE from 0.633 to 0.433 and raises leakage from 13.3% to 23.3% relative to γ=0. [→ Xiaokun Wang 2026](#xiaokun-wang-2026)
`q2 i?` Rdir helps as an inference-time constraint: the PE-GRPO reference achieves lower leakage (6.7%) via explicit term constraints. [→ Xiaokun Wang 2026 (2)](#xiaokun-wang-2026-2)

## Evidence

### Xiaokun Wang 2026

Xiaokun Wang, Siyu Song, Wentao Liu, Xiaodong Zou. (2026). Beyond Direct Answering: Aligning Educational LLMs as Socratic Guides via Heuristic Reinforcement Learning. arXiv preprint. https://arxiv.org/abs/2607.22996 [doi:10.48550/arxiv.2607.22996](https://doi.org/10.48550/arxiv.2607.22996)

`q2 · i?` · `causal · r1`

Reward-component ablation on the PT track (n=30) comparing PT-GRPO Full against PT-GRPO w/o Rdir. The article reports "Adding Rdir with γ=0.2reducesSE by 0.200 and raises leakage by 10 percentage points relative toγ=0."

> "Adding Rdir with γ=0.2reducesSE by 0.200 and raises leakage by 10 percentage points relative toγ=0."

### Xiaokun Wang 2026 (2)

Xiaokun Wang, Siyu Song, Wentao Liu, Xiaodong Zou. (2026). Beyond Direct Answering: Aligning Educational LLMs as Socratic Guides via Heuristic Reinforcement Learning. arXiv preprint. https://arxiv.org/abs/2607.22996

`q2 · i?` · `causal · r1`

Comparison against the prompt-engineering reference track on the same 30-question test set. The article reports "PE- GRPO achieves lower leakage (6.7%) via explicit term constraints" while remaining below the PT model on SE.

> "PE- GRPO achieves lower leakage (6.7%) via explicit term constraints, but cannot close theSEgap without parameter updates."

## Discussion


## Related Claims
- [Supervised fine-tuning followed by GRPO without a directness penalty raised a tutor model's Socratic scaffolding effectiveness with simulated students from 0.300 to 0.633 and cut keyword leakage from 30.0% to 13.3%](grpo-without-directness-raises-socratic-scaffolding-effectiveness.md) — related
- [A 7B tutor model fine-tuned with GRPO guided simulated students to the concept more often than a prompt-engineered larger model (0.633 vs 0.400), but leaked key terms more often (13.3% vs 6.7%)](grpo-parameter-training-beats-prompt-engineering-socratic.md) — related
- [The best GRPO variant also achieves the highest Conversation Depth (0.722), suggesting stronger scaffolding accompanies deeper semantic progression](grpo-without-directness-highest-conversation-depth.md) — related
- [In a benchmark with simulated learners, AI tutor agents on frontier models that answered nearly every help request were rated lowest on helpfulness, while agents that withheld some answers were rated highest](educlaw-bench-responsiveness-helpfulness-tradeoff.md) — related
