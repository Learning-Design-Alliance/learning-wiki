---
type: claim
title: DKT-derived KC relation graphs align only weakly and inconsistently with text-derived semantic cosine-similarity structures across datasets, embedding models, and pipelines
description: DKT-derived KC relation graphs align only weakly and inconsistently with text-derived semantic cosine-similarity structures across datasets, embedding models, and pipelines
id: dkt-relations-weakly-semantic-aligned
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: weak
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: karbasi-et-al-2026
    resource: "https://arxiv.org/abs/2611.16323"
    title: "Kia Karbasi, Mahdi Saiedi, Kevin Hong, Gregory Pottie. (2026). Does Deep Knowledge Tracing Learn Semantic Relations Between Knowledge Components?. https://arxiv.org/abs/2611.16323"
    author: Kia Karbasi, Mahdi Saiedi, Kevin Hong, Gregory Pottie
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# DKT-derived KC relation graphs align only weakly and inconsistently with text-derived semantic cosine-similarity structures across datasets, embedding models, and pipelines

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Across the evaluated datasets, embedding models, and pipelines, DKT-derived KC relation graphs align only weakly with semantic cosine-similarity structures, with the highest Pearson correlation reaching only 0.0894. [→ Karbasi et al. 2026](#karbasi-et-al-2026)

## Evidence

### Karbasi et al. 2026

Kia Karbasi, Mahdi Saiedi, Kevin Hong, Gregory Pottie. (2026). Does Deep Knowledge Tracing Learn Semantic Relations Between Knowledge Components?. https://arxiv.org/abs/2611.16323

`q2 · i?` · `associational · r2`

Numerical graph-alignment analysis comparing DKT-derived relation matrices with semantic cosine-similarity matrices over trimmed text-linked ASSISTments KC sets; the highest-Pearson configuration reaches "Pearson 0.0894 and top-10% edge overlap 0.1571" on ASSISTments 2012. Correlations are descriptive, with no inferential testing.

> "ASSISTments 2012 is highest: embed_english_v3.0 with Pipeline 3 reaches Pearson 0.0894 and top-10% edge overlap 0.1571."

## Discussion


## Related Claims
- [A non-text KC co-exposure matrix aligns more strongly with the DKT-derived graph than the strongest semantic configuration on ASSISTments 2009 and 2012](co-exposure-beats-semantic-alignment-dkt.md) — related
- [Merging semantically similar LLM-generated KC labels at a cosine similarity threshold of 0.8 significantly improves RMSE over the vanilla simulated textbook approach](cosine-similarity-merging-improves-llm-kc-model.md) — related
- [In the full-data setting, no validation-selected semantic configuration exceeds baseline DKT test AUC on any evaluated dataset](semantic-initialization-no-fulldata-auc-gain.md) — related
- [KC merge threshold trades model size against fit: thresholds 0.9, 0.8, and 0.7 yield 511, 428, and 273 KCs with RMSE 0.4264, 0.4259, and 0.4270](kc-merge-threshold-rmse-tradeoff.md) — related
- [Using text embeddings to redefine the knowledge-component space improves downstream DKT on ASSISTments 2012 and 2017 but not on ASSISTments 2009.](embedding-derived-kc-reorganization-improves-dkt.md) — related
- [Settings maximizing structural agreement with the manual taxonomy do not coincide with the best downstream DKT settings.](structural-agreement-and-dkt-optimum-mismatch.md) — related
