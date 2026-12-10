---
type: claim
title: Publisher difficulty ratings are only weakly correlated with Deep-IRT difficulty estimates
description: Publisher difficulty ratings are only weakly correlated with Deep-IRT difficulty estimates
id: publisher-difficulty-weakly-correlated-deep-irt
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
    i: 0
    kind: design
    rigour: 2
---

# Publisher difficulty ratings are only weakly correlated with Deep-IRT difficulty estimates

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2` · `i0` negligible
> **Currency** · newest study 2019 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2022**: tool and model accuracy changes quickly

## Subclaims
`q2 i0` Publisher-provided difficulty is weakly correlated with Deep-IRT difficulty (0.08), though moderately correlated with item analysis (0.40) and IRT (0.39) difficulty. [→ Yeung 2019](#yeung-2019)

## Evidence

### Yeung 2019

Chun-Kit Yeung. (2019). Deep-IRT: Make Deep Learning Based Knowledge Tracing Explainable Using Item Response Theory. arXiv:1904.11738v1 [cs.LG]. https://arxiv.org/abs/1904.11738v1

`q2 · i0` · `design · r2`

Same correlational pairs-plot analysis on the FSAI-F1toF3 subset; publisher difficulty (easy/medium/hard ratings) was 'weakly correlated to the one obtained from the Deep-IRT model (0.08)' but moderately correlated with item analysis (0.40) and IRT (0.39).

> "the diﬃculty level provided by the publisher is moderately correlated to the one obtained from the item analysis model (0.40) and the IRT model (0.39), but weakly correlated to the one obtained from the Deep-IRT model (0.08)."

## Discussion


## Related Claims
- [Deep Irt Difficulty Correlates Item Analysis Irt](deep-irt-difficulty-correlates-item-analysis-irt.md)
- [Models with similar rank correlations differ substantially in estimating difficulty magnitude (RMSE and MAE)](llm-difficulty-magnitude-error-varies-across-models.md) — related
- [Zero-shot LLaSA difficulty estimates show a high correlation with the regressed IRT curve derived from student question-solving records](zeroshot-llasa-correlates-irt-difficulty.md) — related
- [Panel ratings track item difficulty strongly in five dental disciplines but weakly in prosthodontics and moderately in orofacial medicine](angoff-rating-item-difficulty-discipline-variation.md) — a broader claim this one bears on
- [Faculty members' predictions of multiple-choice item difficulty are only weakly correlated with actual student scores, with correct difficulty estimates on 48% of items](faculty-item-difficulty-prediction-weak.md) — a broader claim this one bears on
- [R2DE estimates the IRT difficulty and discrimination of unseen multiple-choice questions from text with a relative MAE of 6.39% and 9.4% respectively](r2de-latent-trait-estimation-accuracy.md) — related
