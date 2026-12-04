---
type: claim
title: "Half-life regression reduces mean absolute error of recall prediction by at least 45% compared to the Leitner algorithm on Duolingo log data"
description: "Half-life regression reduces mean absolute error of recall prediction by at least 45% compared to the Leitner algorithm on Duolingo log data"
id: hlr-reduces-mae-45-percent-vs-leitner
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

# Half-life regression reduces mean absolute error of recall prediction by at least 45% compared to the Leitner algorithm on Duolingo log data

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2016 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2019**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On 12.9 million historical student-word practice traces, the top two HLR variants reduce MAE compared to Leitner by at least 45%. [→ Settles and & Meeder 2016](#settles-and-meeder-2016)

## Evidence

### Settles and & Meeder 2016

Burr Settles and Brendan Meeder. (2016). A Trainable Spaced Repetition Model for Language Learning. Proceedings of the 54th Annual Meeting of the Association for Computational Linguistics. https://github.com/duolingo/halflife-regression

`q2 · i?` · `causal · r2`

Evaluation on two weeks of Duolingo historical log data containing 12.9 million student-word lesson and practice session traces, using 90% for training and 10% for testing. The article reports that HLR variants "reduce MAE compared to Leitner by least 45%" (HLR MAE 0.128 vs Leitner 0.235 in Table 2).

> "However, the top two HLR variants are not far behind, and they also reduce MAE compared to Leitner by least 45%."

## Discussion


## Related Claims
- [The half-life term in the HLR loss function is critical: removing it more than doubles prediction error](hlr-half-life-loss-term-critical.md) — related
- [In cross-validated vocabulary-app review logs, memory models that use each item's sequence of past recall probabilities and review gaps predicted recall with about a third of half-life regression's error](review-history-features-cut-recall-prediction-error.md) — related
- [In vocabulary-app review logs, a memory model that tracks each item's review history predicted memory half-life after a review with less error than half-life regression](review-history-model-predicts-half-life-better-than-hlr.md) — related
- [Replacing Leitner with HLR in production slightly increased overall activity and lessons but significantly decreased practice-session retention](hlr-vs-leitner-experiment-practice-decrease.md) — related
- [HLR model weights identify systematically challenging linguistic concepts: positive weights for cognates and common words, negative for irregular forms and participles](hlr-weights-reveal-concept-difficulty.md) — related
