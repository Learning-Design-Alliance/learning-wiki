---
type: claim
title: Deep-IRT and DKVMN show no significant performance difference on most of five knowledge tracing datasets
description: Deep-IRT and DKVMN show no significant performance difference on most of five knowledge tracing datasets
id: deep-irt-dkvmn-no-significant-performance-difference
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2019
recheck_by: 2022
sources:
  - id: yeung-2019
    resource: "https://arxiv.org/abs/1904.11738v1"
    title: "Chun-Kit Yeung. (2019). Deep-IRT: Make Deep Learning Based Knowledge Tracing Explainable Using Item Response Theory. arXiv:1904.11738v1 [cs.LG]. https://arxiv.org/abs/1904.11738v1"
    author: Chun-Kit Yeung
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: yeung-2019-2
    resource: "https://arxiv.org/abs/1904.11738v1"
    title: "Chun-Kit Yeung. (2019). Deep-IRT: Make Deep Learning Based Knowledge Tracing Explainable Using Item Response Theory. arXiv:1904.11738v1 [cs.LG]. https://arxiv.org/abs/1904.11738v1"
    author: Chun-Kit Yeung
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Deep-IRT and DKVMN show no significant performance difference on most of five knowledge tracing datasets

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2019 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2022**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Two-tailed independent t-tests between the Deep-IRT and DKVMN models found the performance difference not significant for the majority of the five datasets. [→ Yeung 2019](#yeung-2019)
`q2 i?` Across the five datasets, the DKT, DKVMN and Deep-IRT models have a similar performance on AUC, accuracy and loss. [→ Yeung 2019 (2)](#yeung-2019-2)

## Evidence

### Yeung 2019

Chun-Kit Yeung. (2019). Deep-IRT: Make Deep Learning Based Knowledge Tracing Explainable Using Item Response Theory. arXiv:1904.11738v1 [cs.LG]. https://arxiv.org/abs/1904.11738v1

`q2 · i?` · `design · r2`

Model-evaluation experiment on five knowledge tracing datasets (Table 2). The authors 'conduct two-tailed independent t-tests on each dataset and each evaluation measure between the' two models and 'found that the diﬀerence between their performance is not signiﬁcant for majority of the datasets.'

> "We found that the diﬀerence between their performance is not signiﬁcant for majority of the datasets."

### Yeung 2019 (2)

Chun-Kit Yeung. (2019). Deep-IRT: Make Deep Learning Based Knowledge Tracing Explainable Using Item Response Theory. arXiv:1904.11738v1 [cs.LG]. https://arxiv.org/abs/1904.11738v1

`q2 · i?` · `design · r2`

Same five-dataset evaluation reporting AUC, accuracy and cross-entropy loss over 5 training trials; per-dataset winners varied, and the article concludes that the 'DKT, DKVMN and Deep-IRT models have a similar performance.'

> "All in all, the DKT, DKVMN and Deep-IRT models have a similar performance."

## Discussion


## Related Claims
- [SBRKT achieves the highest AUC on several knowledge tracing benchmarks and ranks second on the others, despite sparse discrete representations](sbrkt-auc-vs-baselines.md) — related
- [Deep-IRT difficulty estimates correlate with item analysis and IRT difficulty estimates on a secondary mathematics dataset](deep-irt-difficulty-correlates-item-analysis-irt.md) — related
