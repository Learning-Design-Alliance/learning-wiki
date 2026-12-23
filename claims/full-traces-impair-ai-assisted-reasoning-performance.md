---
type: claim
title: "In AI-assisted LSAT reasoning, participants shown full reasoning traces from an open-weight model scored lower than participants shown only answers or summary traces from GPT-5"
description: "In AI-assisted LSAT reasoning, participants shown full reasoning traces from an open-weight model scored lower than participants shown only answers or summary traces from GPT-5"
id: full-traces-impair-ai-assisted-reasoning-performance
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: fernandes-2026
    resource: "https://doi.org/10.48550/arxiv.2605.25856"
    title: "Fernandes, D., Buschek, D., Tankelevitch, L., Kosch, T., & Welsch, R. (2026). Explaining Too Much? Understanding How Large Language Model Reasoning Traces Influence Performance and Metacognition. https://arxiv.org/abs/2605.25856 [doi:10.48550/arxiv.2605.25856](https://doi.org/10.48550/arxiv.2605.25856)"
    author: "Fernandes, D., Buschek, D., Tankelevitch, L., Kosch, T., & Welsch, R."
    q: 3
    i: 2
    kind: causal
    rigour: 2
  - id: fernandes-2026-2
    resource: "https://doi.org/10.48550/arxiv.2605.25856"
    title: "Fernandes, D., Buschek, D., Tankelevitch, L., Kosch, T., & Welsch, R. (2026). Explaining Too Much? Understanding How Large Language Model Reasoning Traces Influence Performance and Metacognition. https://arxiv.org/abs/2605.25856. [doi:10.48550/arxiv.2605.25856](https://doi.org/10.48550/arxiv.2605.25856)"
    author: "Fernandes, D., Buschek, D., Tankelevitch, L., Kosch, T., & Welsch, R."
    q: 3
    i: 2
    kind: causal
    rigour: 3
---

# In AI-assisted LSAT reasoning, participants shown full reasoning traces from an open-weight model scored lower than participants shown only answers or summary traces from GPT-5

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2`–`r3` · `q3` · `i2` medium
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person
> **Design limits** · Fernandes 2026: the intervention came bundled with another change (read from the study by two models, 2026-10-25)

## Subclaims
`q3 i2` Participants solving ten LSAT-style problems scored significantly worse in the Full-trace condition, which used an open-weight verbose-trace model, than in the Answer-only condition (d = -0.54) and the Summary-trace condition (d = -0.50), which both used GPT-5. [→ Fernandes 2026](#fernandes-2026)

## Evidence

### Fernandes 2026

Fernandes, D., Buschek, D., Tankelevitch, L., Kosch, T., & Welsch, R. (2026). Explaining Too Much? Understanding How Large Language Model Reasoning Traces Influence Performance and Metacognition. https://arxiv.org/abs/2605.25856 [doi:10.48550/arxiv.2605.25856](https://doi.org/10.48550/arxiv.2605.25856)

`q3 · i2` · `causal · r2`

Preregistered between-subjects experiment (N = 556) with three trace-format conditions. The omnibus ANOVA on achieved performance was significant with η² = .054; means were 6.18 (Answer-only), 5.46 (Full-trace), 6.13 (Summary-trace) of ten items.

> "Achieved performance differed significantly across conditions (see Table 1 and Figure 4), 𝐹( 2, 556)= 15.10,𝑝<. 001,𝜂2 =. 052."

### Fernandes 2026 (2)

Fernandes, D., Buschek, D., Tankelevitch, L., Kosch, T., & Welsch, R. (2026). Explaining Too Much? Understanding How Large Language Model Reasoning Traces Influence Performance and Metacognition. https://arxiv.org/abs/2605.25856. [doi:10.48550/arxiv.2605.25856](https://doi.org/10.48550/arxiv.2605.25856)

`q3 · i2` · `causal · r3`

Pairwise comparisons from the same experiment show the Full-trace condition performed significantly worse than both named alternatives, with d = -0.54 versus Answer-only and d = -0.50 versus Summary-trace.

> "Full-traceparticipants performed significantly worse thanAnswer-only( 𝑡( 368)=− 5.15,𝑝<. 001,𝑑=− 0.54) andSummary-trace( 𝑡( 370)=− 4.64,𝑝<. 001,𝑑=− 0.48)."

## Discussion


## Related Claims
- [Reasoning-trace exposure raised trust and hedonic appeal without performance benefits, shifting subjective appraisal of the interaction](trace-exposure-raises-trust-and-hedonic-appeal.md) — related
- [Participants substantially overestimated their performance in all trace conditions, with the largest overestimation under full traces](overestimation-largest-under-full-traces.md) — related
- [Full reasoning traces worsened calibration bias and Brier scores relative to both other conditions](full-traces-worsen-calibration-and-brier-scores.md) — related
- [No trace format supported calibrated self-evaluation: perceived-achieved correlations were low and non-significant in all conditions](no-trace-format-supported-calibrated-self-evaluation.md) — related
- [Summary traces preserved task performance at the answer-only baseline while elevating subjective appraisal](summary-traces-preserve-performance-baseline.md) — related
- [Hedonic appeal, not trust, carries the indirect path from trace exposure to performance overestimation, consistent with a processing-fluency account](hedonic-appeal-mediates-overestimation.md) — related
