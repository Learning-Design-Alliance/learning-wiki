---
type: claim
title: SINKT significantly outperforms 12 existing transductive KT models across four real-world datasets on both accuracy and AUC
description: SINKT significantly outperforms 12 existing transductive KT models across four real-world datasets on both accuracy and AUC
id: sinkt-outperforms-transductive-kt-baselines
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
sources:
  - id: fu-et-al-2024
    title: Fu et al. 2024
    q: 3
    i: "?"
    kind: design
    rigour: 2
---

# SINKT significantly outperforms 12 existing transductive KT models across four real-world datasets on both accuracy and AUC

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q3`
> **Currency** · no dated study recorded · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i?` In a four-dataset comparison against 12 baselines, SINKT achieves the best accuracy and AUC on every dataset and metric. [→ Fu et al. 2024](#fu-et-al-2024)

## Evidence

### Fu et al. 2024

Lingyue Fu, Hao Guan, Kounianhua Du, Jianghao Lin, Wei Xia, Weinan Zhang, Ruiming Tang, Yasheng Wang, and Yong Yu. 2024. SINKT: A Structure-Aware Inductive Knowledge Tracing Model with Large Language Model. In Proceedings of the 33rd ACM International Conference on Information and Knowledge Management (CIKM '24). https://doi.org/10.1145/3627673.3679760

`q3 · i?` · `design · r2`

Overall performance experiment (RQ1, Table 2) comparing SINKT-BERT and SINKT-Vicuna with 12 baselines on ASSIST09, ASSIST12, Junyi and Programming using Accuracy and AUC. The results section reports that "SINKT significantly outperforms all comparative methods across all datasets and evaluation metrics", with starred t-test significance for most wins.

> "SINKT significantly outperforms all comparative methods across all datasets and evaluation metrics. This superior performance indicates that SINKT provides more precise representations of concepts and questions, as well as a more accurate estimation of students' knowledge states."

## Discussion


## Related Claims
- [Under data sparsity, SINKT's performance declines more gradually than baselines as training students decrease](sinkt-cold-start-gradual-decline.md) — a narrower finding that bears on this claim
- [SINKT predicts responses to newly added, unseen questions better than existing KT models on the inductive KT task](sinkt-inductive-kt-unseen-questions.md) — a narrower finding that bears on this claim
- [LT-MKT achieves the best performance across all four datasets and all three evaluation metrics against eleven KT baselines](lt-mkt-outperforms-kt-baselines-four-datasets.md) — related
- [CSG-KT significantly outperforms classical, graph-based and SOTA knowledge tracing baselines across four real-world datasets](csg-kt-outperforms-kt-baselines.md) — related
- [AKT outperforms existing knowledge tracing methods on benchmark datasets in predicting future learner responses](akt-outperforms-kt-baselines-auc-benchmarks.md) — related
- [SINKT performs best with two graph encoder layers and a 256-dimensional representation](sinkt-hyperparameter-layer-two-dimension-256.md) — related
- [GRATE outperforms state-of-the-art knowledge tracing baselines in student performance prediction on three real-world datasets](grate-outperforms-kt-baselines-performance-prediction.md) — related
