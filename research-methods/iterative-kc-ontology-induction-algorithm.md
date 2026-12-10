---
type: research-method
id: iterative-kc-ontology-induction-algorithm
title: Iterative KC ontology induction algorithm
description: "An algorithm that \"induces an ontology of KCs of increasing granularity by iteratively partitioning the question pool into multiple groups\", using two prompts: one to determine learning objectives that partition the pool, and one to classify each question into exactly one group."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-10
---

# Iterative KC ontology induction algorithm

> **Research Method** · [All research methods](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
An algorithm that "induces an ontology of KCs of increasing granularity by iteratively partitioning the question pool into multiple groups", using two prompts: one to determine learning objectives that partition the pool, and one to classify each question into exactly one group. Recursion continues until learning objectives are of finer granularity or a group contains a single question, letting experts choose the granularity level.

## Accounts
<!-- How each source describes or uses the method -->
- **Iterative KC ontology induction algorithm for clustering questions without labels**: An algorithm that "induces an ontology of KCs of increasing granularity by iteratively partitioning the question pool into multiple groups", using two prompts: one to determine learning objectives that partition the pool, and one to classify each question into exactly one group. Recursion continues until learning objectives are of finer granularity or a group contains a single question, letting experts choose the granularity level. (Steven Moore et al. (2024))

### Claims
- [Iterative KC ontology induction grouped same-KC question pairs without labels, reaching 65% pair accuracy for Chemistry but only 17.5% for E-Learning](../claims/kc-ontology-induction-grouping-accuracy.md) [+M]

## Related Research Methods
-

## Key Sources
- Steven Moore, Robin Schmucker, Tom Mitchell, and John Stamper. (2024). Automated Generation and Tagging of Knowledge Components from Multiple-Choice Questions. In Proceedings of ACM Learning @ Scale conference (L@S'24). https://doi.org/10.1145/3657604.3662030
