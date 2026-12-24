---
type: claim
title: "Adaptive G-UKT had the highest AUC of the knowledge tracing models compared on four benchmark datasets, but only its gain on the dense dataset was large"
description: "Adaptive G-UKT had the highest AUC of the knowledge tracing models compared on four benchmark datasets, but only its gain on the dense dataset was large"
id: adaptive-g-ukt-competitive-performance-sparse-regimes
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-09-25
evidence_strength: weak
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: jia-nan-2026
    resource: "https://doi.org/10.1038/s41598-026-50711-y"
    title: "Jia Nan, Su Weitao, Xian Junrui, Zou Shijia, Xia Yixue. (2026). Adaptive G-UKT: a unified probabilistic framework for knowledge tracing via adaptive graph topology learning and uncertainty-aware Gaussian embeddings. Scientific Reports. https://doi.org/10.1038/s41598-026-50711-y"
    author: Jia Nan, Su Weitao, Xian Junrui, Zou Shijia, Xia Yixue
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Adaptive G-UKT had the highest AUC of the knowledge tracing models compared on four benchmark datasets, but only its gain on the dense dataset was large

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Adaptive G-UKT had the highest AUC on all four benchmark datasets; its lead over UKT, the closest earlier model, was 4.99 points on the dense AS2009 dataset and 0.04 to 0.20 points on the other three, including the sparse NIPS34 dataset. [→ Jia Nan 2026](#jia-nan-2026)

## Evidence

### Jia Nan 2026

Jia Nan, Su Weitao, Xian Junrui, Zou Shijia, Xia Yixue. (2026). Adaptive G-UKT: a unified probabilistic framework for knowledge tracing via adaptive graph topology learning and uncertainty-aware Gaussian embeddings. Scientific Reports. https://doi.org/10.1038/s41598-026-50711-y

`q2 · i?` · `design · r2`

Benchmark comparison with eight earlier knowledge tracing models on four datasets (Table 3). AUC for Adaptive G-UKT against UKT was 90.62 and 85.63 on AS2009 (long, dense sequences), 93.37 and 93.20 on AL2005, 81.82 and 81.78 on BD2006, and 80.55 and 80.35 on NIPS34 (short, sparse sequences). The authors' summary says the advantage is greatest in sparse data, but their table shows the large gain on the dense dataset. No significance test is reported.

> "The results demonstrate that Adaptive G-UKT establishes competitive state-of-the-art performance, particularly under sparse observation regimes."

## Discussion

## Related Claims

- [Which knowledge-tracing model predicts learner performance best depends on the data, with logistic regression leading on smaller datasets and very long learner histories and deep knowledge tracing on large or sequential ones](knowledge-tracing-model-choice-depends-on-dataset.md) — the general claim this finding bears on, with the studies behind it
- [Visualization analysis indicates the learned graph topology recovers interpretable relational structures such as modular node clusters and directed dependency hierarchies](adaptive-g-ukt-learned-topology-interpretable.md) — related
- [The authors of one knowledge tracing model argue that most deep sequential models treat concepts as isolated and give point estimates, which limits them when data are sparse or noisy](kt-encoders-entity-isolated-deterministic-limits.md) — related
- [Maintenance and generalization evidence is sparse: five of nine studies had no maintenance data, and only one study reported generalization results](tcsm-sparse-maintenance-generalization.md) — related
- [SPARFA-B recovered interpretable concept factors from real-world Grade 8 Earth science responses with only 13.5% of graded learner-question responses observed](sparfa-b-earth-science-real-data-demonstration.md) — related
