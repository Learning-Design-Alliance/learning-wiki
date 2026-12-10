---
type: claim
title: "The half-life term in the HLR loss function is critical: removing it more than doubles prediction error"
description: "The half-life term in the HLR loss function is critical: removing it more than doubles prediction error"
id: hlr-half-life-loss-term-critical
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-04
evidence_strength: moderate
newest_evidence: 2016
recheck_by: 2019
sources:
  - id: settles-and-meeder-2016
    resource: "https://github.com/duolingo/halflife-regression"
    title: "Burr Settles and Brendan Meeder. (2016). A Trainable Spaced Repetition Model for Language Learning. Proceedings of the 54th Annual Meeting of the Association for Computational Linguistics. https://github.com/duolingo/halflife-regression"
    author: Burr Settles and Brendan Meeder
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# The half-life term in the HLR loss function is critical: removing it more than doubles prediction error

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2016 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2019**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Ablating the half-life term from the HLR training objective more than doubles MAE and makes the variants worse than other baselines on at least one metric. [→ Settles and & Meeder 2016](#settles-and-meeder-2016)

## Evidence

### Settles and & Meeder 2016

Burr Settles and Brendan Meeder. (2016). A Trainable Spaced Repetition Model for Language Learning. Proceedings of the 54th Annual Meeting of the Association for Computational Linguistics. https://github.com/duolingo/halflife-regression

`q2 · i?` · `causal · r2`

Ablation analysis within the historical log data evaluation (Table 2): HLR variants without the half-life term (-h) have MAE 0.350 versus 0.128 for full HLR. The article states "MAE more than doubles without it".

> "the h term in the HLR loss function is clearly important: MAE more than doubles without it, and the -h variants are generally worse than the other baselines on at least one metric."

## Discussion


## Related Claims
- [Half-life regression reduces mean absolute error of recall prediction by at least 45% compared to the Leitner algorithm on Duolingo log data](hlr-reduces-mae-45-percent-vs-leitner.md) — related
- [In cross-validated vocabulary-app review logs, memory models that use each item's sequence of past recall probabilities and review gaps predicted recall with about a third of half-life regression's error](review-history-features-cut-recall-prediction-error.md) — related
- [HLR model weights identify systematically challenging linguistic concepts: positive weights for cognates and common words, negative for irregular forms and participles](hlr-weights-reveal-concept-difficulty.md) — related
