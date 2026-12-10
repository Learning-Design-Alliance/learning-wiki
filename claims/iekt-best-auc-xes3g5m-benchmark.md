---
type: claim
title: Models integrating both question and KC representations outperform KC-only models on XES3G5M, with IEKT achieving the best AUC and accuracy
description: Models integrating both question and KC representations outperform KC-only models on XES3G5M, with IEKT achieving the best AUC and accuracy
id: iekt-best-auc-xes3g5m-benchmark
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

# Models integrating both question and KC representations outperform KC-only models on XES3G5M, with IEKT achieving the best AUC and accuracy

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person · recheck by 2026: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On the XES3G5M benchmark with ID features only, DLKT models integrating question and KC representations (e.g., IEKT, QIKT) mostly outperform models extracting only KC information, and IEKT achieves the best AUC and accuracy. [→ Liu et al. 2023](#liu-et-al-2023)

## Evidence

### Liu et al. 2023

Zitao Liu, Qiongqiong Liu, Teng Guo, Jiahao Chen, Shuyan Huang, Xiangyu Zhao, Jiliang Tang, Weiqi Luo, Jian Weng. (2023). XES3G5M: A Knowledge Tracing Benchmark Dataset with Auxiliary Information. 37th Conference on Neural Information Processing Systems (NeurIPS 2023) Track on Datasets and Benchmarks. https://doi.org/10.52202/075280-1429

`q2 · i?` · `design · r2`

Benchmark evaluation of 19 DLKT models on XES3G5M with standard 5-fold cross validation, tuning on validation sets and reporting test AUC and accuracy. The authors report that "IEKT achieves the best AUC and accuracy compared to other KT models" (AUC 0.8280±0.0002).

> "the DLKT models which integrate the KC representations and question representations together such as IEKT and QIKT mostly outperform other models which only extract KCs information like DKT, DKT+, KQN, DKMVN, ATKT, GKT, SAKT, SKVMN in terms of AUC scores and accuracy."

## Discussion


## Related Claims
- [Augmenting DLKT models with XES3G5M auxiliary information improves AUC, with early fusion performing best](auxiliary-info-early-fusion-improves-kt.md) — related
- [SBRKT achieves the highest AUC on several knowledge tracing benchmarks and ranks second on the others, despite sparse discrete representations](sbrkt-auc-vs-baselines.md) — related
- [Temporal features like timestamps improve knowledge tracing: DKT-F outperforms DKT on XES3G5M](timestamps-improve-kt-dktf-vs-dkt.md) — related
- [Under one standardised evaluation, most deep knowledge-tracing models published after the original DKT do not beat it, and a common KC-level evaluation shortcut inflates reported accuracy](newer-deep-kt-models-rarely-beat-dkt-standard-protocol.md) — related
- [DKT achieved a 25% AUC gain over the previous best reported result on the Assistments benchmark (AUC 0.86 vs 0.69)](dkt-25-percent-auc-gain-assistments.md) — related
