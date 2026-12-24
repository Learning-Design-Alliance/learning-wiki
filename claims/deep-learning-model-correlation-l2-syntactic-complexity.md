---
type: claim
title: The proposed deep learning model achieves a Pearson correlation of 0.923 with human expert syntactic complexity ratings, outperforming rule-based (L2SCA) and baseline neural approaches
description: The proposed deep learning model achieves a Pearson correlation of 0.923 with human expert syntactic complexity ratings, outperforming rule-based (L2SCA) and baseline neural approaches
id: deep-learning-model-correlation-l2-syntactic-complexity
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: yongming-wang-huan-zhao-2026
    resource: "https://doi.org/10.1038/s41598-026-53282-0"
    title: "Yongming Wang & Huan Zhao. (2026). A deep learning-based model for automatic syntactic complexity assessment in L2 English writing: development and pedagogical application. Scientific Reports. https://doi.org/10.1038/s41598-026-53282-0"
    author: "Yongming Wang & Huan Zhao"
    q: 3
    i: "?"
    kind: design
    rigour: 2
  - id: yongming-wang-huan-zhao-2026-2
    resource: "https://doi.org/10.1038/s41598-026-53282-0"
    title: "Yongming Wang & Huan Zhao. (2026). A deep learning-based model for automatic syntactic complexity assessment in L2 English writing: development and pedagogical application. Scientific Reports. https://doi.org/10.1038/s41598-026-53282-0"
    author: "Yongming Wang & Huan Zhao"
    q: 3
    i: "?"
    kind: design
    rigour: 2
---

# The proposed deep learning model achieves a Pearson correlation of 0.923 with human expert syntactic complexity ratings, outperforming rule-based (L2SCA) and baseline neural approaches

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q3 i?` The full model correlates 0.923 with human annotations on the held-out test set, a relative improvement of 29.6% over L2SCA. [→ Yongming Wang & Huan Zhao 2026](#yongming-wang-huan-zhao-2026)
`q3 i?` Performance differences between the full model and the strongest baseline (BERT + BiLSTM) reached significance (p < 0.01) across all dimensions. [→ Yongming Wang & Huan Zhao 2026 (2)](#yongming-wang-huan-zhao-2026-2)

## Evidence

### Yongming Wang & Huan Zhao 2026

Yongming Wang & Huan Zhao. (2026). A deep learning-based model for automatic syntactic complexity assessment in L2 English writing: development and pedagogical application. Scientific Reports. https://doi.org/10.1038/s41598-026-53282-0

`q3 · i?` · `design · r2`

Held-out test-set evaluation (Table 4) comparing the proposed model against L2SCA, BiLSTM, BERT-base, RoBERTa-base and BERT+BiLSTM baselines; the full model reached "a correlation coefficient of 0.923 with human annotations", the best overall RMSE (0.358) and dimension r values (0.931 length, 0.908 subordination, 0.930 diversity).

> "Our full model achieves a correlation coefficient of 0.923 with human annotations, representing a relative improvement of 29.6% over L2SCA."

### Yongming Wang & Huan Zhao 2026 (2)

Yongming Wang & Huan Zhao. (2026). A deep learning-based model for automatic syntactic complexity assessment in L2 English writing: development and pedagogical application. Scientific Reports. https://doi.org/10.1038/s41598-026-53282-0

`q3 · i?` · `design · r2`

Paired bootstrap tests with 1000 resamples on the test set assessed significance of model-vs-baseline differences; differences against BERT + BiLSTM "reached significance (p < 0.01" with a 95% CI of [0.031, 0.057] for the Pearson r difference, across all complexity dimensions.

> "Performance differences between our model and the strongest baseline (BERT + BiLSTM) reached significance (p < 0.01, 95% CI for Pearson r difference: [0.031, 0.057]) across all dimensions."

## Discussion


## Related Claims
- [Model performance is stable under five-fold cross-validation (mean r = 0.918) but degrades modestly on unseen academic genres (r = 0.891), with L1 generalization untested](cross-validation-stability-cross-domain-degradation.md) — related
- [NLP models in LA studies typically reach moderate agreement (mean Cohen's kappa 0.54) and mean accuracy 0.79, with deep learning models outperforming others in most studies from 2021 onward](nlp-la-performance-kappa-accuracy-benchmarks.md) — a broader claim this one bears on
- [The underlying sentence similarity algorithm achieves Pearson correlations of 0.8753 for word similarity and 0.8794 for sentence similarity against benchmarks](sentence-similarity-benchmark-correlations.md) — related
