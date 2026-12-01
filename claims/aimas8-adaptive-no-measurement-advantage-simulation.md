---
type: claim
title: In simulation, the adaptive selection policy did not classify mastery more accurately than a fixed sequence of the same length (0.836 under both policies)
description: In simulation, the adaptive selection policy did not classify mastery more accurately than a fixed sequence of the same length (0.836 under both policies)
id: aimas8-adaptive-no-measurement-advantage-simulation
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-01
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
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

# In simulation, the adaptive selection policy did not classify mastery more accurately than a fixed sequence of the same length (0.836 under both policies)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On 300 simulated learners per policy, mastery-classification accuracy was identical under the adaptive and fixed policies (0.836), and the adaptive policy's next-response predictions were less well calibrated (expected calibration error 0.045 vs. 0.006). [→ Ayasrah 2026](#ayasrah-2026)

## Evidence

### Ayasrah 2026

Ayasrah, K.; Hasan, R.; Alasem, R. (2026). Effectiveness of an AI-Based Adaptive Assessment System for Conceptual Mastery in Grade 8 Mathematics: Protocol for a Cluster-Randomised Trial with Simulation-Based Design Checks. Educ. Sci. 16(11), 1942. https://doi.org/10.3390/educsci16111942

`q2 · i?` · `design · r2`

Simulation check of the learner model and selection policy (Section 7.2): the reference implementation of Equations (1)-(8) run on 300 simulated learners per policy, each completing six sessions of 15 items from a 384-item bank. The article reports "Mastery-classification accuracy relative to the simulated mastery status was identical under both policies (0.836)" and notes insufficient-evidence classifications for more than half of concept estimates.

> "Mastery-classification accuracy relative to the simulated mastery status was identical under both policies (0.836). Among classifications for which the model returned a decision, accuracy was 0.96 under both policies; however, the model returned an insufficient-evidence classification for more than half of the concept estimates at this item budget."

## Discussion


## Related Claims
- [Adaptive testing yields better measurement precision than a fixed-form test of the same length](adaptive-testing-beats-fixed-form-precision-same-length.md) — reports the opposite
- [Prerequisite gating in the adaptive policy reduced simulated curriculum coverage to 6.3 of eight concepts per learner versus 8.0 under the fixed sequence, prompting a coverage-floor design change](aimas8-prerequisite-gating-reduced-coverage.md) — related
