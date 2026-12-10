---
type: claim
title: A single-parameter time-cutoff model treating actions longer than 80 seconds as off-task fits observed off-task frequencies with a correlation of 0.47.
description: A single-parameter time-cutoff model treating actions longer than 80 seconds as off-task fits observed off-task frequencies with a correlation of 0.47.
id: time-cutoff-offtask-model-fits-observations
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: weak
newest_evidence: 2007
recheck_by: 2010
sources:
  - id: baker-2007
    resource: "https://doi.org/10.1145/1240624.1240785"
    title: "Ryan S.J.d. Baker. (2007). Modeling and Understanding Students' Off-Task Behavior in Intelligent Tutoring Systems. CHI 2007, San Jose, California, USA. https://doi.org/10.1145/1240624.1240785"
    author: Ryan S.J.d. Baker
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# A single-parameter time-cutoff model treating actions longer than 80 seconds as off-task fits observed off-task frequencies with a correlation of 0.47.

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2007 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2010**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` A time-only single-parameter model using an 80-second cutoff fit the observational data with correlation 0.47. [→ Baker 2007](#baker-2007)

## Evidence

### Baker 2007

Ryan S.J.d. Baker. (2007). Modeling and Understanding Students' Off-Task Behavior in Intelligent Tutoring Systems. CHI 2007, San Jose, California, USA. https://doi.org/10.1145/1240624.1240785

`q2 · i?` · `associational · r2`

Time-only modeling of the observational data from the studies: a single-parameter model treating actions longer than a cutoff as off-task fit the observed off-task frequencies, "achieving a correlation of 0.47" between predicted and observed off-task frequency.

> "it fits well to the data, achieving a correlation of 0.47 (between the model's predictions of each student's off-task frequency and the frequency found in the original observations)."

## Discussion


## Related Claims
- [A machine-learned log-file detector identifies each student's prevalence of off-task behavior in Cognitive Tutor mathematics classrooms more accurately than a time-cutoff model.](log-file-offtask-detector-beats-time-cutoff.md) — related
- [Within the tutor, off-task behavior manifests as co-occurrence of very slow and very fast actions rather than slow actions alone, and the model's first parameter alone already beats a time cutoff.](offtask-fast-slow-action-cooccurrence.md) — related
