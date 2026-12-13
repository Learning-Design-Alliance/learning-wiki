---
type: strategy
id: report-both-percent-agreement-and-kappa
title: Calculate both percent agreement and kappa, choosing the primary statistic by the likelihood of rater guessing
description: "The article's closing recommendation is to compute both reliability statistics rather than relying on either alone."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-13
sources:
  - id: mchugh-ml-2012
    resource: "https://doi.org/10.11613/bm.2012.031"
    title: "McHugh ML. (2012). Interrater reliability: the kappa statistic. Biochemia Medica 2012;22(3):276-82. https://doi.org/10.11613/bm.2012.031"
    author: McHugh ML
---

# Calculate both percent agreement and kappa, choosing the primary statistic by the likelihood of rater guessing

> **Strategy** · [All strategies](index.md)
> **Evidence** · 3 claims (3 for) · 3 studies (3 design), `q1`–`q3` · 0 of 3 report an effect size · 3 claims rest on one study

## Description
The article's closing recommendation is to compute both reliability statistics rather than relying on either alone. Percent agreement is "easily calculated and directly interpretable" but may overestimate agreement when guessing occurs; kappa adjusts for guessing but rests on poorly supported assumptions and may lower the estimate excessively. The recommended decision rule: "if raters are well trained and little guessing is likely to exist, the researcher may safely rely on percent agreement", whereas kappa makes sense when much guessing is likely.

## Design Implications

### Context
#### Requirements
- Researchers must judge, from rater training and task uncertainty, whether guessing is likely before weighting kappa over percent agreement
#### Constraints
- Low levels of interrater reliability are not acceptable in health care or clinical research, especially when results may change clinical practice

### Target Learners
- healthcare researchers
- clinical laboratory directors

### Target Learning Goals
- select and report appropriate interrater reliability statistics

## Claims

- [Cohen's kappa exhibits a paradox in which high observed agreement yields low kappa, making it unsuitable for pass/fail decision consistency](../claims/cohens-kappa-paradox-decision-consistency.md) [+W]
- [LLM agreement with human raters is lower for holistic CT quality scores (71% exact agreement, MAE 0.29) than for binary sub-practices](../claims/llm-71-percent-holistic-quality-agreement.md) [+W]
- [Remote OSCE double scoring shows high rater agreement and total-score consistency (weighted Cohen's Kappa 0.97; Pearson correlation 0.9; Cronbach's alpha 0.66)](../claims/remote-osce-double-scoring-high-agreement-kappa-097.md) [+W]

## Related Strategies
- 

## Examples
-

## Key Sources
- McHugh ML. (2012). Interrater reliability: the kappa statistic. Biochemia Medica 2012;22(3):276-82. https://doi.org/10.11613/bm.2012.031
