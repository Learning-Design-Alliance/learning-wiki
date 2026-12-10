---
type: claim
title: Auxiliary information improves multi-step ahead prediction, especially in the non-accumulative setting
description: Auxiliary information improves multi-step ahead prediction, especially in the non-accumulative setting
id: auxiliary-info-multi-step-prediction-gains
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-01
evidence_strength: moderate
newest_evidence: 2023
recheck_by: 2026
sources:
  - id: liu-et-al-2023
    resource: "https://doi.org/10.52202/075280-1429"
    title: "Zitao Liu, Qiongqiong Liu, Teng Guo, Jiahao Chen, Shuyan Huang, Xiangyu Zhao, Jiliang Tang, Weiqi Luo, Jian Weng. (2023). XES3G5M: A Knowledge Tracing Benchmark Dataset with Auxiliary Information. 37th Conference on Neural Information Processing Systems (NeurIPS 2023) Track on Datasets and Benchmarks. https://doi.org/10.52202/075280-1429"
    author: Zitao Liu, Qiongqiong Liu, Teng Guo, Jiahao Chen, Shuyan Huang, Xiangyu Zhao, Jiliang Tang, Weiqi Luo, Jian Weng
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Auxiliary information improves multi-step ahead prediction, especially in the non-accumulative setting

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person · recheck by 2026: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In multi-step ahead prediction with observed historical interaction percentages varied from 20% to 90%, models with auxiliary information mostly outperform baselines, and improvements are higher for non-accumulative than accumulative prediction. [→ Liu et al. 2023](#liu-et-al-2023)

## Evidence

### Liu et al. 2023

Zitao Liu, Qiongqiong Liu, Teng Guo, Jiahao Chen, Shuyan Huang, Xiangyu Zhao, Jiliang Tang, Weiqi Luo, Jian Weng. (2023). XES3G5M: A Knowledge Tracing Benchmark Dataset with Auxiliary Information. 37th Conference on Neural Information Processing Systems (NeurIPS 2023) Track on Datasets and Benchmarks. https://doi.org/10.52202/075280-1429

`q2 · i?` · `design · r2`

Multi-step ahead prediction experiments following [17], varying observed percentages of historical interaction length from 20% to 90% in 10% steps, using qDKT, simpleKT and AKT with their best fusion configurations. AUC and accuracy rose with more historical interactions in all settings.

> "the majority of AUC and accuracy results of the models with auxiliary information (shown in solid lines) always outperform the baseline models without combining auxiliary information (shown in dotted lines), which indicates that with the limited historical interactions, the auxiliary information of questions provides more beneficial information to accurate the students' performance estimations;"

## Discussion


## Related Claims
- [Augmenting DLKT models with XES3G5M auxiliary information improves AUC, with early fusion performing best](auxiliary-info-early-fusion-improves-kt.md) — related
- [TRACE outperforms LSTM, GNN and XGBoost baselines on grade prediction](trace-outperforms-lstm-gnn-xgboost.md) — related
- [Reasoning with ground-truth auxiliary diagrams consistently outperforms reasoning from the original diagram alone on GeoVAD-Bench](gt-aux-consistently-outperforms-no-aux-geometry.md) — related
- [Course prediction achieves modest classification metrics (F1 0.4432) yet the auxiliary task regularizes representations and improves grade prediction](course-prediction-metrics-auxiliary-task.md) — related
- [KCQRL improves multi-step-ahead prediction in both accumulative and non-accumulative settings, with one reported exception](kcqrl-improves-multi-step-ahead-prediction.md) — a narrower finding that bears on this claim
