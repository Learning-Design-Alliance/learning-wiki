---
type: claim
title: With increasing sample size, the corrected and minimized corrected IITA algorithms improve more than the original algorithm
description: With increasing sample size, the corrected and minimized corrected IITA algorithms improve more than the original algorithm
id: iita-sample-size-improvements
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
    kind: causal
    rigour: 2
  - id: sargin-and-ünlü-2008-2
    resource: "https://www.math.uni-augsburg.de/forschung/preprint/"
    title: "Anatol Sargin, Ali Ünlü. (2008). Inductive item tree analysis: Corrections, improvements, and comparisons. Preprint Nr. 24/2008, Institut für Mathematik, Universität Augsburg. https://www.math.uni-augsburg.de/forschung/preprint/"
    author: Anatol Sargin, Ali Ünlü
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# With increasing sample size, the corrected and minimized corrected IITA algorithms improve more than the original algorithm

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q2`
> **Currency** · newest study 2008 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2011**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` With increasing sample size, the improvements in dist-values obtained for the corrected and minimized corrected algorithms are greater than the improvements for the original algorithm. [→ Sargin and & Ünlü 2008](#sargin-and-unlu-2008)
`q2 i?` At one illustrated error probability, the original algorithm improves by a difference of 2.14 in dist-value while the corrected and minimized corrected versions improve by 5.36 and 5.02. [→ Sargin and & Ünlü 2008 (2)](#sargin-and-unlu-2008-2)

## Evidence

### Sargin and & Ünlü 2008

Anatol Sargin, Ali Ünlü. (2008). Inductive item tree analysis: Corrections, improvements, and comparisons. Preprint Nr. 24/2008, Institut für Mathematik, Universität Augsburg. https://www.math.uni-augsburg.de/forschung/preprint/

`q2 · i?` · `causal · r2`

Simulation result across sample sizes 50 to 6400 (Table 1): "With increasing sample size, the improvements obtained for the two new algorithms are greater than the improvements for the original algorithm."

> "With increasing sample size, the improvements obtained for the two new algorithms are greater than the improvements for the original algorithm."

### Sargin and & Ünlü 2008 (2)

Anatol Sargin, Ali Ünlü. (2008). Inductive item tree analysis: Corrections, improvements, and comparisons. Preprint Nr. 24/2008, Institut für Mathematik, Universität Augsburg. https://www.math.uni-augsburg.de/forschung/preprint/

`q2 · i?` · `design · r2`

Illustrative simulation numbers at one error probability condition: the corrected algorithm improves "from a value of 9.61 to 4.25 (diﬀerence of 5.36)" while the original improves less over the same sample-size range.

> "the original algorithm improves from a dist-value of 9.01 to 6.87 (diﬀerence of 2.14), the corrected algorithm from a value of 9.61 to 4.25 (diﬀerence of 5.36), and the minimized corrected version from 9.60 to 4.58 (diﬀerence of 5.02)."

## Discussion


## Related Claims
- [On average, the corrected and minimized corrected IITA algorithms falsely detect fewer implications than the original version](iita-corrected-fewer-false-implications.md) — related
- [On average across simulation settings, the corrected and minimized corrected IITA algorithms achieve smaller dist-values than the original IITA algorithm](iita-corrected-smaller-dist-values.md) — related
- [On the PISA dataset, the corrected and minimized corrected IITA algorithms reach a clearly smaller dist-value than the original algorithm](iita-pisa-dataset-dist-values.md) — related
- [The minimized corrected IITA version gives the smallest average diff-value, followed by the corrected and original versions, but smaller diff-values do not necessarily imply smaller dist-values](iita-diff-coefficient-ranking.md) — related
- [The inductively generated IITA selection set contains the underlying quasi order only about 57 percent of the time](iita-selection-set-covers-underlying-quasi-order-57-percent.md) — related
