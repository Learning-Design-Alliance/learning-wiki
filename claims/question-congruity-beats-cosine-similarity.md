---
type: claim
title: Question congruity measures question similarity more effectively than negative cosine distance for clustering-based KC discovery
description: Question congruity measures question similarity more effectively than negative cosine distance for clustering-based KC discovery
id: question-congruity-beats-cosine-similarity
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: wei-2025
    resource: "https://arxiv.org/abs/2505.06469"
    title: "Wei, Yumou; Carvalho, Paulo; Stamper, John. (2025). KCluster: An LLM-based Clustering Approach to Knowledge Component Discovery. https://arxiv.org/abs/2505.06469"
    author: Wei, Yumou; Carvalho, Paulo; Stamper, John
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: wei-2025-2
    resource: "https://arxiv.org/abs/2505.06469"
    title: "Wei, Yumou; Carvalho, Paulo; Stamper, John. (2025). KCluster: An LLM-based Clustering Approach to Knowledge Component Discovery. https://arxiv.org/abs/2505.06469"
    author: Wei, Yumou; Carvalho, Paulo; Stamper, John
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Question congruity measures question similarity more effectively than negative cosine distance for clustering-based KC discovery

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On E-learning 2022, KCluster with question congruity fit student data better than Question-emb with negative cosine distance, with better AIC, BIC, and item-RMSE (t(98) = −2.1145, p = .0370). [→ Wei 2025](#wei-2025)
`q2 i?` On E-learning 2023, KCluster significantly outperformed Question-emb in item-RMSE (t(98) = −18.1487, p < .001), which the authors read as question congruity being superior to negative cosine distance. [→ Wei 2025 (2)](#wei-2025-2)

## Evidence

### Wei 2025

Wei, Yumou; Carvalho, Paulo; Stamper, John. (2025). KCluster: An LLM-based Clustering Approach to Knowledge Component Discovery. https://arxiv.org/abs/2505.06469

`q2 · i?` · `design · r2`

AFM comparison of KCluster versus Question-emb on E-learning 2022: "KCluster fits to the student data better as evidenced by better AIC and BIC scores", plus better item-RMSE (t(98) = −2.1145, p = .0370).

> "Compared to Question-emb, which measures similar questions using the traditional negative cosine distance, KCluster fits to the student data better as evidenced by better AIC and BIC scores, and is likely to predict unseen data more accurately as evidenced by a better item-RMSE (t(98) = −2.1145, p = .0370)."

### Wei 2025 (2)

Wei, Yumou; Carvalho, Paulo; Stamper, John. (2025). KCluster: An LLM-based Clustering Approach to Knowledge Component Discovery. https://arxiv.org/abs/2505.06469

`q2 · i?` · `design · r2`

Same comparison on E-learning 2023: "KCluster significantly outperforms Question-emb in item-RMSE (t(98) = −18.1487, p < .001)", which the authors read as question congruity being superior to negative cosine distance.

> "In addition, KCluster significantly outperforms Question-emb in item-RMSE (t(98) = −18.1487, p < .001), reaffirming our conclusion from E-learning 2022 that question congruity is superior to negative cosine distance in measuring question similarity."

## Discussion


## Related Claims
- [KCluster enables automated difficulty factors assessment: splitting the problematic KC \"11.1 apply evidence\" into four finer KCs improved AFM fit and revealed learning the original model missed](kcluster-automated-dfa-problematic-kc.md) — related
- [KCluster attains the best alignment with expert-designed KC models across three datasets, outperforming concept extraction and embedding baselines on most clustering metrics](kcluster-best-alignment-expert-kc-models.md) — a broader claim this one bears on
- [AFM models built on KCluster-generated Q-matrices predict student responses better than the best expert-designed KC models in both e-learning datasets](kcluster-qmatrix-outperforms-expert-kc-prediction.md) — related
