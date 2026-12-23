---
type: claim
title: Under reduced behavioral data, semantic initialization improves test AUC at eight of nine nested sample sizes on ASSISTments 2017, with weak or unstable effects on 2009 and 2012
description: Under reduced behavioral data, semantic initialization improves test AUC at eight of nine nested sample sizes on ASSISTments 2017, with weak or unstable effects on 2009 and 2012
id: semantic-initialization-reduced-data-2017-gain
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: mixed
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: karbasi-et-al-2026
    resource: "https://arxiv.org/abs/2611.16323"
    title: "Kia Karbasi, Mahdi Saiedi, Kevin Hong, Gregory Pottie. (2026). Does Deep Knowledge Tracing Learn Semantic Relations Between Knowledge Components?. https://arxiv.org/abs/2611.16323"
    author: Kia Karbasi, Mahdi Saiedi, Kevin Hong, Gregory Pottie
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Under reduced behavioral data, semantic initialization improves test AUC at eight of nine nested sample sizes on ASSISTments 2017, with weak or unstable effects on 2009 and 2012

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In nested-subsampling experiments at 10% to 90% of each trimmed dataset, the pretrained condition improves test AUC at eight of nine nested sample sizes on ASSISTments 2017 with a mean gain of approximately 0.01 AUC, while effects on ASSISTments 2009 and 2012 are weak or unstable. [→ Karbasi et al. 2026](#karbasi-et-al-2026)

## Evidence

### Karbasi et al. 2026

Kia Karbasi, Mahdi Saiedi, Kevin Hong, Gregory Pottie. (2026). Does Deep Knowledge Tracing Learn Semantic Relations Between Knowledge Components?. https://arxiv.org/abs/2611.16323

`q2 · i?` · `causal · r2`

Reduced-data experiments using nested subsamples of each trimmed text-linked dataset: on ASSISTments 2017 the pretrained condition "improves test AUC at eight of nine nested sample sizes" with a mean gain of approximately 0.01 AUC; 2009 and 2012 effects were weak or unstable.

> "The most favorable dataset is ASSISTments 2017, for which the pretrained condition improves test AUC at eight of nine nested sample sizes and yields a mean gain of approximately 0.01 AUC."

## Discussion


## Related Claims
- [In the full-data setting, no validation-selected semantic configuration exceeds baseline DKT test AUC on any evaluated dataset](semantic-initialization-no-fulldata-auc-gain.md) — related
- [Which knowledge-tracing model predicts learner performance best depends on the data, with logistic regression leading on smaller datasets and very long learner histories and deep knowledge tracing on large or sequential ones](knowledge-tracing-model-choice-depends-on-dataset.md) — related
- [Meta-behavioral pattern extraction outperforms knowledge-concept-based collaborative extraction, which fails to consistently boost performance due to data sparsity](meta-behavioral-extraction-beats-kc-based-variants.md) — related
- [Initializing Deep Knowledge Tracing with pretrained semantic representations does not consistently improve performance over standard sparse baselines.](dkt-semantic-initialization-no-benefit.md) — reports the opposite
