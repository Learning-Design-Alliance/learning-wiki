---
type: claim
title: Reinforcing learning styles absent from the selected combination on poor performance (strategy 3) yields the most consistent probabilistic learning-style model
description: Reinforcing learning styles absent from the selected combination on poor performance (strategy 3) yields the most consistent probabilistic learning-style model
id: strategy3-best-lsp-consistency
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-28
evidence_strength: moderate
newest_evidence: 2015
recheck_by: 2018
sources:
  - id: fabiano-dorça-2015
    resource: "https://doi.org/10.1007/s40593-015-0037-0"
    title: "Fabiano Dorça. (2015). Implementation and use of Simulated Students for Test and Validation of new Adaptive Educational Systems: a Practical Insight. Int J Artif Intell Educ. https://doi.org/10.1007/s40593-015-0037-0"
    author: Fabiano Dorça
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# Reinforcing learning styles absent from the selected combination on poor performance (strategy 3) yields the most consistent probabilistic learning-style model

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2`
> **Currency** · newest study 2015 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2018**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In simulation experiments with a fully inconsistent initial student model, strategy 3 produced more consistent final LSp values and fewer learning problems (average 24) than strategy 2 (average 26) and strategy 1 (average 197.5). [→ Fabiano Dorça 2015](#fabiano-dorca-2015)

## Evidence

### Fabiano Dorça 2015

Fabiano Dorça. (2015). Implementation and use of Simulated Students for Test and Validation of new Adaptive Educational Systems: a Practical Insight. Int J Artif Intell Educ. https://doi.org/10.1007/s40593-015-0037-0

`q2 · i?` · `causal · r1`

Simulation experiments (10 executions each) comparing three reinforcement strategies for updating probabilistic learning styles, with an initially inconsistent student model. The article reports "a reduction in the number of learning problems" under strategy 3 relative to strategy 2, and strategy 2 in turn improved on strategy 1 (average 197.5 learning problems per execution).

> "We can notice a better level of consistency in these results, when comparing them with results obtained through strategy 02 (Table6). It shows a reduction in the number of learning problems, consequently reducing the number of iterations"

## Discussion


## Related Claims
- [Cold-start initialization converges faster than starting from an inconsistent student model](cold-start-faster-than-inconsistent-model.md) — related
- [In a simulation, starting with a student model that already matched the simulated student's learning styles gave fewer learning problems and higher average performance](consistent-model-improves-performance.md) — related
- [Strong unmet learning-style preferences produce stronger negative effects on performance than moderate or weak unmet preferences](strong-preferences-stronger-mismatch-effects.md) — related
