---
type: claim
title: "Centaur best reproduces fine-grained human choice trajectories (r ≈ 0.90–0.95) and, unlike the Bayesian model, predicts that a hint can harm performance"
description: "Centaur best reproduces fine-grained human choice trajectories (r ≈ 0.90–0.95) and, unlike the Bayesian model, predicts that a hint can harm performance"
id: centaur-reproduces-choice-trajectories-and-human-errors
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: ellen-su-2026
    resource: "https://arxiv.org/abs/2612.17475"
    title: "Ellen Su, Divya Srinivasan, Mark K. Ho, Todd M. Gureckis. (2026). Language Reshapes Experiential Learning in Humans and Machines. Preprint. https://arxiv.org/abs/2612.17475"
    author: Ellen Su, Divya Srinivasan, Mark K. Ho, Todd M. Gureckis
    q: 2
    i: "?"
    kind: causal
    rigour: 2
  - id: ellen-su-2026-2
    resource: "https://arxiv.org/abs/2612.17475"
    title: "Ellen Su, Divya Srinivasan, Mark K. Ho, Todd M. Gureckis. (2026). Language Reshapes Experiential Learning in Humans and Machines. Preprint. https://arxiv.org/abs/2612.17475"
    author: Ellen Su, Divya Srinivasan, Mark K. Ho, Todd M. Gureckis
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Centaur best reproduces fine-grained human choice trajectories (r ≈ 0.90–0.95) and, unlike the Bayesian model, predicts that a hint can harm performance

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Centaur strongly reproduced human choice-trajectory patterns across switch rate, choice entropy, and exploitation onset (r ≈ 0.90–0.95, p < .001, n = 48 conditions), exceeding the Bayesian model's r ≈ 0.76–0.85, and achieved the highest held-out likelihood (−1.25 nats/trial vs −1.30 for the Bayesian model). [→ Ellen Su 2026](#ellen-su-2026)
`q2 i?` Centaur was the only model to predict the interference effect where a hint harmed human performance, and largely reproduced the human decline in hint benefit at later onsets, whereas the Bayesian model neither predicted harm at any onset nor captured the changing weighting of language. [→ Ellen Su 2026 (2)](#ellen-su-2026-2)

## Evidence

### Ellen Su 2026

Ellen Su, Divya Srinivasan, Mark K. Ho, Todd M. Gureckis. (2026). Language Reshapes Experiential Learning in Humans and Machines. Preprint. https://arxiv.org/abs/2612.17475

`q2 · i?` · `causal · r2`

Model-simulation comparison on IBT conditions (Study 1), correlating 48 condition-level means per learner against human means for switch rate, choice entropy, and exploitation onset. The article notes IBT is absent from the fine-tuning corpus and the metrics were never optimized during training.

> "Figure 6 shows that Centaur strongly reproduced human behavioral patterns across all three metrics (r ≈ 0.90–0.95, p < .001)."

### Ellen Su 2026 (2)

Ellen Su, Divya Srinivasan, Mark K. Ho, Todd M. Gureckis. (2026). Language Reshapes Experiential Learning in Humans and Machines. Preprint. https://arxiv.org/abs/2612.17475

`q2 · i?` · `causal · r2`

Forward-simulated model comparison against human hint effects (Study 1 and Study 2 timing conditions). The article states the Bayesian model "only benefits from hints" and "neither predicts harm at any onset nor captures how people change their weighting of language as experience accrues."

> "In cases where the hints harmed human performance, such as “The points you get on the first pick of a button are the most representative of the button value” in the patch foraging task, Centaur is also the only model to predict this interference effect."

## Discussion


## Related Claims
- [The normative Bayesian model and Centaur agree on which hints help (r = 0.85) but split evenly on the eight hints where their predictions reliably differ, supporting their complementary use](bayesian-centaur-complementary-model-comparison.md) — related
- [Cognitive architectures reproduce fine-grained educational phenomena beyond final accuracy, including reaction time distributions and qualitative error patterns](cognitive-architectures-reproduce-fine-grained-phenomena.md) — a broader claim this one bears on
- [The effect of a hint depends on how much experience preceded it: two value hints helped only when given at the start, and one misleading hint did reliable harm only at the start](hint-timing-modulates-effect-study-2.md) — related
- Participants learn reward structures through experience alone across all eight IBT task types, with regret decreasing significantly over trials in every task — related
- [Strictly true, ostensibly helpful hints can significantly worsen learning, as when a patch foraging hint about first picks reliably increased regret](true-hints-can-harm-experiential-learning.md) — related
- [Value hints identifying the best arm produce the largest learning benefits, greatest in the time delayed task, and a hint's benefit depends on the task structure under fixed language](value-hints-largest-effects-task-dependent.md) — related
