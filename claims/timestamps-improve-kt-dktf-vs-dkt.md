---
type: claim
title: "Temporal features like timestamps improve knowledge tracing: DKT-F outperforms DKT on XES3G5M"
description: "Temporal features like timestamps improve knowledge tracing: DKT-F outperforms DKT on XES3G5M"
id: timestamps-improve-kt-dktf-vs-dkt
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-01
evidence_strength: weak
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

# Temporal features like timestamps improve knowledge tracing: DKT-F outperforms DKT on XES3G5M

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person · recheck by 2026: tool and model accuracy changes quickly

## Subclaims
`q2 i?` DKT-F, which extracts temporal information to model students' forgetting behavior, achieves higher AUC (0.7940 vs 0.7852) and accuracy than DKT on XES3G5M. [→ Liu et al. 2023](#liu-et-al-2023)

## Evidence

### Liu et al. 2023

Zitao Liu, Qiongqiong Liu, Teng Guo, Jiahao Chen, Shuyan Huang, Xiangyu Zhao, Jiliang Tang, Weiqi Luo, Jian Weng. (2023). XES3G5M: A Knowledge Tracing Benchmark Dataset with Auxiliary Information. 37th Conference on Neural Information Processing Systems (NeurIPS 2023) Track on Datasets and Benchmarks. https://doi.org/10.52202/075280-1429

`q2 · i?` · `design · r2`

Benchmark comparison in Table 2 of DKT (AUC 0.7852±0.0006) versus DKT-F (AUC 0.7940±0.0006) on XES3G5M under the same 5-fold cross validation protocol. The authors interpret this as indicating the effectiveness of temporal features like timestamps.

> "compared to DKT, DKT-F extracts temporal information to model the students' forgetting behavior when estimating student's knowledge states which indicate the effectiveness of temporal features like timestamps in the KT datasets;"

## Discussion


## Related Claims
- [Models integrating both question and KC representations outperform KC-only models on XES3G5M, with IEKT achieving the best AUC and accuracy](iekt-best-auc-xes3g5m-benchmark.md) — related
- [HawkesKT outperforms state-of-the-art knowledge tracing baselines on three benchmark datasets in AUC](hawkeskt-outperforms-kt-baselines.md) — related
- [TSDR improves the AUC of six state-of-the-art KT backbones across nine real-world benchmark datasets](tsdr-improves-kt-backbone-auc-benchmarks.md) — related
- [Under one standardised evaluation, most deep knowledge-tracing models published after the original DKT do not beat it, and a common KC-level evaluation shortcut inflates reported accuracy](newer-deep-kt-models-rarely-beat-dkt-standard-protocol.md) — related
- [DKT achieved a 25% AUC gain over the previous best reported result on the Assistments benchmark (AUC 0.86 vs 0.69)](dkt-25-percent-auc-gain-assistments.md) — related
