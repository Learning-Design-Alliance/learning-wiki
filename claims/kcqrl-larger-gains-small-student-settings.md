---
type: claim
title: "KCQRL's prediction gains tend to be larger when fewer students are available for training"
description: "KCQRL's prediction gains tend to be larger when fewer students are available for training"
id: kcqrl-larger-gains-small-student-settings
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
---

# KCQRL's prediction gains tend to be larger when fewer students are available for training

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Across varying training set sizes, the performance gain from KCQRL tends to be larger in small-student settings; AKT on Eedi improves by +4 AUC with only 5% of students available for training. [→ Ozyurt 2025](#ozyurt-2025)

## Evidence

### Ozyurt 2025

Ozyurt, Y., Feuerriegel, S., and Sachan, M. (2025). Automated Knowledge Concept Annotation and Question Representation Learning for Knowledge Tracing. Preprint. Under review. https://arxiv.org/abs/2410.01727

`q2 · i?` · `causal · r2`

Sensitivity analysis (Fig. 3) varying the percentage of students in the training data for AKT and DKT on both datasets; AKT on Eedi 'improves by +4 AUC even when only 5 % of the actual number of students are available for training'.

> "the performance gain from our framework tends to be larger for small-student settings. For instance, the performance of AKT on Eedi improves by +4 AUC even when only 5 % of the actual number of students are available for training."

## Discussion


## Related Claims
- [Both contrastive training of question embeddings and the custom CL loss components drive KCQRL's gains over default and baseline embeddings](cl-training-and-custom-loss-drive-kcqrl-gains.md) — related
- [KCQRL consistently improves AUC across 15 KT models on two math datasets and raises the state-of-the-art performance on both](kcqrl-consistent-auc-gains-across-15-kt-models.md) — related
- [KT models with lower default performance gain the most from KCQRL, reaching near-SOTA performance](kcqrl-largest-gains-low-performing-kt-models.md) — related
