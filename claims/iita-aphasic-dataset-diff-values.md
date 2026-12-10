---
type: claim
title: On the Aphasic dataset all three IITA algorithms yield the same quasi order, but the corrected versions give considerably smaller diff-values
description: On the Aphasic dataset all three IITA algorithms yield the same quasi order, but the corrected versions give considerably smaller diff-values
id: iita-aphasic-dataset-diff-values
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
---

# On the Aphasic dataset all three IITA algorithms yield the same quasi order, but the corrected versions give considerably smaller diff-values

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2008 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2011**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` For the Aphasic dataset the three algorithms give the same quasi order, yet the computed diff-values are considerably smaller for the corrected (61.54) and minimized corrected (60.93) than for the original (165.98) versions. [→ Sargin and & Ünlü 2008](#sargin-and-unlu-2008)

## Evidence

### Sargin and & Ünlü 2008

Anatol Sargin, Ali Ünlü. (2008). Inductive item tree analysis: Corrections, improvements, and comparisons. Preprint Nr. 24/2008, Institut für Mathematik, Universität Augsburg. https://www.math.uni-augsburg.de/forschung/preprint/

`q2 · i?` · `design · r2`

Empirical re-analysis of the Aphasic dataset (162 aphasic patients tested on five tasks): all three algorithms yield the same quasi order, but "the computed diﬀ-values are considerably smaller for the corrected (61.54) and minimized corrected (60.93) than for the original (165.98) versions."

> "though the same quasi order is obtained for the three algorithms, the computed diﬀ-values are considerably smaller for the corrected (61.54) and minimized corrected (60.93) than for the original (165.98) versions."

## Discussion


## Related Claims
- [The minimized corrected IITA version gives the smallest average diff-value, followed by the corrected and original versions, but smaller diff-values do not necessarily imply smaller dist-values](iita-diff-coefficient-ranking.md) — a broader claim this one bears on
- [On average across simulation settings, the corrected and minimized corrected IITA algorithms achieve smaller dist-values than the original IITA algorithm](iita-corrected-smaller-dist-values.md) — related
- [On average, the corrected and minimized corrected IITA algorithms falsely detect fewer implications than the original version](iita-corrected-fewer-false-implications.md) — related
- [On the PISA dataset, the corrected and minimized corrected IITA algorithms reach a clearly smaller dist-value than the original algorithm](iita-pisa-dataset-dist-values.md) — related
- [The inductively generated IITA selection set contains the underlying quasi order only about 57 percent of the time](iita-selection-set-covers-underlying-quasi-order-57-percent.md) — related
