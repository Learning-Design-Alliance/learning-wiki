---
type: claim
title: KT models with lower default performance gain the most from KCQRL, reaching near-SOTA performance
description: KT models with lower default performance gain the most from KCQRL, reaching near-SOTA performance
id: kcqrl-largest-gains-low-performing-kt-models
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

# KT models with lower default performance gain the most from KCQRL, reaching near-SOTA performance

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Performance gains from KCQRL are particularly large for KT models with lower default performance, helping even low-performing models reach near-SOTA performance. [→ Ozyurt 2025](#ozyurt-2025)

## Evidence

### Ozyurt 2025

Ozyurt, Y., Feuerriegel, S., and Sachan, M. (2025). Automated Knowledge Concept Annotation and Question Representation Learning for Knowledge Tracing. Preprint. Under review. https://arxiv.org/abs/2410.01727

`q2 · i?` · `causal · r2`

Main benchmark results (Table 2; 15 KT models, two datasets): the article reports that 'the performance gains from our KCQRL framework are particularly large' for models with lower default performance, helping them reach near-SOTA performance.

> "For KT models that with lower default performance, the performance gains from our KCQRL framework are particularly large. Interestingly, this helps even low-performing KT models to reach near-SOTA performance when provided with semantically rich inputs from our framework."

## Discussion


## Related Claims
- [Kcqrl Consistent Auc Gains Across 15 Kt Models](kcqrl-consistent-auc-gains-across-15-kt-models.md)
- [KCQRL's prediction gains tend to be larger when fewer students are available for training](kcqrl-larger-gains-small-student-settings.md) — related
- [Both contrastive training of question embeddings and the custom CL loss components drive KCQRL's gains over default and baseline embeddings](cl-training-and-custom-loss-drive-kcqrl-gains.md) — related
