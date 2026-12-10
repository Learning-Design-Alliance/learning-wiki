---
type: claim
title: The modified extraction method yields higher z-scores than the original DKT method on two of three datasets, with a significantly higher average z-score
description: The modified extraction method yields higher z-scores than the original DKT method on two of three datasets, with a significantly higher average z-score
id: modified-method-zscores-exceed-dkt-method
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

# The modified extraction method yields higher z-scores than the original DKT method on two of three datasets, with a significantly higher average z-score

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Comparing causal-subset z-scores against random-subset AUC distributions, the new method's z-scores were higher than the original DKT method's on two of three datasets, and its average z-score was significantly higher. [→ Hong et al. 2025](#hong-et-al-2025)

## Evidence

### Hong et al. 2025

Kevin Hong, Kia Karbasi, and Gregory Pottie. (2025). Extracting Causal Relations in Deep Knowledge Tracing. https://arxiv.org/abs/2511.03948v1

`q2 · i?` · `causal · r1`

Quantitative comparison of z-scores (causal AUC versus the random-subset mean and standard deviation) between the two extraction methods across the three datasets; z-scores were "higher than those of the original DKT method for two out of the three datasets" and the average was "significantly higher".

> "We observe that the z-scores for our new method are higher than those of the original DKT method for two out of the three datasets. Furthermore, the average z-score is significantly higher for our proposed method."

## Discussion


## Related Claims
- [DKT achieves higher AUC when trained on DAG-based causal subsets of exercise relations than on size-matched random subsets across three Assistments datasets](dkt-causal-subsets-higher-auc.md) — related
- [Causal subsets derived from a modified repeated-probing relation-extraction method also consistently outperform random subsets](modified-probing-causal-subsets-outperform-random.md) — related
