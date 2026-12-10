---
type: claim
title: "Both contrastive training of question embeddings and the custom CL loss components drive KCQRL's gains over default and baseline embeddings"
description: "Both contrastive training of question embeddings and the custom CL loss components drive KCQRL's gains over default and baseline embeddings"
id: cl-training-and-custom-loss-drive-kcqrl-gains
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
    kind: design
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

# Both contrastive training of question embeddings and the custom CL loss components drive KCQRL's gains over default and baseline embeddings

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Baseline embeddings without CL training mostly beat default random initialization, and KCQRL's CL-trained embeddings are consistently better than those baseline embeddings. [→ Ozyurt 2025](#ozyurt-2025)
`q2 i?` The custom CL loss with false negative elimination and solution-step representation learning outperforms a standard CL loss, with the combination of both being best. [→ Ozyurt 2025 (2)](#ozyurt-2025-2)

## Evidence

### Ozyurt 2025

Ozyurt, Y., Feuerriegel, S., and Sachan, M. (2025). Automated Knowledge Concept Annotation and Question Representation Learning for Knowledge Tracing. Preprint. Under review. https://arxiv.org/abs/2410.01727

`q2 · i?` · `design · r2`

Ablation (Fig. 6) comparing KCQRL embeddings against five no-CL baseline embeddings from the same LLM encoder across training set sizes; 'our KCQRL is consistently better than the baseline embeddings', while baseline embeddings mostly beat the default random initialization.

> "Further, our KCQRL is consistently better than the baseline embeddings, which highlights the benefit of domain-specific representation learning."

### Ozyurt 2025 (2)

Ozyurt, Y., Feuerriegel, S., and Sachan, M. (2025). Automated Knowledge Concept Annotation and Question Representation Learning for Knowledge Tracing. Preprint. Under review. https://arxiv.org/abs/2410.01727

`q2 · i?` · `design · r2`

CL-loss ablation (Fig. 7) testing false negative elimination and solution-step representation learning separately and combined across training set sizes; the article concludes its 'custom CL loss outperforms the standard CL loss by a clear margin'.

> "but the combination of both is best. Takeaway: Our custom CL loss outperforms the standard CL loss by a clear margin."

## Discussion


## Related Claims
- [KCQRL consistently improves AUC across 15 KT models on two math datasets and raises the state-of-the-art performance on both](kcqrl-consistent-auc-gains-across-15-kt-models.md) — related
- [KCQRL's prediction gains tend to be larger when fewer students are available for training](kcqrl-larger-gains-small-student-settings.md) — related
- [KT models with lower default performance gain the most from KCQRL, reaching near-SOTA performance](kcqrl-largest-gains-low-performing-kt-models.md) — related
