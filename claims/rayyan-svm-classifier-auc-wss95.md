---
type: claim
title: "Rayyan's SVM-based prediction classifier achieves AUC = 0.87 and WSS@95 = 0.49 across 15 systematic review topics, saving about half the screening workload at 95% recall"
description: "Rayyan's SVM-based prediction classifier achieves AUC = 0.87 and WSS@95 = 0.49 across 15 systematic review topics, saving about half the screening workload at 95% recall"
id: rayyan-svm-classifier-auc-wss95
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-01
evidence_strength: moderate
newest_evidence: 2016
sources:
  - id: ouzzani-m-2016
    resource: "https://doi.org/10.1186/s13643-016-0384-4"
    title: "Ouzzani M, Hammady H, Fedorowicz Z, Elmagarmid A. (2016). Rayyan—a web and mobile app for systematic reviews. Systematic Reviews. https://doi.org/10.1186/s13643-016-0384-4"
    author: Ouzzani M, Hammady H, Fedorowicz Z, Elmagarmid A.
    q: 2
    i: "?"
    kind: design
    rigour: 3
---

# Rayyan's SVM-based prediction classifier achieves AUC = 0.87 and WSS@95 = 0.49 across 15 systematic review topics, saving about half the screening workload at 95% recall

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r3` · `q2`
> **Currency** · newest study 2016 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` A support vector machine classifier trained on reviewers' include/exclude decisions reached AUC = 0.87 ± 0.09 and WSS@95 = 0.49 ± 0.18 in ten repetitions of twofold cross-validation over 15 review topics. [→ Ouzzani M 2016](#ouzzani-m-2016)

## Evidence

### Ouzzani M 2016

Ouzzani M, Hammady H, Fedorowicz Z, Elmagarmid A. (2016). Rayyan—a web and mobile app for systematic reviews. Systematic Reviews. https://doi.org/10.1186/s13643-016-0384-4

`q2 · i?` · `design · r3`

Classifier evaluation on test collections built for 15 review topics from a published study, using twofold cross-validation with 50% training and 50% testing, repeated ten times and averaged. The article reports "AUC = 0.87 ± 0.09 and WSS@95 = 0.49 ± 0.18", noting the 49% result shows time savings from automatic prediction.

> "The results weobtained are AUC = 0.87 ± 0.09 and WSS@95 = 0.49 ± 0.18."

## Discussion


## Related Claims
- [Around 75% of surveyed users named screening and labeling studies and collaborating on reviews as Rayyan's two most important features](rayyan-screening-collaboration-most-important-features.md) — related
- [Applying trained ML algorithms to a follow-up meta-analysis reduced manual screening from 2373 to 711 abstracts and saved approximately two-thirds of screening time](ml-screening-reduces-workload-follow-up.md) — related
- [The support vector machine classifier achieved the highest recall (84%) on the test set, improving on regularized logistic regression](svm-highest-recall-test-set.md) — related
- [Surveyed Rayyan users report an average 40% time savings compared to other tools, with 37% reporting more than 50% savings](rayyan-user-survey-40-percent-time-savings.md) — related
- [In ASReview simulation studies on four labelled datasets, average work saved over sampling at 95% recall was 83% (range 67–92%), with 70–100% of relevant abstracts found in the first 10% screened](asreview-simulation-wss95-average-83-percent.md) — related
