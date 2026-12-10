---
type: claim
title: For mastery decisions, the choice whether to use response times is more consequential than the choice whether to use a learner model.
description: For mastery decisions, the choice whether to use response times is more consequential than the choice whether to use a learner model.
id: response-times-more-consequential-than-model-choice
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2018
sources:
  - id: radek-pelanek-and-jiˇrı-ˇrihak-2018
    resource: "https://github.com/adaptive-learning/umap2017-mastery"
    title: "Radek Pel´anek and Jiˇr´ı ˇRih´ak. (2018). Analysis and Design of Mastery Learning Criteria. https://github.com/adaptive-learning/umap2017-mastery"
    author: Radek Pel´anek and Jiˇr´ı ˇRih´ak
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# For mastery decisions, the choice whether to use response times is more consequential than the choice whether to use a learner model.

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2018 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` In real data from an adaptive arithmetic practice system, changing the input data (using or not using response times) changes learners' skill estimates nontrivially, whereas changing the modeling approach (EMA vs. a logistic model) changes them only slightly. [→ Radek Pel´anek and Jiˇr´ı ˇRih´ak 2018](#radek-pel-anek-and-jir-rih-ak-2018)

## Evidence

### Radek Pel´anek and Jiˇr´ı ˇRih´ak 2018

Radek Pel´anek and Jiˇr´ı ˇRih´ak. (2018). Analysis and Design of Mastery Learning Criteria. https://github.com/adaptive-learning/umap2017-mastery

`q2 · i?` · `associational · r2`

Agreement analysis of real data from the MatMat adaptive arithmetic practice system, comparing Spearman correlations of final skill estimates among four variants (EMA, EMA+T, logistic model M, M+T) across knowledge components. Using response times was "more consequential than the decision whether to use a learner model".

> "From this analysis we cannot say which approach is the right one for mastery decisions, but we see that the decision whether to use response times is more consequential than the decision whether to use a learner model."

## Discussion


## Related Claims
- [Bkt No Significant Improvement Over Ncc](bkt-no-significant-improvement-over-ncc.md)
- [A tuned exponential moving average criterion can imitate LogisticHMM decisions, but its parameters lack clear interpretation](ema-imitates-logistichmm-parameters-opaque.md) — related
- [The extended EMA mastery criterion works in stable fashion across a wide range of exercises and domains in the Umíme system.](extended-ema-robust-across-exercises.md) — related
- [For real arithmetic practice data, the impact of using response times in skill estimation is larger than the impact of using a learner model](response-times-matter-more-than-learner-model.md) — possibly the same claim (merge candidate)
- [For difficult knowledge components in real grammar-practice data, the effort-score analysis suggests a mastery threshold of 0.95 is a reasonable compromise](threshold-0-95-reasonable-compromise.md) — related
