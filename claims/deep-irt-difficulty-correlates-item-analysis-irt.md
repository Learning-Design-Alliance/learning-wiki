---
type: claim
title: Deep-IRT difficulty estimates correlate with item analysis and IRT difficulty estimates on a secondary mathematics dataset
description: Deep-IRT difficulty estimates correlate with item analysis and IRT difficulty estimates on a secondary mathematics dataset
id: deep-irt-difficulty-correlates-item-analysis-irt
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
    i: 3
    kind: design
    rigour: 2
---

# Deep-IRT difficulty estimates correlate with item analysis and IRT difficulty estimates on a secondary mathematics dataset

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2` · `i3` large
> **Currency** · newest study 2019 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2022**: tool and model accuracy changes quickly

## Subclaims
`q2 i3` On the FSAI-F1toF3 data, the Pearson correlation between item analysis difficulty and Deep-IRT difficulty is 0.56, indicating alignment with traditional difficulty estimation methods. [→ Yeung 2019](#yeung-2019)

## Evidence

### Yeung 2019

Chun-Kit Yeung. (2019). Deep-IRT: Make Deep Learning Based Knowledge Tracing Explainable Using Item Response Theory. arXiv:1904.11738v1 [cs.LG]. https://arxiv.org/abs/1904.11738v1

`q2 · i3` · `design · r2`

Correlational analysis comparing difficulty estimates from five sources on 131 questions in five skills of the FSAI-F1toF3 dataset (Figure 3 pairs plot). The printed Pearson correlation between item analysis and Deep-IRT difficulty is r = 0.56, while item analysis and IRT difficulty correlate at r = 0.96.

> "For example, the Pearson correlation between the diﬃ- culty level from the item analysis model and the IRT model is 0.96, while the Pearson correlation between the item anal- ysis model and the Deep-IRT model is 0.56."

## Discussion


## Related Claims
- [Publisher Difficulty Weakly Correlated Deep Irt](publisher-difficulty-weakly-correlated-deep-irt.md)
- [Adding LLM-extracted pedagogical features raises difficulty-prediction correlation from about 0.68 to about 0.78 over embeddings and traditional features](llm-pedagogical-features-drive-difficulty-gain.md) — related
- [Models with similar rank correlations differ substantially in estimating difficulty magnitude (RMSE and MAE)](llm-difficulty-magnitude-error-varies-across-models.md) — related
- [Zero-shot LLaSA difficulty estimates show a high correlation with the regressed IRT curve derived from student question-solving records](zeroshot-llasa-correlates-irt-difficulty.md) — related
- [Deep-IRT and DKVMN show no significant performance difference on most of five knowledge tracing datasets](deep-irt-dkvmn-no-significant-performance-difference.md) — related
