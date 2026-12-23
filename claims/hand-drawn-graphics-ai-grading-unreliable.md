---
type: claim
title: AI grading of hand-drawn graphics shows no correlation with TA grades, unlike mathematical derivation parts
description: AI grading of hand-drawn graphics shows no correlation with TA grades, unlike mathematical derivation parts
id: hand-drawn-graphics-ai-grading-unreliable
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-20
evidence_strength: moderate
newest_evidence: 2024
recheck_by: 2027
sources:
  - id: gerd-kortemeyer-2024
    resource: "https://doi.org/10.1103/physrevphyseducres.20.020144"
    title: "Gerd Kortemeyer, Julian Nöhl, Daria Onishchuk. (2024). Grading Assistance for a Handwritten Thermodynamics Exam using Artificial Intelligence: An Exploratory Study. [doi:10.1103/physrevphyseducres.20.020144](https://doi.org/10.1103/physrevphyseducres.20.020144)"
    author: Gerd Kortemeyer, Julian Nöhl, Daria Onishchuk
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# AI grading of hand-drawn graphics shows no correlation with TA grades, unlike mathematical derivation parts

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` For graphical problem parts 2a and 4a, AI grades and TA grades show no correlations, indicating unreliable AI grading of hand-drawn diagrams. [→ Gerd Kortemeyer 2024](#gerd-kortemeyer-2024)

## Evidence

### Gerd Kortemeyer 2024

Gerd Kortemeyer, Julian Nöhl, Daria Onishchuk. (2024). Grading Assistance for a Handwritten Thermodynamics Exam using Artificial Intelligence: An Exploratory Study. [doi:10.1103/physrevphyseducres.20.020144](https://doi.org/10.1103/physrevphyseducres.20.020144)

`q2 · i?` · `design · r2`

Spearman correlation analysis of TA versus AI part grades across all four problems (WF2, 252 exams). Graphical parts 2a (T-s diagram, 8 points) and 4a (p-T diagram, 4.5 points) showed no TA-AI correlation.

> "The pairs of vertices for the graphical problems 2a and 4a show no correlations (for 2a, the vertices are at opposite ends of the graph, while for 4a, the TA-vertex is completely disconnected)."

## Discussion


## Related Claims
- [Automated grading was substantially less reliable for graphical solutions than mathematical derivations, and showed high precision but low recall in identifying passing exam solutions](ethel-grading-reliability-format-precision-recall.md) — possibly the same claim (merge candidate)
- [AI grading errors concentrate in graphical tasks and include both false positives on incorrect equations and false negatives from misread sketches and labels](ai-grading-failure-modes-graphical-tasks.md) — related
- [Across models, higher problem-solving accuracy is associated with lower grading error on imperfect handwritten scripts, more strongly for text-based than diagram-based accuracy](reasoning-accuracy-predicts-grading-reliability.md) — related
- [The largest improvement in AI–TA agreement occurred for the graphical task, with R2 rising from 0.003 in 2024 to 0.803 in 2026](ai-scoring-graphical-task-largest-improvement.md) — reports the opposite
