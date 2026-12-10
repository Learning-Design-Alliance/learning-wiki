---
type: claim
title: Zero-shot LLaSA estimates question difficulty without student question-solving records, with performance comparable to strong baseline models
description: Zero-shot LLaSA estimates question difficulty without student question-solving records, with performance comparable to strong baseline models
id: zeroshot-llasa-difficulty-estimation-without-records
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
source_checked: 2026-12-10
sources:
  - id: park-et-al-2024
    title: Park et al. 2024
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: park-et-al-2024-2
    title: Park et al. 2024 (2)
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Zero-shot LLaSA estimates question difficulty without student question-solving records, with performance comparable to strong baseline models

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 2 design `r2` · `q2`
> **Currency** · no dated study recorded · checked against its sources 2026-12-10 (automated, 2 of 2 entries) · not reviewed by a person

## Subclaims
`q2 i?` Without any training, the zero-shot LLaSA demonstrated performance comparable to strong baseline models on the DBE-KT22 and ASSISTMents 2005–2006 benchmarks. [→ Park et al. 2024](#park-et-al-2024)
`q2 i?` LLaSA can estimate question difficulty both with and without students' question-solving records. [→ Park et al. 2024 (2)](#park-et-al-2024-2)

## Evidence

### Park et al. 2024

Jae-Woo Park, Seong-Jin Park, Hyun-Sik Won, and Kang-Min Kim. 2024. Large Language Models are Students at Various Levels: Zero-shot Question Difficulty Estimation. Findings of the Association for Computational Linguistics: EMNLP 2024. https://doi.org/10.18653/v1/2024.findings-emnlp.477

`q2 · i?` · `design · r2`

Benchmark evaluation of the proposed zero-shot LLaSA on the DBE-KT22 and ASSISTMents 2005–2006 datasets, where it "demonstrated a performance comparable to those of strong baseline models even without any training". No effect sizes or test statistics are printed in the supplied text.

> "In evaluations on the DBE-KT22 and ASSISTMents 2005–2006 benchmarks, the zero-shot LLaSA demonstrated a performance comparable to those of strong baseline models even without any training."

### Park et al. 2024 (2)

Jae-Woo Park, Seong-Jin Park, Hyun-Sik Won, and Kang-Min Kim. 2024. Large Language Models are Students at Various Levels: Zero-shot Question Difficulty Estimation. Findings of the Association for Computational Linguistics: EMNLP 2024. https://doi.org/10.18653/v1/2024.findings-emnlp.477

`q2 · i?` · `design · r2`

The article describes its two operating modes: LLaSA and the zero-shot LLaSA "can estimate question difficulty both with and without students' question-solving records", so difficulty estimation does not require training on student records.

> "Our proposed method, LLaSA and the zero-shot LLaSA, can estimate question difficulty both with and without students' question-solving records."

## Discussion


## Related Claims
- [When evaluated using the classification method, LLaSA outperformed the baseline models, achieving state-of-the-art performance](llasa-classification-outperforms-baselines.md) — related
- [Multiple approaches to question difficulty estimation from text have been proposed in recent years, according to the survey](recent-approaches-qdet-proposed.md) — a broader claim this one bears on
- [Zero-shot LLaSA difficulty estimates show a high correlation with the regressed IRT curve derived from student question-solving records](zeroshot-llasa-correlates-irt-difficulty.md) — related
- [Zero-shot GPT-4o difficulty ratings, rescaled and entered in grade-specific regressions, beat a grade-level dummy regressor and correlate strongly with true Rasch difficulties overall, for K-5 math and reading items](direct-llm-estimation-beats-dummy-regressor-k5-items.md) — related
- [Epi2Diff achieves the best performance across all four item-difficulty test sets and all reported metrics, outperforming SLM fine-tuning, LLM prompting, and supervised LLM adaptation baselines](epi2diff-best-across-four-difficulty-benchmarks.md) — related
