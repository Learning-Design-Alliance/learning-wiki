---
type: claim
title: "In a simulation, starting with a student model that already matched the simulated student's learning styles gave fewer learning problems and higher average performance"
description: "In a simulation, starting with a student model that already matched the simulated student's learning styles gave fewer learning problems and higher average performance"
id: consistent-model-improves-performance
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-28
evidence_strength: moderate
newest_evidence: 2015
sources:
  - id: fabiano-dorça-2015
    resource: "https://doi.org/10.1007/s40593-015-0037-0"
    title: "Fabiano Dorça. (2015). Implementation and use of Simulated Students for Test and Validation of new Adaptive Educational Systems: a Practical Insight. Int J Artif Intell Educ. https://doi.org/10.1007/s40593-015-0037-0"
    author: Fabiano Dorça
    q: 1
    i: "?"
    kind: design
    rigour: 2
---

# In a simulation, starting with a student model that already matched the simulated student's learning styles gave fewer learning problems and higher average performance

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q1`
> **Currency** · newest study 2015 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q1 i?` In a simulation where the student model already matched the simulated student's learning styles, fewer learning problems and greater average performance occurred than in earlier runs, so fewer iterations were needed to finish the course. The simulated student was programmed to perform worse when its learning styles were unmet. [→ Fabiano Dorça 2015](#fabiano-dorca-2015)

## Evidence

### Fabiano Dorça 2015

Fabiano Dorça. (2015). Implementation and use of Simulated Students for Test and Validation of new Adaptive Educational Systems: a Practical Insight. Int J Artif Intell Educ. https://doi.org/10.1007/s40593-015-0037-0

`q1 · i?` · `design · r2`

Simulation experiment (strategy 3) initialized with LSp values consistent with the simulated student's actual learning styles, testing whether the model stays consistent. No real students took part, and the performance formula itself lowers scores when learning-style preferences are unmet, so the result reflects that assumption. Figures 6–8 show LSp remained consistent and performance graphs show "a lesser number of poor performances appeared in the figure."

> "It is possible to notice that in this experiment we had less learning problems and greater average performance than in previous experiments. Consequently, a lesser number of iterations was necessary in order to finish the course."

## Discussion


## Related Claims
- [Cold-start initialization converges faster than starting from an inconsistent student model](cold-start-faster-than-inconsistent-model.md) — a narrower finding that bears on this claim
- [Reinforcing learning styles absent from the selected combination on poor performance (strategy 3) yields the most consistent probabilistic learning-style model](strategy3-best-lsp-consistency.md) — related
