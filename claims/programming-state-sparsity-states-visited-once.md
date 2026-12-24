---
type: claim
title: "In two computing tasks, more than 80% of the distinct states students' work passed through were visited only once, leaving too little data for hints based on how often past students took a step"
description: "In two computing tasks, more than 80% of the distinct states students' work passed through were visited only once, leaving too little data for hints based on how often past students took a step"
id: programming-state-sparsity-states-visited-once
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-09
evidence_strength: moderate
newest_evidence: 2018
recheck_by: 2021
sources:
  - id: benjamin-paaßen-2018
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/158"
    title: "Paaßen, B., Hammer, B., Price, T. W., Barnes, T., Gross, S., & Pinkwart, N. (2018). The Continuous Hint Factory - Providing Hints in Vast and Sparsely Populated Edit Distance Spaces. Journal of Educational Data Mining, Volume 10, No 1. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/158"
    author: "Paaßen, B., Hammer, B., Price, T. W., Barnes, T., Gross, S., & Pinkwart, N."
    q: 1
    i: "?"
    kind: design
    rigour: 2
---

# In two computing tasks, more than 80% of the distinct states students' work passed through were visited only once, leaving too little data for hints based on how often past students took a step

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q1`
> **Currency** · newest study 2018 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2021**: tool and model accuracy changes quickly

## Subclaims
`q1 i?` In a Snap programming task and a UML diagram task, 97.23% and 82.79% of states were visited only once, so the authors could not apply hint policies that rely on how often past students visited a state. [→ Benjamin Paaßen 2018](#benjamin-paaen-2018)

## Evidence

### Benjamin Paaßen 2018

Paaßen, B., Hammer, B., Price, T. W., Barnes, T., Gross, S., & Pinkwart, N. (2018). The Continuous Hint Factory - Providing Hints in Vast and Sparsely Populated Edit Distance Spaces. Journal of Educational Data Mining, Volume 10, No 1. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/158

`q1 · i?` · `design · r2`

A count of student states in two datasets: a Snap guessing-game task in a US introductory course for non-majors (52 traces, 8,669 recorded states) and a UML diagram task from a German introductory programming course (354 training states, 215 of them unique). The report gives 97.23% and 82.79% of states visited only once; after keeping only successful Snap traces and states that moved closer to the final one, 94.09% of the 812 unique Snap states were visited only once. This was after variable names, literals and the order of binary relations had been normalised. The authors concluded that frequency information was too scarce to use the Hint Factory or a similar frequency-based policy on these data.

> "This result matches our own two datasets, where 97.23% and 82.79% of states were visited only once."

## Discussion


## Related Claims
- [A hint model that averages similar past students' work predicted capable students' next step better than using the single closest solution, but its hints did not reliably match tutors' hints better](chf-predicts-capable-student-edits-more-accurately.md) — related
