---
type: claim
title: On average, the corrected and minimized corrected IITA algorithms falsely detect fewer implications than the original version
description: On average, the corrected and minimized corrected IITA algorithms falsely detect fewer implications than the original version
id: iita-corrected-fewer-false-implications
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: mixed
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
---

# On average, the corrected and minimized corrected IITA algorithms falsely detect fewer implications than the original version

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2008 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2011**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On average across simulation settings, the corrected and minimized corrected IITA algorithms falsely detect 1.01 and 1.05 implications respectively, while the original version adds 2.59 false implications. [→ Sargin and & Ünlü 2008](#sargin-and-unlu-2008)

## Evidence

### Sargin and & Ünlü 2008

Anatol Sargin, Ali Ünlü. (2008). Inductive item tree analysis: Corrections, improvements, and comparisons. Preprint Nr. 24/2008, Institut für Mathematik, Universität Augsburg. https://www.math.uni-augsburg.de/forschung/preprint/

`q2 · i?` · `design · r2`

Simulation results on mean numbers of erroneously detected implications (Table 2): "On average, the corrected and minimized corrected algorithms falsely detect 1.01 and 1.05 implications, respectively, while the original version adds 2.59 false implications." No effect size is printed.

> "On average, the corrected and minimized corrected algorithms falsely detect 1.01 and 1.05 implications, respectively, while the original version adds 2.59 false implications."

## Discussion


## Related Claims
- [On the Aphasic dataset all three IITA algorithms yield the same quasi order, but the corrected versions give considerably smaller diff-values](iita-aphasic-dataset-diff-values.md) — related
- [The minimized corrected IITA version gives the smallest average diff-value, followed by the corrected and original versions, but smaller diff-values do not necessarily imply smaller dist-values](iita-diff-coefficient-ranking.md) — related
- [On average across simulation settings, the corrected and minimized corrected IITA algorithms achieve smaller dist-values than the original IITA algorithm](iita-corrected-smaller-dist-values.md) — related
- [With increasing sample size, the corrected and minimized corrected IITA algorithms improve more than the original algorithm](iita-sample-size-improvements.md) — related
- [On the PISA dataset, the corrected and minimized corrected IITA algorithms reach a clearly smaller dist-value than the original algorithm](iita-pisa-dataset-dist-values.md) — related
- [Schrepp's delta-sampling scheme generates mostly large quasi orders, so the original IITA simulation study was not based on a representative sample of quasi orders](schrepp-delta-sampling-large-quasi-orders.md) — related
- [The inductively generated IITA selection set contains the underlying quasi order only about 57 percent of the time](iita-selection-set-covers-underlying-quasi-order-57-percent.md) — related
