---
type: claim
title: "A 7B tutor model fine-tuned with GRPO guided simulated students to the concept more often than a prompt-engineered larger model (0.633 vs 0.400), but leaked key terms more often (13.3% vs 6.7%)"
description: "A 7B tutor model fine-tuned with GRPO guided simulated students to the concept more often than a prompt-engineered larger model (0.633 vs 0.400), but leaked key terms more often (13.3% vs 6.7%)"
id: grpo-parameter-training-beats-prompt-engineering-socratic
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-12
evidence_strength: moderate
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
---

# A 7B tutor model fine-tuned with GRPO guided simulated students to the concept more often than a prompt-engineered larger model (0.633 vs 0.400), but leaked key terms more often (13.3% vs 6.7%)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person
> **Design limits** · Xiaokun Wang 2026: the intervention came bundled with another change (read from the study by two models, 2026-10-25)

## Subclaims
`q2 i?` PT-GRPO w/o Rdir outperforms the PE-GRPO prompt-engineering reference in scaffolding effectiveness (SE, 0.633 vs 0.400) and in the leakage-adjusted score J (0.567 vs 0.367), though the prompted system leaked key terms less often (6.7% vs 13.3%). [→ Xiaokun Wang 2026](#xiaokun-wang-2026)

## Evidence

### Xiaokun Wang 2026

Xiaokun Wang, Siyu Song, Wentao Liu, Xiaodong Zou. (2026). Beyond Direct Answering: Aligning Educational LLMs as Socratic Guides via Heuristic Reinforcement Learning. arXiv preprint. https://arxiv.org/abs/2607.22996 [doi:10.48550/arxiv.2607.22996](https://doi.org/10.48550/arxiv.2607.22996)

`q2 · i?` · `causal · r1`

Comparison of the parameter-training track against the prompt-engineering reference track on the 30-question test set, in four-turn dialogues with a student simulated by a language model. The two systems used different base models, and the authors call the prompted one a reference, not a direct competitor. The article reports "PT-GRPO w/oRdir outperforms PE-GRPO inSE(0 .633vs.0 .400) andJ (0.567vs.0 .367)".

> "PT-GRPO w/oRdir outperforms PE-GRPO inSE(0 .633vs.0 .400) andJ (0.567vs.0 .367), while using a 7B backbone rather than an API model."

## Discussion


## Related Claims
- [Using the directness penalty Rdir as a GRPO reward is counterproductive: it lowers SE by 0.200 and raises leakage by 10 percentage points relative to omitting it](directness-penalty-harmful-as-grpo-reward.md) — related
- [Supervised fine-tuning followed by GRPO without a directness penalty raised a tutor model's Socratic scaffolding effectiveness with simulated students from 0.300 to 0.633 and cut keyword leakage from 30.0% to 13.3%](grpo-without-directness-raises-socratic-scaffolding-effectiveness.md) — related
- [The best GRPO variant also achieves the highest Conversation Depth (0.722), suggesting stronger scaffolding accompanies deeper semantic progression](grpo-without-directness-highest-conversation-depth.md) — related
- [Model scale alone does not induce Socratic behavior: unaligned Qwen-72B achieves 0% scaffolding effectiveness and 96.7% keyword leakage](scale-alone-does-not-induce-socratic-behavior.md) — related
