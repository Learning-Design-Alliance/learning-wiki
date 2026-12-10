---
type: claim
title: KCQRL consistently improves AUC across 15 KT models on two math datasets and raises the state-of-the-art performance on both
description: KCQRL consistently improves AUC across 15 KT models on two math datasets and raises the state-of-the-art performance on both
id: kcqrl-consistent-auc-gains-across-15-kt-models
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: ozyurt-2025
    resource: "https://arxiv.org/abs/2410.01727"
    title: "Ozyurt, Y., Feuerriegel, S., and Sachan, M. (2025). Automated Knowledge Concept Annotation and Question Representation Learning for Knowledge Tracing. Preprint. Under review. https://arxiv.org/abs/2410.01727"
    author: Ozyurt, Y., Feuerriegel, S., and Sachan, M.
    q: 2
    i: "?"
    kind: causal
    rigour: 2
  - id: ozyurt-2025-2
    resource: "https://arxiv.org/abs/2410.01727"
    title: "Ozyurt, Y., Feuerriegel, S., and Sachan, M. (2025). Automated Knowledge Concept Annotation and Question Representation Learning for Knowledge Tracing. Preprint. Under review. https://arxiv.org/abs/2410.01727"
    author: Ozyurt, Y., Feuerriegel, S., and Sachan, M.
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# KCQRL consistently improves AUC across 15 KT models on two math datasets and raises the state-of-the-art performance on both

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Adding KCQRL boosts prediction performance across all 15 tested KT models and both datasets, with relative improvements between 1% and 7%. [→ Ozyurt 2025](#ozyurt-2025)
`q2 i?` KCQRL improves the best state-of-the-art AUC on both datasets: XES3G5M from 82.24 to 83.04 and Eedi from 75.15 to 78.96. [→ Ozyurt 2025 (2)](#ozyurt-2025-2)

## Evidence

### Ozyurt 2025

Ozyurt, Y., Feuerriegel, S., and Sachan, M. (2025). Automated Knowledge Concept Annotation and Question Representation Learning for Knowledge Tracing. Preprint. Under review. https://arxiv.org/abs/2410.01727

`q2 · i?` · `causal · r2`

Benchmark comparison of 15 KT models, each run with and without KCQRL on XES3G5M and Eedi, evaluated by AUC over 5 folds; the article reports relative improvements 'between 1 % to 7 %' for every model and dataset.

> "Our KCQRL framework consis-tently boosts performance across all KT models and across all datasets. The relative improvements range between 1 % to 7 %."

### Ozyurt 2025 (2)

Ozyurt, Y., Feuerriegel, S., and Sachan, M. (2025). Automated Knowledge Concept Annotation and Question Representation Learning for Knowledge Tracing. Preprint. Under review. https://arxiv.org/abs/2410.01727

`q2 · i?` · `design · r2`

Same benchmark (Table 2): the best AUC on each dataset improves — 'For XES3G5M, the AUC increases from 82.24 to 83.04 (+0.80), and, for Eedi, from 75.15 to 78.96 (+3.81)'.

> "Our framework improves the state-of-the-art (SOTA) performance on both datasets. For XES3G5M, the AUC increases from 82.24 to 83.04 (+0.80), and, for Eedi, from 75.15 to 78.96 (+3.81)."

## Discussion


## Related Claims
- [Both contrastive training of question embeddings and the custom CL loss components drive KCQRL's gains over default and baseline embeddings](cl-training-and-custom-loss-drive-kcqrl-gains.md) — related
- [KT models with lower default performance gain the most from KCQRL, reaching near-SOTA performance](kcqrl-largest-gains-low-performing-kt-models.md) — a narrower finding that bears on this claim
- [Meta-behavioral pattern extraction outperforms knowledge-concept-based collaborative extraction, which fails to consistently boost performance due to data sparsity](meta-behavioral-extraction-beats-kc-based-variants.md) — related
- [Injecting MBP-KT's global collaborative information consistently improves KT models across RNN, memory-network, Transformer and state-based backbones](mbp-kt-consistently-improves-kt-backbones.md) — related
- [KCQRL improves multi-step-ahead prediction in both accumulative and non-accumulative settings, with one reported exception](kcqrl-improves-multi-step-ahead-prediction.md) — a narrower finding that bears on this claim
- [KCQRL's prediction gains tend to be larger when fewer students are available for training](kcqrl-larger-gains-small-student-settings.md) — related
