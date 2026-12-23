---
type: strategy
id: soft-scoring-jaccard-llm-case-analysis
title: Introduce soft scoring mechanisms (e.g., Jaccard similarity) instead of rigid all-or-nothing scoring when evaluating LLM case analysis performance
description: The article recommends converting answer overlap into continuous scores so that partially correct case analysis answers are not treated as fully incorrect.
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
sources:
  - id: shen-weibin-2026
    resource: "https://doi.org/10.2196/106193"
    title: "Shen Weibin, Wang Bin, Zhang Teng, Guo Yucheng. (2026). Evaluation of Large Language Model Performance in China's Stomatology Attending Physician Qualification Examination: Cross-Sectional Comparative Study. JMIR Formative Research. https://doi.org/10.2196/106193"
    author: Shen Weibin, Wang Bin, Zhang Teng, Guo Yucheng
---

# Introduce soft scoring mechanisms (e.g., Jaccard similarity) instead of rigid all-or-nothing scoring when evaluating LLM case analysis performance

> **Strategy** · [All strategies](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 associational), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article recommends converting answer overlap into continuous scores so that partially correct case analysis answers are not treated as fully incorrect. It states the need "to introduce soft scoring mechanisms (eg, Jaccard similarity) in the future to convert answer overlap into continuous scores, enabling a more refined evaluation of models' reasoning abilities." In this study, partial credit (0.5 for omissions) partially captured overlap, but real standardized examinations typically use strict all-or-nothing scoring that the authors argue loses information.

## Design Implications

### Context
#### Requirements
- Requires answer-level overlap computation between model selections and the standard answer set
#### Constraints
- Findings are based on mock examination questions rather than official past papers, per the article's stated limitation

### Target Learners
- Medical education researchers and assessment designers evaluating AI tools

### Target Learning Goals
- Fair and refined scoring of AI performance on multi-option clinical case questions

## Claims

- [On the 22 hardest case analysis questions, model-standard answer overlap ranged from 0.30 to 0.83 Jaccard similarity, revealing three error patterns](../claims/jaccard-error-patterns-case-analysis.md) [+W]
- [LLM accuracy on case analysis questions falls to approximately 50% while basic knowledge accuracy exceeds 80%, with a significant negative question-type effect](../claims/llm-case-analysis-accuracy-cliff-chinese-dental-exam.md) [+W]

## Related Strategies

- [Report intercoder agreement at each level of a hierarchical codebook using set-valued measures such as Jaccard similarity](report-agreement-at-each-hierarchy-level.md)

## Examples
-

## Key Sources
- Shen Weibin, Wang Bin, Zhang Teng, Guo Yucheng. (2026). Evaluation of Large Language Model Performance in China's Stomatology Attending Physician Qualification Examination: Cross-Sectional Comparative Study. JMIR Formative Research. https://doi.org/10.2196/106193
