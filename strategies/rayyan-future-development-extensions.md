---
type: strategy
id: rayyan-future-development-extensions
title: "Planned extensions: machine learning support for duplicate detection, risk-of-bias assessment, PICO data extraction, and an extended API"
description: Based on the pilot study and interactions with review authors, the developers plan extensions toward supporting most of the review process using machine learning, data/text mining, and information extraction.
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-01
sources:
  - id: ouzzani-m-2016
    resource: "https://doi.org/10.1186/s13643-016-0384-4"
    title: "Ouzzani M, Hammady H, Fedorowicz Z, Elmagarmid A. (2016). Rayyan—a web and mobile app for systematic reviews. Systematic Reviews. https://doi.org/10.1186/s13643-016-0384-4"
    author: Ouzzani M, Hammady H, Fedorowicz Z, Elmagarmid A
---

# Planned extensions: machine learning support for duplicate detection, risk-of-bias assessment, PICO data extraction, and an extended API

> **Strategy** · [All strategies](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
Based on the pilot study and interactions with review authors, the developers plan extensions toward supporting most of the review process using machine learning, data/text mining, and information extraction. Key planned facets include "Assessment of risk of bias, with the initial focus on the domain-based criteria defined by Cochrane", with identification and extraction of supporting sentences from full-text articles that users can validate and annotate; automatic extraction of PICO and other data element values; better duplicate detection with a user-guided handling process; and extending the Rayyan API so other platforms can use its features via simple REST calls.

## Design Implications

### Context
#### Requirements
- Users will be able to validate automatic judgments and annotate the full text with their own assessments for risk-of-bias and data-extraction features.
#### Constraints
- These are planned features, not implemented and evaluated ones; the article states the ultimate goal is to support most of the review process.

### Target Learners
- systematic review authors preparing and updating reviews
- Cochrane reviewers using RevMan

### Target Learning Goals
- automate risk-of-bias assessment and data extraction stages of review production

## Claims

- [Rayyan's SVM-based prediction classifier achieves AUC = 0.87 and WSS@95 = 0.49 across 15 systematic review topics, saving about half the screening workload at 95% recall](../claims/rayyan-svm-classifier-auc-wss95.md) [+W]
- [Surveyed Rayyan users report an average 40% time savings compared to other tools, with 37% reporting more than 50% savings](../claims/rayyan-user-survey-40-percent-time-savings.md) [+W]

## Related Strategies
- 

## Examples
-

## Key Sources
- Ouzzani M, Hammady H, Fedorowicz Z, Elmagarmid A. (2016). Rayyan—a web and mobile app for systematic reviews. Systematic Reviews. https://doi.org/10.1186/s13643-016-0384-4
