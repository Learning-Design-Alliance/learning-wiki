---
type: claim
title: Prerequisite gating in the adaptive policy reduced simulated curriculum coverage to 6.3 of eight concepts per learner versus 8.0 under the fixed sequence, prompting a coverage-floor design change
description: Prerequisite gating in the adaptive policy reduced simulated curriculum coverage to 6.3 of eight concepts per learner versus 8.0 under the fixed sequence, prompting a coverage-floor design change
id: aimas8-prerequisite-gating-reduced-coverage
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-01
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: ayasrah-2026
    resource: "https://doi.org/10.3390/educsci16111942"
    title: "Ayasrah, K.; Hasan, R.; Alasem, R. (2026). Effectiveness of an AI-Based Adaptive Assessment System for Conceptual Mastery in Grade 8 Mathematics: Protocol for a Cluster-Randomised Trial with Simulation-Based Design Checks. Educ. Sci. 16(11), 1942. https://doi.org/10.3390/educsci16111942"
    author: Ayasrah, K.; Hasan, R.; Alasem, R.
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Prerequisite gating in the adaptive policy reduced simulated curriculum coverage to 6.3 of eight concepts per learner versus 8.0 under the fixed sequence, prompting a coverage-floor design change

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` In the simulation, prerequisite gating reduced mean coverage to 6.3 of the eight concepts per learner compared with 8.0 under the fixed sequence, and the coverage floor was added to the selection policy in response. [→ Ayasrah 2026](#ayasrah-2026)

## Evidence

### Ayasrah 2026

Ayasrah, K.; Hasan, R.; Alasem, R. (2026). Effectiveness of an AI-Based Adaptive Assessment System for Conceptual Mastery in Grade 8 Mathematics: Protocol for a Cluster-Randomised Trial with Simulation-Based Design Checks. Educ. Sci. 16(11), 1942. https://doi.org/10.3390/educsci16111942

`q2 · i?` · `design · r2`

Simulation check of the learner model and selection policy (Section 7.2) on 300 simulated learners per policy. The article reports that "Prerequisite gating reduced mean coverage to 6.3 of the eight concepts per learner, compared with 8.0 under the fixed sequence", and this result led to adding the coverage floor guaranteeing at least two items per session on the concept taught in class.

> "Prerequisite gating reduced mean coverage to 6.3 of the eight concepts per learner, compared with 8.0 under the fixed sequence."

## Discussion


## Related Claims
- [In simulation, the adaptive selection policy did not classify mastery more accurately than a fixed sequence of the same length (0.836 under both policies)](aimas8-adaptive-no-measurement-advantage-simulation.md) — related
- [An analytical chapter identifies reward hacking, engagement optimization over learning, and scaffolding dependency as risks of RL policies with poorly specified rewards](rl-reward-misalignment-failure-modes.md) — related
- [In a simulation with artificial learners, a tutoring agent constrained by prerequisite enforcement and a minimum cognitive-demand floor showed less reward hacking than an unconstrained multi-objective agent (RHSI 0.102 against 0.317)](constrained-architecture-reduces-rhsi.md) — related
- [A twenty-thousand-draw simulation found about one student in nine would receive a quiz with no calculation, prompting a minimum of two numeric items in the quiz draw](depthstem-quiz-draw-numeric-minimum.md) — related
