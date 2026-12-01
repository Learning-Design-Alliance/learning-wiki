---
type: claim
title: Augmenting DLKT models with XES3G5M auxiliary information improves AUC, with early fusion performing best
description: Augmenting DLKT models with XES3G5M auxiliary information improves AUC, with early fusion performing best
id: auxiliary-info-early-fusion-improves-kt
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

# Augmenting DLKT models with XES3G5M auxiliary information improves AUC, with early fusion performing best

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person · recheck by 2026: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Adding question content and KC content via early fusion significantly improves simpleKT and AKT AUC scores (1.14% and 0.85%), and early fusion always performs best among the three fusion methods. [→ Liu et al. 2023](#liu-et-al-2023)

## Evidence

### Liu et al. 2023

Zitao Liu, Qiongqiong Liu, Teng Guo, Jiahao Chen, Shuyan Huang, Xiangyu Zhao, Jiliang Tang, Weiqi Luo, Jian Weng. (2023). XES3G5M: A Knowledge Tracing Benchmark Dataset with Auxiliary Information. 37th Conference on Neural Information Processing Systems (NeurIPS 2023) Track on Datasets and Benchmarks. https://doi.org/10.52202/075280-1429

`q2 · i?` · `design · r2`

Additional experiments on qDKT, simpleKT, and AKT fusing auxiliary information via Add, Early Fusion, and Late Fusion methods. The authors report "the results of early fusion methods always perform best," with AKT gaining 0.64%, 0.71% and 0.77% AUC over the Add fusion way.

> "augment auxiliary information in three fusion methods on simpleKT and AKT outperform the original models without auxiliary information. The simpleKT and AKT models with Q.Cont and KC Cont in the early fusion method have significant improvements of 1.14% and 0.85% in terms of the AUC scores;"

## Discussion


## Related Claims
- [Models integrating both question and KC representations outperform KC-only models on XES3G5M, with IEKT achieving the best AUC and accuracy](iekt-best-auc-xes3g5m-benchmark.md) — related
- [Auxiliary information improves multi-step ahead prediction, especially in the non-accumulative setting](auxiliary-info-multi-step-prediction-gains.md) — related
- [Augmenting BKT with learned auxiliary KCs improves its AUC across all four datasets and outperforms standard DKT on ASSISTments2009 and riiid2020](bkt-aux-improves-bkt.md) — related
- [Injecting MBP-KT's global collaborative information consistently improves KT models across RNN, memory-network, Transformer and state-based backbones](mbp-kt-consistently-improves-kt-backbones.md) — related
- [Augmenting DKT with auxiliary KCs improves AUC on all datasets except Algebra2005, where it performs slightly worse than original DKT](dkt-aux-mixed-gains.md) — related
