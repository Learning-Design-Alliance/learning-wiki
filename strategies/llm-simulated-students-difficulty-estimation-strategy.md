---
type: strategy
id: llm-simulated-students-difficulty-estimation-strategy
title: Use large language models as simulated students at various levels to estimate question difficulty when student records are scarce or group-subjective difficulty matters
description: "A strategy drawn from the article's approach: prompt large language models to play the role of students at various ability levels, and read the models' question performance as an estimate of difficulty for the target..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
sources:
  - id: jae-woo-park-2024
    resource: "https://doi.org/10.18653/v1/2024.findings-emnlp.477"
    title: "Jae-Woo Park, Seong-Jin Park, Hyun-Sik Won, and Kang-Min Kim. 2024. Large Language Models are Students at Various Levels: Zero-shot Question Difficulty Estimation. Findings of the Association for Computational Linguistics: EMNLP 2024. https://doi.org/10.18653/v1/2024.findings-emnlp.477"
    author: Jae-Woo Park, Seong-Jin Park, Hyun-Sik Won, and Kang-Min Kim
---

# Use large language models as simulated students at various levels to estimate question difficulty when student records are scarce or group-subjective difficulty matters

> **Strategy** · [All strategies](index.md)
> **Evidence** · 5 claims (4 for, 1 against) · 4 studies (4 design), `q2` · 1 of 4 report an effect size · 4 claims rest on one study

## Description
A strategy drawn from the article's approach: prompt large language models to play the role of students at various ability levels, and read the models' question performance as an estimate of difficulty for the target student group. The article proposes "the LLaSA framework that utilizes large language models to represent students at various levels", motivated by the premise that "accurately estimating question difficulty based on the ability of the student group is essential for personalized question recommendations".

## Design Implications

### Context
#### Requirements
- Large language models that can be prompted to represent students at various levels, so that difficulty estimates can be produced without training on student question-solving records
#### Constraints
- Superiority over baselines is reported only when evaluated using the classification method; in the zero-shot setting performance was comparable to, not better than, the strong baselines

### Target Learners
- Student groups of varying ability levels on educational platforms

### Target Learning Goals
- Personalized question recommendations through accurate difficulty estimation

### Affordances
- [Llasa Framework Llm Students Various Levels](../research-methods/llasa-framework-for-llm-based-question-difficulty-estimation.md)

## Claims

- [Prior question-difficulty prediction approaches require large amounts of student question-solving records and ignore subjective difficulties perceived by different student groups](../claims/prior-difficulty-prediction-requires-records-ignores-group-subjectivity.md) [+W]
- [Zero-shot LLaSA difficulty estimates show a high correlation with the regressed IRT curve derived from student question-solving records](../claims/zeroshot-llasa-correlates-irt-difficulty.md) [+M]
- [Zero-shot LLaSA estimates question difficulty without student question-solving records, with performance comparable to strong baseline models](../claims/zeroshot-llasa-difficulty-estimation-without-records.md) [+M]
- [Zero-shot GPT-4o difficulty ratings, rescaled and entered in grade-specific regressions, beat a grade-level dummy regressor and correlate strongly with true Rasch difficulties overall, for K-5 math and reading items](../claims/direct-llm-estimation-beats-dummy-regressor-k5-items.md) [+M]
- [Epi2Diff achieves the best performance across all four item-difficulty test sets and all reported metrics, outperforming SLM fine-tuning, LLM prompting, and supervised LLM adaptation baselines](../claims/epi2diff-best-across-four-difficulty-benchmarks.md) [-W]

## Related Strategies
- 

## Examples
-

## Key Sources
- Jae-Woo Park, Seong-Jin Park, Hyun-Sik Won, and Kang-Min Kim. 2024. Large Language Models are Students at Various Levels: Zero-shot Question Difficulty Estimation. Findings of the Association for Computational Linguistics: EMNLP 2024. https://doi.org/10.18653/v1/2024.findings-emnlp.477
