---
type: product
id: rayyan
title: Rayyan
description: Rayyan is a free web and mobile application developed by Ouzzani and colleagues for semi-automated title and abstract screening in systematic reviews.
product_kind: software
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-01
---

# Rayyan

> **Product or Programme** · [All products and programmes](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
Rayyan is a free web and mobile application developed by Ouzzani and colleagues for semi-automated title and abstract screening in systematic reviews.

## Components
<!-- A programme's own frameworks, tools, indicators and instruments, as its sources describe them -->
- **Rayyan's prediction model: an SVM classifier that learns from reviewers' labeling decisions to suggest include/exclude ratings**: Rayyan's prediction feature learns from users' include/exclude decisions to build a model that suggests decisions on studies awaiting screening. After removing stop words and stemming, Rayyan extracts unigrams, bigrams, and previously computed MeSH terms; "These are then used as features by a support vector machine (SVM) classifier". The classifier scores each unlabeled study against the include and exclude classes and presents the score as a five-star rating. As users label more citations, the model is retrained and rerun on remaining citations until no citations remain or the model cannot be improved further. (Ouzzani M et al. (2016))

### Claims
- [Rayyan's SVM-based prediction classifier achieves AUC = 0.87 and WSS@95 = 0.49 across 15 systematic review topics, saving about half the screening workload at 95% recall](../claims/rayyan-svm-classifier-auc-wss95.md) [+M]
- [Surveyed Rayyan users report an average 40% time savings compared to other tools, with 37% reporting more than 50% savings](../claims/rayyan-user-survey-40-percent-time-savings.md) [+M]

## Related Products and Programmes
-

## Key Sources
- Ouzzani M, Hammady H, Fedorowicz Z, Elmagarmid A. (2016). Rayyan—a web and mobile app for systematic reviews. Systematic Reviews. https://doi.org/10.1186/s13643-016-0384-4
