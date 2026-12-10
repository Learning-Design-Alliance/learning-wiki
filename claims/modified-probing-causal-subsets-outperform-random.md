---
type: claim
title: Causal subsets derived from a modified repeated-probing relation-extraction method also consistently outperform random subsets
description: Causal subsets derived from a modified repeated-probing relation-extraction method also consistently outperform random subsets
id: modified-probing-causal-subsets-outperform-random
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2025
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

# Causal subsets derived from a modified repeated-probing relation-extraction method also consistently outperform random subsets

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` When relation graphs are extracted by feeding repeated correct responses until knowledge estimates stabilize, the resulting causal subsets again consistently outperformed the mean AUC of randomly selected subsets. [→ Hong et al. 2025](#hong-et-al-2025)

## Evidence

### Hong et al. 2025

Kevin Hong, Kia Karbasi, and Gregory Pottie. (2025). Extracting Causal Relations in Deep Knowledge Tracing. https://arxiv.org/abs/2511.03948v1

`q2 · i?` · `causal · r1`

Repeat of the subset comparison using the modified extraction method (Equation 1, repeated correct responses until estimates stabilize); modified causal subsets "consistently outperformed the mean AUC of the randomly selected subsets" (Table 2).

> "We then applied our new proposed method to find directed relationships, and as earlier, the new causal subsets consistently outperformed the mean AUC of the randomly selected subsets."

## Discussion


## Related Claims
- [The modified extraction method yields higher z-scores than the original DKT method on two of three datasets, with a significantly higher average z-score](modified-method-zscores-exceed-dkt-method.md) — related
- [DKT achieves higher AUC when trained on DAG-based causal subsets of exercise relations than on size-matched random subsets across three Assistments datasets](dkt-causal-subsets-higher-auc.md) — related
