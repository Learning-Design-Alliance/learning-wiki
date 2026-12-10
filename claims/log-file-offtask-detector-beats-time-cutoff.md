---
type: claim
title: "A machine-learned log-file detector identifies each student's prevalence of off-task behavior in Cognitive Tutor mathematics classrooms more accurately than a time-cutoff model."
description: "A machine-learned log-file detector identifies each student's prevalence of off-task behavior in Cognitive Tutor mathematics classrooms more accurately than a time-cutoff model."
id: log-file-offtask-detector-beats-time-cutoff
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
    kind: design
    rigour: 2
  - id: baker-2007-3
    resource: "https://doi.org/10.1145/1240624.1240785"
    title: "Ryan S.J.d. Baker. (2007). Modeling and Understanding Students' Off-Task Behavior in Intelligent Tutoring Systems. CHI 2007, San Jose, California, USA. https://doi.org/10.1145/1240624.1240785"
    author: Ryan S.J.d. Baker
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# A machine-learned log-file detector identifies each student's prevalence of off-task behavior in Cognitive Tutor mathematics classrooms more accurately than a time-cutoff model.

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (3 entries) · associational `r2` · `q2`
> **Currency** · newest study 2007 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2010**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The best multiple-parameter detector fit the observational data with a correlation of 0.62 and retained a cross-validated correlation of 0.55 across test sets. [→ Baker 2007](#baker-2007)
`q2 i?` The cross-validated multiple-parameter model outperformed single-parameter time-only models, which achieved cross-validated correlations of 0.44 and 0.45. [→ Baker 2007 (2)](#baker-2007-2)
`q2 i?` The model agreed with observers about which of two students was off-task more often 83% of the time. [→ Baker 2007 (3)](#baker-2007-3)

## Evidence

### Baker 2007

Ryan S.J.d. Baker. (2007). Modeling and Understanding Students' Off-Task Behavior in Intelligent Tutoring Systems. CHI 2007, San Jose, California, USA. https://doi.org/10.1145/1240624.1240785

`q2 · i?` · `associational · r2`

Modeling of quantitative field observations and tutor log files from five studies in Cognitive Tutor mathematics classrooms: the best multiple-parameter detector was "mildly overfit", fitting with correlation 0.62 and retaining "an average correlation of 0.55 across test sets" under 10-fold student-by-student cross-validation.

> "The best-fitting multiple-parameter model fits well to the data, achieving a correlation of 0.62. The model is mildly overfit; a 10-fold cross-validation achieves an average correlation of 0.55 across test sets."

### Baker 2007 (2)

Ryan S.J.d. Baker. (2007). Modeling and Understanding Students' Off-Task Behavior in Intelligent Tutoring Systems. CHI 2007, San Jose, California, USA. https://doi.org/10.1145/1240624.1240785

`q2 · i?` · `design · r2`

Comparison of model families on the same five-study observational dataset: the multiple-parameter model's cross-validated performance was "substantially better than the single-parameter time-only models", which reached cross-validated correlations of 0.44 and 0.45.

> "However, while there is some decrease in performance in cross-validation, the cross-validated performance of this model is substantially better than the single-parameter time-only models (which had cross-validated correlations of 0.44 and 0.45)."

### Baker 2007 (3)

Ryan S.J.d. Baker. (2007). Modeling and Understanding Students' Off-Task Behavior in Intelligent Tutoring Systems. CHI 2007, San Jose, California, USA. https://doi.org/10.1145/1240624.1240785

`q2 · i?` · `associational · r2`

Same five-study observational modeling: the detector also ranked students relative to one another, agreeing with the observers "83% of the time" about which of two students was off-task more often.

> "If the observers found that student A was off-task more often than student B, the multiple-parameter model agreed 83% of the time."

## Discussion


## Related Claims
- [The machine-learned off-task detector distinguishes off-task behavior from on-task conversation better than a time-cutoff model, though imperfectly.](offtask-detector-distinguishes-ontask-conversation.md) — possibly the same claim (merge candidate)
- [Within the tutor, off-task behavior manifests as co-occurrence of very slow and very fast actions rather than slow actions alone, and the model's first parameter alone already beats a time cutoff.](offtask-fast-slow-action-cooccurrence.md) — a narrower finding that bears on this claim
- [A single-parameter time-cutoff model treating actions longer than 80 seconds as off-task fits observed off-task frequencies with a correlation of 0.47.](time-cutoff-offtask-model-fits-observations.md) — related
- [Automated detectors of disengaged behaviors inferred from interaction-log data alone reached AUC over 0.8 for gaming and correlated 0.55 with observed off-task behavior](sensor-free-disengagement-detectors-accuracy.md) — related
