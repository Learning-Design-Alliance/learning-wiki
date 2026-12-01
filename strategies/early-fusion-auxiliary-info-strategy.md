---
type: strategy
id: early-fusion-auxiliary-info-strategy
title: Fuse auxiliary question and KC information into DLKT models via early fusion of content embeddings
description: "The article recommends augmenting knowledge tracing models with the dataset's auxiliary information by merging question content, KC content, and related embeddings through a gate unit before the input embedding layer..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-01
sources:
  - id: zitao-liu-2023
    resource: "https://doi.org/10.52202/075280-1429"
    title: "Zitao Liu, Qiongqiong Liu, Teng Guo, Jiahao Chen, Shuyan Huang, Xiangyu Zhao, Jiliang Tang, Weiqi Luo, Jian Weng. (2023). XES3G5M: A Knowledge Tracing Benchmark Dataset with Auxiliary Information. 37th Conference on Neural Information Processing Systems (NeurIPS 2023) Track on Datasets and Benchmarks. https://doi.org/10.52202/075280-1429"
    author: Zitao Liu, Qiongqiong Liu, Teng Guo, Jiahao Chen, Shuyan Huang, Xiangyu Zhao, Jiliang Tang, Weiqi Luo, Jian Weng
---

# Fuse auxiliary question and KC information into DLKT models via early fusion of content embeddings

> **Strategy** · [All strategies](index.md)
> **Evidence** · 4 claims (4 for) · 2 studies (2 design), `q2` · 0 of 2 report an effect size · 4 claims rest on one study

## Description
The article recommends augmenting knowledge tracing models with the dataset's auxiliary information by merging question content, KC content, and related embeddings through a gate unit before the input embedding layer (early fusion), which consistently performed best among Add, Early Fusion, and Late Fusion methods. Practitioners should prioritize Q.Cont and KC Cont information, since "the AUC performance of using Q.Cont and KC Cont are the majority of the best performance in three fusion methods."

## Design Implications

### Context
#### Requirements
- A KT dataset providing question textual content and KC content alongside interaction logs
- A gate unit to merge auxiliary embeddings before model input
#### Constraints
- Adding KC Route information with simple encoding declined performance
- qDKT-style question-level models may not benefit from added KC information

### Target Learners
- K-12 online math learners

### Target Learning Goals
- accurate prediction of students' future performance for personalized learning material recommendation

## Claims

- [Augmenting DLKT models with XES3G5M auxiliary information improves AUC, with early fusion performing best](../claims/auxiliary-info-early-fusion-improves-kt.md) [+W]
- [Models integrating both question and KC representations outperform KC-only models on XES3G5M, with IEKT achieving the best AUC and accuracy](../claims/iekt-best-auc-xes3g5m-benchmark.md) [+W]
- [Augmenting DKT with auxiliary KCs improves AUC on all datasets except Algebra2005, where it performs slightly worse than original DKT](../claims/dkt-aux-mixed-gains.md) [+W]
- [Augmenting BKT with learned auxiliary KCs improves its AUC across all four datasets and outperforms standard DKT on ASSISTments2009 and riiid2020](../claims/bkt-aux-improves-bkt.md) [+W]

## Related Strategies
- 

## Examples
-

## Key Sources
- Zitao Liu, Qiongqiong Liu, Teng Guo, Jiahao Chen, Shuyan Huang, Xiangyu Zhao, Jiliang Tang, Weiqi Luo, Jian Weng. (2023). XES3G5M: A Knowledge Tracing Benchmark Dataset with Auxiliary Information. 37th Conference on Neural Information Processing Systems (NeurIPS 2023) Track on Datasets and Benchmarks. https://doi.org/10.52202/075280-1429
