---
type: claim
title: In the cloze data, recency of the last verbatim repetition and log counts of correct responses were the strongest predictive features
description: In the cloze data, recency of the last verbatim repetition and log counts of correct responses were the strongest predictive features
id: recency-log-success-predict-cloze-performance
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-01
evidence_strength: weak
newest_evidence: 2023
recheck_by: 2026
sources:
  - id: philip-i-pavlik-jr-and-luke-g-eglington-2023
    resource: "https://cran.r-project.org/web/packages/LKT/vignettes/Examples.html"
    title: "Philip I. Pavlik Jr. and Luke G. Eglington. (2023). Automated Search Improves Logistic Knowledge Tracing, Surpassing Deep Learning in Accuracy and Explainability. Journal of Educational Data Mining, Volume 15, No 3. https://cran.r-project.org/web/packages/LKT/vignettes/Examples.html"
    author: Philip I. Pavlik Jr. and Luke G. Eglington
    q: 2
    i: "?"
    kind: associational
    rigour: 2
  - id: philip-i-pavlik-jr-and-luke-g-eglington-2023-2
    resource: "https://cran.r-project.org/web/packages/LKT/vignettes/Examples.html"
    title: "Philip I. Pavlik Jr. and Luke G. Eglington. (2023). Automated Search Improves Logistic Knowledge Tracing, Surpassing Deep Learning in Accuracy and Explainability. Journal of Educational Data Mining, Volume 15, No 3. https://cran.r-project.org/web/packages/LKT/vignettes/Examples.html"
    author: Philip I. Pavlik Jr. and Luke G. Eglington
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# In the cloze data, recency of the last verbatim repetition and log counts of correct responses were the strongest predictive features

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · associational `r2` · `q2`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person · recheck by 2026: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Time since the last verbatim repetition (KC Default) was a strong predictor of cloze performance, with more recent repetitions leading to higher performance. [→ Philip I. Pavlik Jr. and Luke G. Eglington 2023](#philip-i-pavlik-jr-and-luke-g-eglington-2023)
`q2 i?` The log of prior successes was the function best describing the effect of correct responses across the cloze stepwise models. [→ Philip I. Pavlik Jr. and Luke G. Eglington 2023 (2)](#philip-i-pavlik-jr-and-luke-g-eglington-2023-2)

## Evidence

### Philip I. Pavlik Jr. and Luke G. Eglington 2023

Philip I. Pavlik Jr. and Luke G. Eglington. (2023). Automated Search Improves Logistic Knowledge Tracing, Surpassing Deep Learning in Accuracy and Explainability. Journal of Educational Data Mining, Volume 15, No 3. https://cran.r-project.org/web/packages/LKT/vignettes/Examples.html

`q2 · i?` · `associational · r2`

Authors' interpretation of the fitted cloze stepwise models: 'the time since the last verbatim repetition (KC Default) was a strong predictor, with more recent time since the last repetition leading to higher performance'.

> "In this dataset, it simply means that the time since the last verbatim repetition (KC Default) was a strong predictor, with more recent time since the last repetition leading to higher performance."

### Philip I. Pavlik Jr. and Luke G. Eglington 2023 (2)

Philip I. Pavlik Jr. and Luke G. Eglington. (2023). Automated Search Improves Logistic Knowledge Tracing, Surpassing Deep Learning in Accuracy and Explainability. Journal of Educational Data Mining, Volume 15, No 3. https://cran.r-project.org/web/packages/LKT/vignettes/Examples.html

`q2 · i?` · `design · r2`

Across the cloze stepwise models, 'the log of the success is the function best describing the effect of the correct responses', which the authors say biases success effects to be stronger for early successes.

> "In all cases, the log of the success is the function best describing the effect of the correct responses."

## Discussion


## Related Claims
- [Memory-decay-based models fit fact-learning datasets better than models insensitive to memory decay](memory-features-improve-fit-for-fact-learning-datasets.md) — related
- [In Mnemosyne flashcard log data, adding a delay term improves the recall-prediction performance of exponential forgetting curve memory models.](delay-term-improves-exponential-forgetting-curve-recall-prediction.md) — related
