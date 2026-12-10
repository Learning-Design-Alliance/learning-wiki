---
type: claim
title: Zero-shot LLaSA difficulty estimates show a high correlation with the regressed IRT curve derived from student question-solving records
description: Zero-shot LLaSA difficulty estimates show a high correlation with the regressed IRT curve derived from student question-solving records
id: zeroshot-llasa-correlates-irt-difficulty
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
---

# Zero-shot LLaSA difficulty estimates show a high correlation with the regressed IRT curve derived from student question-solving records

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · no dated study recorded · checked against its sources 2026-12-10 (automated, 1 of 1 entry) · not reviewed by a person

## Subclaims
`q2 i?` The zero-shot LLaSA showed a high correlation with the regressed IRT curve when compared to question difficulty derived from students' question-solving records. [→ Park et al. 2024](#park-et-al-2024)

## Evidence

### Park et al. 2024

Jae-Woo Park, Seong-Jin Park, Hyun-Sik Won, and Kang-Min Kim. 2024. Large Language Models are Students at Various Levels: Zero-shot Question Difficulty Estimation. Findings of the Association for Computational Linguistics: EMNLP 2024. https://doi.org/10.18653/v1/2024.findings-emnlp.477

`q2 · i?` · `design · r2`

Agreement analysis comparing zero-shot LLaSA difficulty estimates against difficulty derived from student question-solving records: the estimates "showed a high correlation with the regressed IRT curve". No correlation coefficient is printed in the supplied text.

> "In addition, the zero-shot LLaSA showed a high correlation with the regressed IRT curve when compared to question difficulty derived from students' question-solving records, highlighting its potential for real-world applications."

## Discussion


## Related Claims
- [Zero-shot LLaSA estimates question difficulty without student question-solving records, with performance comparable to strong baseline models](zeroshot-llasa-difficulty-estimation-without-records.md) — related
- [When evaluated using the classification method, LLaSA outperformed the baseline models, achieving state-of-the-art performance](llasa-classification-outperforms-baselines.md) — related
- [Zero-shot GPT-4o difficulty ratings, rescaled and entered in grade-specific regressions, beat a grade-level dummy regressor and correlate strongly with true Rasch difficulties overall, for K-5 math and reading items](direct-llm-estimation-beats-dummy-regressor-k5-items.md) — related
- [Zero-shot comparative prompting of instruction-tuned LLMs ranks MC question difficulty more effectively than absolute prompting, with a Spearman's correlation of 40.4%](zero-shot-comparative-difficulty-ranking-outperforms-absolute.md) — related
- [Models with similar rank correlations differ substantially in estimating difficulty magnitude (RMSE and MAE)](llm-difficulty-magnitude-error-varies-across-models.md) — related
- [IRT difficulty parameters can be estimated without student testing via simulated responses, reaching a Pearson correlation of 0.7791 with benchmark difficulty on unseen questions](synthetic-responses-irt-difficulty-estimation.md) — related
- [Zero-shot difficulty-ranking performance plateaus with decreasing variance as the number of samples/comparisons K increases](zero-shot-performance-plateaus-with-k.md) — related
- [Deep-IRT difficulty estimates correlate with item analysis and IRT difficulty estimates on a secondary mathematics dataset](deep-irt-difficulty-correlates-item-analysis-irt.md) — related
- [Publisher difficulty ratings are only weakly correlated with Deep-IRT difficulty estimates](publisher-difficulty-weakly-correlated-deep-irt.md) — related
