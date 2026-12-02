---
type: strategy
id: rapid-systematic-review-update-prior-inclusions
title: "Rapidly update a systematic review by training the model on the initial review's included papers"
description: "For updating an existing systematic review, reuse the included papers of the initial review as prior knowledge: \"The included papers from the initial review are used to train the machine learning model before screenin..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-01
sources:
  - id: van-de-schoot-2021
    resource: "https://doi.org/10.1038/s42256-020-00287-7"
    title: "van de Schoot, R., de Bruin, J., Schram, R., Zahedi, P., de Boer, J., Weijdema, F., Kramer, B., Huijts, M., Hoogerwerf, M., Ferdinands, G., Harkema, A., Willemsen, J., Ma, Y., Fang, Q., Hindriks, S., Tummers, L. & Oberski, D. L. (2021). An open source machine learning framework for efficient and transparent systematic reviews. Nature Machine Intelligence, 3, 125–133. https://doi.org/10.1038/s42256-020-00287-7"
    author: "van de Schoot, R., de Bruin, J., Schram, R., Zahedi, P., de Boer, J., Weijdema, F., Kramer, B., Huijts, M., Hoogerwerf, M., Ferdinands, G., Harkema, A., Willemsen, J., Ma, Y., Fang, Q., Hindriks, S., Tummers, L. & Oberski, D. L"
---

# Rapidly update a systematic review by training the model on the initial review's included papers

> **Strategy** · [All strategies](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q1` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
For updating an existing systematic review, reuse the included papers of the initial review as prior knowledge: "The included papers from the initial review are used to train the machine learning model before screening of the updated set of papers starts." This allows the researcher to quickly screen the updated set of papers on the basis of decisions made in the initial run, supporting rapid review updates.

## Design Implications

### Context
#### Requirements
- Included papers from the initial review must be available to train the model before screening of the updated set starts
#### Constraints
- 

### Target Learners
- Reviewers updating existing systematic reviews with new data

### Target Learning Goals
- Rapid screening of an updated set of papers

## Claims

- [In ASReview simulation studies on four labelled datasets, average work saved over sampling at 95% recall was 83% (range 67–92%), with 70–100% of relevant abstracts found in the first 10% screened](../claims/asreview-simulation-wss95-average-83-percent.md) [+W]

## Related Strategies

- [Use trained supervised ML algorithms to semi-automate abstract screening when updating existing systematic reviews or meta-analyses](ml-semi-automated-abstract-screening-updates.md)

## Examples
-

## Key Sources
- van de Schoot, R., de Bruin, J., Schram, R., Zahedi, P., de Boer, J., Weijdema, F., Kramer, B., Huijts, M., Hoogerwerf, M., Ferdinands, G., Harkema, A., Willemsen, J., Ma, Y., Fang, Q., Hindriks, S., Tummers, L. & Oberski, D. L. (2021). An open source machine learning framework for efficient and transparent systematic reviews. Nature Machine Intelligence, 3, 125–133. https://doi.org/10.1038/s42256-020-00287-7
