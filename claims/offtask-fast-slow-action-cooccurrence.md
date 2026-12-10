---
type: claim
title: "Within the tutor, off-task behavior manifests as co-occurrence of very slow and very fast actions rather than slow actions alone, and the model's first parameter alone already beats a time cutoff."
description: "Within the tutor, off-task behavior manifests as co-occurrence of very slow and very fast actions rather than slow actions alone, and the model's first parameter alone already beats a time cutoff."
id: offtask-fast-slow-action-cooccurrence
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
    kind: design
    rigour: 2
  - id: baker-2007-2
    resource: "https://doi.org/10.1145/1240624.1240785"
    title: "Ryan S.J.d. Baker. (2007). Modeling and Understanding Students' Off-Task Behavior in Intelligent Tutoring Systems. CHI 2007, San Jose, California, USA. https://doi.org/10.1145/1240624.1240785"
    author: Ryan S.J.d. Baker
    q: 1
    i: "?"
    kind: associational
    rigour: 2
---

# Within the tutor, off-task behavior manifests as co-occurrence of very slow and very fast actions rather than slow actions alone, and the model's first parameter alone already beats a time cutoff.

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · associational `r2` · `q1`–`q2`
> **Currency** · newest study 2007 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2010**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The detector's first parameter, very fast actions immediately before or after very slow ones, achieves a cross-validated correlation of 0.483 alone, better than a model labeling all actions longer than a cut-off as off-task. [→ Baker 2007](#baker-2007)
`q1 i?` The authors interpret off-task behavior in the tutor as co-occurrence of very slow and very fast actions, associated with careless actions. [→ Baker 2007 (2)](#baker-2007-2)

## Evidence

### Baker 2007

Ryan S.J.d. Baker. (2007). Modeling and Understanding Students' Off-Task Behavior in Intelligent Tutoring Systems. CHI 2007, San Jose, California, USA. https://doi.org/10.1145/1240624.1240785

`q2 · i?` · `design · r2`

Model-detail analysis of the selected detector parameters fit to the observational data: the first parameter, very fast actions around very slow ones, reached a cross-validated correlation of 0.483 alone, which the article says "already performs better than a model which labels all actions longer than a cut-off as off-task".

> "Taken alone, this parameter, when 10-fold cross-validated, achieves a correlation of 0.483 to the frequency of off-task behavior; hence, it already performs better than a model which labels all actions longer than a cut-off as off-task."

### Baker 2007 (2)

Ryan S.J.d. Baker. (2007). Modeling and Understanding Students' Off-Task Behavior in Intelligent Tutoring Systems. CHI 2007, San Jose, California, USA. https://doi.org/10.1145/1240624.1240785

`q1 · i?` · `associational · r2`

The authors' interpretation of the selected parameters, offered as their reading of the model rather than a tested result: off-task behavior occurs "not just as slow actions, but as co-occurrence of very slow and very fast actions", and appears associated with careless actions.

> "Overall, then, off-task behavior occurs in the tutor not just as slow actions, but as co-occurrence of very slow and very fast actions."

## Discussion


## Related Claims
- [A machine-learned log-file detector identifies each student's prevalence of off-task behavior in Cognitive Tutor mathematics classrooms more accurately than a time-cutoff model.](log-file-offtask-detector-beats-time-cutoff.md) — a broader claim this one bears on
- [The machine-learned off-task detector distinguishes off-task behavior from on-task conversation better than a time-cutoff model, though imperfectly.](offtask-detector-distinguishes-ontask-conversation.md) — related
- [A single-parameter time-cutoff model treating actions longer than 80 seconds as off-task fits observed off-task frequencies with a correlation of 0.47.](time-cutoff-offtask-model-fits-observations.md) — related
