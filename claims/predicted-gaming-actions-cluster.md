---
type: claim
title: "The model's predicted gaming actions occur in clusters substantially more than chance would produce"
description: "The model's predicted gaming actions occur in clusters substantially more than chance would produce"
id: predicted-gaming-actions-cluster
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: weak
newest_evidence: 2004
recheck_by: 2007
sources:
  - id: baker-et-al-2004
    resource: "https://scholar.google.com/scholar?q=Detecting+Student+Misuse+of+Intelligent+Tutoring+Systems"
    title: "Ryan Shaun Baker, Albert T. Corbett, Kenneth R. Koedinger. (2004). Detecting Student Misuse of Intelligent Tutoring Systems. https://scholar.google.com/scholar?q=Detecting+Student+Misuse+of+Intelligent+Tutoring+Systems"
    author: Ryan Shaun Baker, Albert T. Corbett, Kenneth R. Koedinger
    q: 2
    i: "?"
    kind: associational
    rigour: 1
  - id: baker-et-al-2004-2
    resource: "https://scholar.google.com/scholar?q=Detecting+Student+Misuse+of+Intelligent+Tutoring+Systems"
    title: "Ryan Shaun Baker, Albert T. Corbett, Kenneth R. Koedinger. (2004). Detecting Student Misuse of Intelligent Tutoring Systems. https://scholar.google.com/scholar?q=Detecting+Student+Misuse+of+Intelligent+Tutoring+Systems"
    author: Ryan Shaun Baker, Albert T. Corbett, Kenneth R. Koedinger
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# The model's predicted gaming actions occur in clusters substantially more than chance would produce

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · associational `r1` · `q2`
> **Currency** · newest study 2004 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2007**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` 49% of the model's 21,520 gaming predictions occurred in clusters where at least 2 of the nearest 4 actions were also predicted gaming. [→ Baker et al. 2004](#baker-et-al-2004)
`q2 i?` A Monte Carlo simulation randomly redistributing predicted gaming produced chance clustering of only 5% (SD=1%). [→ Baker et al. 2004 (2)](#baker-et-al-2004-2)

## Evidence

### Baker et al. 2004

Ryan Shaun Baker, Albert T. Corbett, Kenneth R. Koedinger. (2004). Detecting Student Misuse of Intelligent Tutoring Systems. https://scholar.google.com/scholar?q=Detecting+Student+Misuse+of+Intelligent+Tutoring+Systems

`q2 · i?` · `associational · r1`

Numerical analysis of the model's predictions across students' tutor actions: "49% of our model's 21,520 gaming predictions occurred in clusters where at least 2 of the nearest 4 actions were also instances of gaming".

> "49% of our model's 21,520 gaming predictions occurred in clusters where at least 2 of the nearest 4 actions were also instances of gaming."

### Baker et al. 2004 (2)

Ryan Shaun Baker, Albert T. Corbett, Kenneth R. Koedinger. (2004). Detecting Student Misuse of Intelligent Tutoring Systems. https://scholar.google.com/scholar?q=Detecting+Student+Misuse+of+Intelligent+Tutoring+Systems

`q2 · i?` · `design · r2`

Monte Carlo control redistributing each student's predicted gaming across their 71 to 478 actions yielded "only 5% (SD=1%) of gaming predictions" in such clusters; the authors conclude substantially more gaming actions occur in clusters than chance expects.

> "we ran a Monte Carlo simulation where each student's instances of predicted gaming were randomly distributed across that student's 71 to 478 actions. In this simulation, only 5% (SD=1%) of gaming predictions occurred such clusters."

## Discussion


## Related Claims
- [Teachers of regular expressions produce minimal-pair clustering structure, editing positive examples into near-boundary negative examples](minimal-pair-clustering-regex-teaching.md) — related
- [Micro-flexions (>1 Hz) occur more frequently in the immobile condition than the expressive condition](microflexion-more-frequent-immobile-condition.md) — related
