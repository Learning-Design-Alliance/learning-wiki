---
type: claim
title: "An e-learning interface adapted by Q-learning was reported with faster confusion recovery (18.5 vs. 38.4 s), higher quiz scores (84.6% vs. 61.2%) and higher usability ratings (SUS 89.2 vs. 58.4) than a static interface, without a stated assignment procedure or statistical test"
description: "An e-learning interface adapted by Q-learning was reported with faster confusion recovery (18.5 vs. 38.4 s), higher quiz scores (84.6% vs. 61.2%) and higher usability ratings (SUS 89.2 vs. 58.4) than a static interface, without a stated assignment procedure or statistical test"
id: q-learning-ui-adaptation-recovery-quiz-sus
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-12-23
sources:
  - id: vemula-2026
    resource: "https://doi.org/10.22214/ijraset.2026.86367"
    title: "Vemula, S., & Kummar S, P. (2026). Adaptive User Interface Design Using Eye-Tracking and Emotion Recognition for Personalized E-Learning Systems. International Journal for Research in Applied Science & Engineering Technology (IJRASET). https://doi.org/10.22214/ijraset.2026.86367"
    author: "Vemula, S., & Kummar S, P."
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# An e-learning interface adapted by Q-learning was reported with faster confusion recovery (18.5 vs. 38.4 s), higher quiz scores (84.6% vs. 61.2%) and higher usability ratings (SUS 89.2 vs. 58.4) than a static interface, without a stated assignment procedure or statistical test

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2`
> **Currency** · newest study 2026 · checked against its sources 2026-12-23 (automated, 1 of 1 entry) · not reviewed by a person

## Subclaims
`q2 i?` Under the Contextual Tabular Q-Learning policy, mean confusion recovery time was 51.8% shorter than under a fixed non-adaptive UI policy (18.5s vs. 38.4s), post-module quiz scores were higher (84.6% vs. 61.2%) and SUS satisfaction was higher (89.2 vs. 58.4); no statistical test is reported. [→ Vemula 2026](#vemula-2026)

## Evidence

### Vemula 2026

Vemula, S., & Kummar S, P. (2026). Adaptive User Interface Design Using Eye-Tracking and Emotion Recognition for Personalized E-Learning Systems. International Journal for Research in Applied Science & Engineering Technology (IJRASET). https://doi.org/10.22214/ijraset.2026.86367

`q2 · i?` · `causal · r1`

Closed-loop telemetry and pedagogical impact analysis in Section V.C (Table IV), comparing four UI adaptation policies including a random UI mutation policy and a fixed heuristic rule engine (24.7s recovery, 76.8% quiz). The article reports the Q-Learning policy converged in 12-15 learning episodes with a +16.95 cumulative reward. It does not say how the 25 students were allocated to the four policies, and prints no standard deviations or significance tests.

> "It reduced confusion recovery times by 51.8% (to 18.5s), increased post-module quiz scores by 23.4 percentage points (to 84.6%) and improved SUS user satisfaction measure from 58.4 to 89.2."

## Discussion
Problems in the article itself, found on checking this page against it: Table III's false alarms per hour (3.8 to 14.2) are said to come from an 1,800-frame, 3-minute test set, in which 3.8 per hour is about 0.2 of an event, so these rates cannot have been measured on that set; no variances or tests are printed anywhere.

## Related Claims
- [SUS scores for the telesonography GUI were slightly higher for the static prototype than the functional implementation, with no significant difference between phases](telesonography-sus-slight-decrease-nonsignificant.md) — related
- [Learner acceptance of AI simulations is generally high, with System Usability Scale scores of 61.6 to 78.56 and 72%-93% willingness to recommend](ai-simulation-high-learner-acceptance.md) — related
- [The system receives a good average usability rating (SUS 69.7, grade B) but with wide individual variation, which the authors take to suggest UI consistency issues](photon-fusion-sus-good-but-variable-usability.md) — related
