---
type: claim
title: The machine-learned off-task detector distinguishes off-task behavior from on-task conversation better than a time-cutoff model, though imperfectly.
description: The machine-learned off-task detector distinguishes off-task behavior from on-task conversation better than a time-cutoff model, though imperfectly.
id: offtask-detector-distinguishes-ontask-conversation
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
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
  - id: baker-2007-2
    resource: "https://doi.org/10.1145/1240624.1240785"
    title: "Ryan S.J.d. Baker. (2007). Modeling and Understanding Students' Off-Task Behavior in Intelligent Tutoring Systems. CHI 2007, San Jose, California, USA. https://doi.org/10.1145/1240624.1240785"
    author: Ryan S.J.d. Baker
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# The machine-learned off-task detector distinguishes off-task behavior from on-task conversation better than a time-cutoff model, though imperfectly.

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · associational `r2` · `q2`
> **Currency** · newest study 2007 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2010**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The detector's correlation with observed on-task conversation (r=0.16) was much lower than its cross-validated correlation with observed off-task behavior (r=0.55), a statistically significant difference, t(426)=6.85, p<0.001. [→ Baker 2007](#baker-2007)
`q2 i?` The time-cutoff model correlated significantly with the frequency of on-task conversation (r=0.22), suggesting it confuses conversation with off-task behavior more than the full model does. [→ Baker 2007 (2)](#baker-2007-2)

## Evidence

### Baker 2007

Ryan S.J.d. Baker. (2007). Modeling and Understanding Students' Off-Task Behavior in Intelligent Tutoring Systems. CHI 2007, San Jose, California, USA. https://doi.org/10.1145/1240624.1240785

`q2 · i?` · `associational · r2`

Analysis of whether the detector confuses on-task conversation, using the observational coding of that category across the studies: its correlation with on-task conversation was "much lower than the cross-validated correlation" with observed off-task behavior, a significant difference between correlated correlations.

> "the correlation between observed on-task conversation and the model of off-task behavior is much lower than the cross-validated correlation between the model of off-task behavior and the observed off-task behavior (r=0.16 versus r=0.55), t(426)=6.85,p<0.001"

### Baker 2007 (2)

Ryan S.J.d. Baker. (2007). Modeling and Understanding Students' Off-Task Behavior in Intelligent Tutoring Systems. CHI 2007, San Jose, California, USA. https://doi.org/10.1145/1240624.1240785

`q2 · i?` · `associational · r2`

Comparison against the time-cutoff detector on the same observational data: the simpler model "correlates significantly to the frequency of on-task conversation, r=0.22, F(1,427)=20.97, p<0.001", indicating idle time alone confuses conversation with off-task behavior.

> "The time-cutoff model correlates significantly to the frequency of on-task conversation, r=0.22, F(1,427)=20.97, p<0.001."

## Discussion


## Related Claims
- [A machine-learned log-file detector identifies each student's prevalence of off-task behavior in Cognitive Tutor mathematics classrooms more accurately than a time-cutoff model.](log-file-offtask-detector-beats-time-cutoff.md) — possibly the same claim (merge candidate)
- [Automated detectors of disengaged behaviors inferred from interaction-log data alone reached AUC over 0.8 for gaming and correlated 0.55 with observed off-task behavior](sensor-free-disengagement-detectors-accuracy.md) — related
- [Within the tutor, off-task behavior manifests as co-occurrence of very slow and very fast actions rather than slow actions alone, and the model's first parameter alone already beats a time cutoff.](offtask-fast-slow-action-cooccurrence.md) — related
