---
type: claim
title: "KC merge threshold trades model size against fit: thresholds 0.9, 0.8, and 0.7 yield 511, 428, and 273 KCs with RMSE 0.4264, 0.4259, and 0.4270"
description: "KC merge threshold trades model size against fit: thresholds 0.9, 0.8, and 0.7 yield 511, 428, and 273 KCs with RMSE 0.4264, 0.4259, and 0.4270"
id: kc-merge-threshold-rmse-tradeoff
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: wang-et-al-2025
    resource: "https://arxiv.org/abs/2511.09935"
    title: "Canwen Wang, Jionghao Lin, and Kenneth R. Koedinger. (2025). Leveraging Large Language Models for Identifying Knowledge Components. https://arxiv.org/abs/2511.09935"
    author: Canwen Wang, Jionghao Lin, and Kenneth R. Koedinger
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# KC merge threshold trades model size against fit: thresholds 0.9, 0.8, and 0.7 yield 511, 428, and 273 KCs with RMSE 0.4264, 0.4259, and 0.4270

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Merging at cosine thresholds 0.9, 0.8, and 0.7 produced 511, 428, and 273 KCs with RMSE values of 0.4264, 0.4259, and 0.4270 respectively, with the lowest RMSE at 0.8. [→ Wang et al. 2025](#wang-et-al-2025)

## Evidence

### Wang et al. 2025

Canwen Wang, Jionghao Lin, and Kenneth R. Koedinger. (2025). Leveraging Large Language Models for Identifying Knowledge Components. https://arxiv.org/abs/2511.09935

`q2 · i?` · `design · r2`

Cross-validation comparison, summarized in Table 2, of KC models merged at three cosine thresholds close to 1, evaluated by item-blocked RMSE over ten random seeds. The models "produced 511, 428, and 273 KCs with RMSE values of 0.4264, 0.4259, and 0.4270, respectively"; the 0.8 threshold gave the lowest RMSE.

> "As shown in Table 2, the resulting models, using a threshold of 0.9, 0.8, and 0.7, produced 511, 428, and 273 KCs with RMSE values of 0.4264, 0.4259, and 0.4270, respectively."

## Discussion


## Related Claims
- [Merging semantically similar LLM-generated KC labels at a cosine similarity threshold of 0.8 significantly improves RMSE over the vanilla simulated textbook approach](cosine-similarity-merging-improves-llm-kc-model.md) — a broader claim this one bears on
- [LLM simulated textbook KC extraction scaled to 646 MCQs fits student data significantly worse than the expert-designed KC model](llm-simulated-textbook-kc-worse-than-expert-model.md) — related
- [DKT-derived KC relation graphs align only weakly and inconsistently with text-derived semantic cosine-similarity structures across datasets, embedding models, and pipelines](dkt-relations-weakly-semantic-aligned.md) — related
