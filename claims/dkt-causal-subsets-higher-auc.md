---
type: claim
title: DKT achieves higher AUC when trained on DAG-based causal subsets of exercise relations than on size-matched random subsets across three Assistments datasets
description: DKT achieves higher AUC when trained on DAG-based causal subsets of exercise relations than on size-matched random subsets across three Assistments datasets
id: dkt-causal-subsets-higher-auc
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: hong-et-al-2025
    resource: "https://arxiv.org/abs/2511.03948v1"
    title: "Kevin Hong, Kia Karbasi, and Gregory Pottie. (2025). Extracting Causal Relations in Deep Knowledge Tracing. https://arxiv.org/abs/2511.03948v1"
    author: Kevin Hong, Kia Karbasi, and Gregory Pottie
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# DKT achieves higher AUC when trained on DAG-based causal subsets of exercise relations than on size-matched random subsets across three Assistments datasets

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly
> **Design limits** · Hong et al. 2025: the intervention came bundled with another change (read from the study by two models, 2026-12-10)

## Subclaims
`q2 i?` Causal subsets derived from the DKT method consistently achieved higher AUC scores than the mean AUC of randomly selected subsets on all three Assistments datasets. [→ Hong et al. 2025](#hong-et-al-2025)

## Evidence

### Hong et al. 2025

Kevin Hong, Kia Karbasi, and Gregory Pottie. (2025). Extracting Causal Relations in Deep Knowledge Tracing. https://arxiv.org/abs/2511.03948v1

`q2 · i?` · `causal · r1`

Computational experiment training DKT on DAG-based causal subsets of three Assistments datasets and comparing AUC against random subsets matched in exercise count (Table 1); causal subsets "consistently achieved higher AUC scores" on all three datasets.

> "Across all three Assistments datasets, the causal subsets derived from the DKT method [15] consistently achieved higher AUC scores than the mean AUC of randomly selected subsets."

## Discussion


## Related Claims
- [The modified extraction method yields higher z-scores than the original DKT method on two of three datasets, with a significantly higher average z-score](modified-method-zscores-exceed-dkt-method.md) — related
- [Causal subsets derived from a modified repeated-probing relation-extraction method also consistently outperform random subsets](modified-probing-causal-subsets-outperform-random.md) — related
