---
type: claim
title: "The EM classification stabilizes early: about 63% of the log data (roughly 60 problems, about two days of instruction) suffices to classify three quarters of students into their final profile."
description: "The EM classification stabilizes early: about 63% of the log data (roughly 60 problems, about two days of instruction) suffices to classify three quarters of students into their final profile."
id: em-profile-stabilizes-early
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-04
evidence_strength: moderate
newest_evidence: 2012
recheck_by: 2015
sources:
  - id: carlson-et-al-2012
    resource: "http://userwww.service.emory.edu/~dlinzer/poLCA/"
    title: "Ryan Carlson, Konstantin Genin, Martina Rau, and Richard Scheines. (2012). Student Profiling from Tutoring System Log Data: When do Multiple Graphical Representations Matter? http://userwww.service.emory.edu/~dlinzer/poLCA/"
    author: Ryan Carlson, Konstantin Genin, Martina Rau, and Richard Scheines
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# The EM classification stabilizes early: about 63% of the log data (roughly 60 problems, about two days of instruction) suffices to classify three quarters of students into their final profile.

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2012 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2015**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` A regression on iteratively enlarged data subsets estimates that 63% of the data suffices to classify three quarters of students into their ultimate cluster, suggesting real-time profiling is feasible. [→ Carlson et al. 2012](#carlson-et-al-2012)

## Evidence

### Carlson et al. 2012

Ryan Carlson, Konstantin Genin, Martina Rau, and Richard Scheines. (2012). Student Profiling from Tutoring System Log Data: When do Multiple Graphical Representations Matter? http://userwww.service.emory.edu/~dlinzer/poLCA/

`q2 · i?` · `causal · r2`

Profile-stability simulation: the authors cluster the full corpus, then restrict the number of problems seen by the clustering algorithm in 10-problem increments and re-estimate assignments (Figure 5). The regression estimates "63% of the data is suﬃcient to classify three quarters of the students".

> "The regression estimates that 63% of the data is suﬃcient to classify three quarters of the students into their ultimate cluster. Thus, after seeing about 60 problems – about two days of classroom instruc- tion – a dynamic intelligent tutoring system might intervene on students who ﬁt the 'stubborn' proﬁle."

## Discussion


## Related Claims
- [Three distinct learner profiles emerge from function art activities: Repetitivists, Simplists, and Multifunctionists](function-art-three-learner-profiles.md) — related
- [K-means clustering of LMS log data identified two distinct SRL profiles (high and low) among online students](two-srl-profiles-from-lms-log-clustering.md) — related
