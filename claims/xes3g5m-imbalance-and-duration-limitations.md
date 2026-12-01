---
type: claim
title: XES3G5M has data imbalance and lacks interaction durations, limiting modeling
description: XES3G5M has data imbalance and lacks interaction durations, limiting modeling
id: xes3g5m-imbalance-and-duration-limitations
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
    q: 1
    i: "?"
    kind: design
    rigour: 2
---

# XES3G5M has data imbalance and lacks interaction durations, limiting modeling

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q1`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person · recheck by 2026: tool and model accuracy changes quickly

## Subclaims
`q1 i?` XES3G5M exhibits question type imbalance (80.27% fill-in-the-blank vs 19.73% multiple-choice), wide interaction-count imbalance across questions and KCs, and lacks per-interaction duration. [→ Liu et al. 2023](#liu-et-al-2023)

## Evidence

### Liu et al. 2023

Zitao Liu, Qiongqiong Liu, Teng Guo, Jiahao Chen, Shuyan Huang, Xiangyu Zhao, Jiliang Tang, Weiqi Luo, Jian Weng. (2023). XES3G5M: A Knowledge Tracing Benchmark Dataset with Auxiliary Information. 37th Conference on Neural Information Processing Systems (NeurIPS 2023) Track on Datasets and Benchmarks. https://doi.org/10.52202/075280-1429

`q1 · i?` · `design · r2`

Authors' stated limitations section. They report question type imbalance (80.27% fill-in-the-blank, 19.73% multiple-choice) and note that "XES3G5M lacks duration for each interaction which is also helpful for estimating students' knowledge states over a series of time."

> "The number of interactions of questions are ranging from 1 to 29,504 and the interaction numbers of KCs are ranging from 1 to 150,468. Since the large number of questions and KCs, there may be some questions and KCs have limited question-solving logs of students, which lead to the model being difficult to model students' behavior due to data sparsity."

## Discussion


## Related Claims
- [Medical students prefer multiple choice questions over fill-in-the-blank questions on anatomy practical exams](students-prefer-mcq-over-fill-in-blank-anatomy-practicals.md) — related
- [Doctoral students outperform ChatGPT on remember-level fill-in-the-blank experimental design questions (98% vs 82%)](students-outperform-chatgpt-remember-level-worksheets.md) — related
