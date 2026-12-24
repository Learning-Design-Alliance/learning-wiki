---
type: claim
title: "Personalized meta-learning federated models achieve at least 10% higher AUC than local and global baselines on the FOC and QDS datasets"
description: "Personalized meta-learning federated models achieve at least 10% higher AUC than local and global baselines on the FOC and QDS datasets"
id: meta-learning-personalization-10pt-auc-gain
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-19
evidence_strength: moderate
newest_evidence: 2022
recheck_by: 2025
sources:
  - id: yun-wei-chu-2018
    resource: "https://doi.org/10.1145/3511808.3557108"
    title: "Yun-Wei Chu, Seyyedali Hosseinalipour, Elizabeth Tenorio, Laura Cruz, Kerrie Douglas, Andrew Lan, Christopher Brinton. (2022). Mitigating Biases in Student Performance Prediction via Attention-Based Personalized Federated Learning. Proceedings of the 31st ACM International Conference on Information & Knowledge Management (CIKM '22). [doi:10.1145/3511808.3557108](https://doi.org/10.1145/3511808.3557108)"
    author: Yun-Wei Chu, Seyyedali Hosseinalipour, Elizabeth Tenorio, Laura Cruz, Kerrie Douglas, Andrew Lan, Christopher Brinton
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Personalized meta-learning federated models achieve at least 10% higher AUC than local and global baselines on the FOC and QDS datasets

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2022 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2025**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Most local- and global-based models have at least 10% lower AUC than the personalized models on the FOC and QDS datasets. [→ Yun-Wei Chu 2018](#yun-wei-chu-2018)

## Evidence

### Yun-Wei Chu 2018

Yun-Wei Chu, Seyyedali Hosseinalipour, Elizabeth Tenorio, Laura Cruz, Kerrie Douglas, Andrew Lan, Christopher Brinton. (2022). Mitigating Biases in Student Performance Prediction via Attention-Based Personalized Federated Learning. Proceedings of the 31st ACM International Conference on Information & Knowledge Management (CIKM '22). [doi:10.1145/3511808.3557108](https://doi.org/10.1145/3511808.3557108)

`q2 · i?` · `design · r2`

Comparative evaluation across three edX course datasets (Tables 3-5) grouping students by gender, continent, and age; the article reports the personalized models' AUC advantage, noting the performance of personalized models is possibly limited in the MOSFETs dataset by its overall smaller size.

> "Across Tables 3, 4, and 5, we see that most local- and global-based models have at least 10% lower AUC than the personalized models on the FOC and QDS datasets."

## Discussion


## Related Claims
- [A centralized global model performs better on larger subgroups, indicating it may ignore minorities](centralized-model-favors-majority-subgroups.md) — related
- [A personalized federated model predicted student performance better than the data-quality-weighted FedIRT baseline in every subgroup compared in the main tables, by about 4 AUC points on average](meta-learning-beats-fedirt-by-5pt.md) — related
- [Federated learning algorithms showed strong potential to outperform centralized learning models on most of five learner-state detection benchmarks](federated-outperformed-centralized-learner-state-detection.md) — related
