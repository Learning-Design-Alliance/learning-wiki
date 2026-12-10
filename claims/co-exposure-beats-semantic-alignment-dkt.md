---
type: claim
title: A non-text KC co-exposure matrix aligns more strongly with the DKT-derived graph than the strongest semantic configuration on ASSISTments 2009 and 2012
description: A non-text KC co-exposure matrix aligns more strongly with the DKT-derived graph than the strongest semantic configuration on ASSISTments 2009 and 2012
id: co-exposure-beats-semantic-alignment-dkt
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: mixed
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: karbasi-et-al-2026
    resource: "https://arxiv.org/abs/2611.16323"
    title: "Kia Karbasi, Mahdi Saiedi, Kevin Hong, Gregory Pottie. (2026). Does Deep Knowledge Tracing Learn Semantic Relations Between Knowledge Components?. https://arxiv.org/abs/2611.16323"
    author: Kia Karbasi, Mahdi Saiedi, Kevin Hong, Gregory Pottie
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# A non-text KC co-exposure matrix aligns more strongly with the DKT-derived graph than the strongest semantic configuration on ASSISTments 2009 and 2012

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Training-sequence KC co-exposure aligns more strongly with the DKT-derived graph than the strongest semantic configuration on ASSISTments 2009 (Pearson 0.1590 versus 0.0573), suggesting a behavioral co-exposure component in the extracted graph. [→ Karbasi et al. 2026](#karbasi-et-al-2026)

## Evidence

### Karbasi et al. 2026

Kia Karbasi, Mahdi Saiedi, Kevin Hong, Gregory Pottie. (2026). Does Deep Knowledge Tracing Learn Semantic Relations Between Knowledge Components?. https://arxiv.org/abs/2611.16323

`q2 · i?` · `causal · r2`

Descriptive alignment analysis using a symmetric KC co-exposure matrix built from the same training sequences as DKT: the comparator reaches "Pearson 0.1590 versus 0.0573" against the best semantic configuration on ASSISTments 2009, an advantage the authors call metric-dependent. No effect size is printed for this comparison.

> "training-sequence KC co-exposure aligns more strongly with the DKT-derived graph than the strongest semantic configuration on ASSISTments 2009 (Pearson 0.1590 versus 0.0573; Spearman 0.0852 versus 0.0276)"

## Discussion


## Related Claims
- [DKT-derived KC relation graphs align only weakly and inconsistently with text-derived semantic cosine-similarity structures across datasets, embedding models, and pipelines](dkt-relations-weakly-semantic-aligned.md) — related
- [In the full-data setting, no validation-selected semantic configuration exceeds baseline DKT test AUC on any evaluated dataset](semantic-initialization-no-fulldata-auc-gain.md) — related
- [The extracted directed exercise relation graph reveals a meaningful causal structure, such as Pie Charts 1 as a prerequisite for multiple exercises](dkt-extracted-dag-reveals-prerequisite-structure.md) — related
