---
type: product
id: assistments2009-ednet-kt1-and-xes3g5m-knowledge-tracing-benchmark-datasets
title: ASSISTments2009, EdNet-KT1, and XES3G5M knowledge-tracing benchmark datasets
description: A set of publicly used learner–question interaction datasets from online tutoring and exercise platforms, used to develop and evaluate knowledge-tracing models.
product_kind: dataset
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-11
---

# ASSISTments2009, EdNet-KT1, and XES3G5M knowledge-tracing benchmark datasets

> **Product or Programme** · [All products and programmes](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A set of publicly used learner–question interaction datasets from online tutoring and exercise platforms, used to develop and evaluate knowledge-tracing models.

## Components
<!-- A programme's own frameworks, tools, indicators and instruments, as its sources describe them -->
- **Three real-world KT benchmark datasets: ASSISTments2009, EdNet-KT1 and XES3G5M**: The article evaluates MBP-KT on three widely-used educational datasets spanning different scales and sparsity levels: ASSISTments2009 (5,766 learners, 13,441 questions, 412,332 interactions, 99.47% sparsity), EdNet-KT1 (6,609 learners, 12,100 questions, 2,148,355 interactions, 97.31% sparsity), and XES3G5M (18,066 learners, 7,645 questions, 5,168,974 interactions, 96.26% sparsity). Evaluation used a single-point prediction protocol with maximum sequence length L=30, and sequences shorter than 5 interactions were filtered out. (Yuhao Jia et al. (2026))
- **XES3G5M: a large-scale knowledge tracing dataset with rich auxiliary information**: XES3G5M is an open-source (MIT license) knowledge tracing dataset collected from a real-world online math learning platform of TAL Education Group. It contains 5,549,635 interactions from 18,066 students answering 7,652 questions across 865 leaf-node KCs, and "contains the richest contextual information including tree structured KC relations, question types, textual contents and analysis and student response timestamps." Student and question IDs are encrypted via non-reversible mapping. (Zitao Liu et al. (2023))

### Claims
- [Injecting MBP-KT's global collaborative information consistently improves KT models across RNN, memory-network, Transformer and state-based backbones](../claims/mbp-kt-consistently-improves-kt-backbones.md) [+M]

## Related Products and Programmes
-

## Key Sources
- Yuhao Jia, Duantengchuan Li, Jinsong Chen, Zhongjie Mao, Mingwen Tong, Yue Li, Xiaoguang Wang. (2026). MBP-KT: Learning Global Collaborative Information from Meta-Behavioral Pattern for Enhanced Knowledge Tracing. Preprint. https://arxiv.org/abs/2605.08697
- Zitao Liu, Qiongqiong Liu, Teng Guo, Jiahao Chen, Shuyan Huang, Xiangyu Zhao, Jiliang Tang, Weiqi Luo, Jian Weng. (2023). XES3G5M: A Knowledge Tracing Benchmark Dataset with Auxiliary Information. 37th Conference on Neural Information Processing Systems (NeurIPS 2023) Track on Datasets and Benchmarks. https://doi.org/10.52202/075280-1429
