---
type: strategy
id: pair-talent-and-atrisk-detection-strategy
title: Pair talent identification with at-risk student detection to avoid unbalanced resource distribution
description: "To address the ethical concern that focusing only on talented students may cause teachers to prioritize them and overlook struggling students, the article reports that \"an at-risk student detection model has been deve..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-21
sources:
  - id: xinzhe-zheng-2025
    resource: "https://arxiv.org/abs/2509.00863"
    title: "Xinzhe Zheng, Zhen-Qun Yang, Jiannong Cao, and Jiabei Cheng. (2025). Predicting Multi-Type Talented Students in Secondary School Using Semi-Supervised Machine Learning. arXiv. https://arxiv.org/abs/2509.00863"
    author: Xinzhe Zheng, Zhen-Qun Yang, Jiannong Cao, and Jiabei Cheng
---

# Pair talent identification with at-risk student detection to avoid unbalanced resource distribution

> **Strategy** · [All strategies](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 review), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
To address the ethical concern that focusing only on talented students may cause teachers to prioritize them and overlook struggling students, the article reports that "an at-risk student detection model has been developed alongside the TalentPredictor model in this research". Deploying both models together lets teachers identify students above or below average and provide appropriate support to each group. This pairs early talent identification with early risk identification so neither group is neglected.

## Design Implications

### Context
#### Requirements
- Both the talent prediction model and an at-risk student detection model must be available to teachers.
#### Constraints
- The article presents this as a mitigation of a stated ethical concern, not as an evaluated intervention outcome.

### Target Learners
- secondary school students, including at-risk students

### Target Learning Goals
- balanced teacher support for both talented and at-risk students

## Claims

- [Teachers underrefer culturally and linguistically diverse students for gifted identification](../claims/teacher-underreferral-diverse-gifted.md) [+W]
- [Culturally and linguistically diverse students, except Asian students, are underrepresented in gifted identification nationwide](../claims/gifted-underrepresentation-diverse-students.md) [+W]

## Related Patterns
- [Multi-Tier Prevention with Progress Monitoring](../patterns/multi-tier-prevention-with-progress-monitoring.md): carries out Universal Screening

## Related Strategies

- [Teachers adaptively review the top-n students by model confidence instead of using fixed-threshold binary predictions](top-n-confidence-review-strategy.md)
- [School-based talent search database with a talent portfolio for every student](gift-talent-search-database-strategy.md)

## Examples
-

## Key Sources
- Xinzhe Zheng, Zhen-Qun Yang, Jiannong Cao, and Jiabei Cheng. (2025). Predicting Multi-Type Talented Students in Secondary School Using Semi-Supervised Machine Learning. arXiv. https://arxiv.org/abs/2509.00863
