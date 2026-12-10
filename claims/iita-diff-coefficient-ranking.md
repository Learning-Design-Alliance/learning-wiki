---
type: claim
title: The minimized corrected IITA version gives the smallest average diff-value, followed by the corrected and original versions, but smaller diff-values do not necessarily imply smaller dist-values
description: The minimized corrected IITA version gives the smallest average diff-value, followed by the corrected and original versions, but smaller diff-values do not necessarily imply smaller dist-values
id: iita-diff-coefficient-ranking
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2008
recheck_by: 2011
sources:
  - id: sargin-and-ünlü-2008
    resource: "https://www.math.uni-augsburg.de/forschung/preprint/"
    title: "Anatol Sargin, Ali Ünlü. (2008). Inductive item tree analysis: Corrections, improvements, and comparisons. Preprint Nr. 24/2008, Institut für Mathematik, Universität Augsburg. https://www.math.uni-augsburg.de/forschung/preprint/"
    author: Anatol Sargin, Ali Ünlü
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: sargin-and-ünlü-2008-2
    resource: "https://www.math.uni-augsburg.de/forschung/preprint/"
    title: "Anatol Sargin, Ali Ünlü. (2008). Inductive item tree analysis: Corrections, improvements, and comparisons. Preprint Nr. 24/2008, Institut für Mathematik, Universität Augsburg. https://www.math.uni-augsburg.de/forschung/preprint/"
    author: Anatol Sargin, Ali Ünlü
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# The minimized corrected IITA version gives the smallest average diff-value, followed by the corrected and original versions, but smaller diff-values do not necessarily imply smaller dist-values

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q2`
> **Currency** · newest study 2008 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2011**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Across all simulated setting combinations, the minimized corrected version gives the smallest average diff-value, second comes the corrected version, and the original algorithm has the largest diff-value. [→ Sargin and & Ünlü 2008](#sargin-and-unlu-2008)
`q2 i?` Smaller diff-values do not necessarily imply smaller dist-values in the simulation study. [→ Sargin and & Ünlü 2008 (2)](#sargin-and-unlu-2008-2)

## Evidence

### Sargin and & Ünlü 2008

Anatol Sargin, Ali Ünlü. (2008). Inductive item tree analysis: Corrections, improvements, and comparisons. Preprint Nr. 24/2008, Institut für Mathematik, Universität Augsburg. https://www.math.uni-augsburg.de/forschung/preprint/

`q2 · i?` · `design · r2`

Simulation summary statistics computed for every error-probability and sample-size combination (Table 1): "The minimized corrected version gives the smallest average diﬀ-value, second comes the corrected version, and the original algorithm has the largest diﬀ-value."

> "The minimized corrected version gives the smallest average diﬀ-value, second comes the corrected version, and the original algorithm has the largest diﬀ-value."

### Sargin and & Ünlü 2008 (2)

Anatol Sargin, Ali Ünlü. (2008). Inductive item tree analysis: Corrections, improvements, and comparisons. Preprint Nr. 24/2008, Institut für Mathematik, Universität Augsburg. https://www.math.uni-augsburg.de/forschung/preprint/

`q2 · i?` · `causal · r2`

Simulation finding from Table 1: "It is seen from Table 1 that smaller diﬀ-values do not necessarily imply smaller dist-values." The authors treat this as motivation for developing fit measures with higher-dimensional views of the data.

> "It is seen from Table 1 that smaller diﬀ-values do not necessarily imply smaller dist-values."

## Discussion


## Related Claims
- [On the Aphasic dataset all three IITA algorithms yield the same quasi order, but the corrected versions give considerably smaller diff-values](iita-aphasic-dataset-diff-values.md) — a narrower finding that bears on this claim
- [On average, the corrected and minimized corrected IITA algorithms falsely detect fewer implications than the original version](iita-corrected-fewer-false-implications.md) — related
- [On average across simulation settings, the corrected and minimized corrected IITA algorithms achieve smaller dist-values than the original IITA algorithm](iita-corrected-smaller-dist-values.md) — related
- [On the PISA dataset, the corrected and minimized corrected IITA algorithms reach a clearly smaller dist-value than the original algorithm](iita-pisa-dataset-dist-values.md) — related
- [With increasing sample size, the corrected and minimized corrected IITA algorithms improve more than the original algorithm](iita-sample-size-improvements.md) — related
- [The inductively generated IITA selection set contains the underlying quasi order only about 57 percent of the time](iita-selection-set-covers-underlying-quasi-order-57-percent.md) — related
