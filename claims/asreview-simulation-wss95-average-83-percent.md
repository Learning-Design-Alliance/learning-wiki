---
type: claim
title: "In ASReview simulation studies on four labelled datasets, average work saved over sampling at 95% recall was 83% (range 67–92%), with 70–100% of relevant abstracts found in the first 10% screened"
description: "In ASReview simulation studies on four labelled datasets, average work saved over sampling at 95% recall was 83% (range 67–92%), with 70–100% of relevant abstracts found in the first 10% screened"
id: asreview-simulation-wss95-average-83-percent
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-01
evidence_strength: moderate
newest_evidence: 2021
source_checked: 2026-12-01
sources:
  - id: van-de-schoot-2021
    resource: "https://doi.org/10.1038/s42256-020-00287-7"
    title: "van de Schoot, R., de Bruin, J., Schram, R., Zahedi, P., de Boer, J., Weijdema, F., Kramer, B., Huijts, M., Hoogerwerf, M., Ferdinands, G., Harkema, A., Willemsen, J., Ma, Y., Fang, Q., Hindriks, S., Tummers, L. & Oberski, D. L. (2021). An open source machine learning framework for efficient and transparent systematic reviews. Nature Machine Intelligence, 3, 125–133. https://doi.org/10.1038/s42256-020-00287-7"
    author: "van de Schoot, R., de Bruin, J., Schram, R., Zahedi, P., de Boer, J., Weijdema, F., Kramer, B., Huijts, M., Hoogerwerf, M., Ferdinands, G., Harkema, A., Willemsen, J., Ma, Y., Fang, Q., Hindriks, S., Tummers, L. & Oberski, D. L."
    q: 1
    i: "?"
    kind: design
    rigour: 2
  - id: van-de-schoot-2021-2
    resource: "https://doi.org/10.1038/s42256-020-00287-7"
    title: "van de Schoot, R., de Bruin, J., Schram, R., Zahedi, P., de Boer, J., Weijdema, F., Kramer, B., Huijts, M., Hoogerwerf, M., Ferdinands, G., Harkema, A., Willemsen, J., Ma, Y., Fang, Q., Hindriks, S., Tummers, L. & Oberski, D. L. (2021). An open source machine learning framework for efficient and transparent systematic reviews. Nature Machine Intelligence, 3, 125–133. https://doi.org/10.1038/s42256-020-00287-7"
    author: "van de Schoot, R., de Bruin, J., Schram, R., Zahedi, P., de Boer, J., Weijdema, F., Kramer, B., Huijts, M., Hoogerwerf, M., Ferdinands, G., Harkema, A., Willemsen, J., Ma, Y., Fang, Q., Hindriks, S., Tummers, L. & Oberski, D. L."
    q: 1
    i: "?"
    kind: design
    rigour: 2
---

# In ASReview simulation studies on four labelled datasets, average work saved over sampling at 95% recall was 83% (range 67–92%), with 70–100% of relevant abstracts found in the first 10% screened

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q1`
> **Currency** · newest study 2021 · checked against its sources 2026-12-01 (automated, 2 of 2 entries) · not reviewed by a person

## Subclaims
`q1 i?` Across four labelled datasets simulated with ASReview, the average work saved over sampling at 95% recall was 83%, ranging from 67% to 92%. [→ van de Schoot 2021](#van-de-schoot-2021)
`q1 i?` The percentage of relevant abstracts found after reading the first 10% of abstracts ranged from 70% to 100% across the simulated datasets. [→ van de Schoot 2021 (2)](#van-de-schoot-2021-2)

## Evidence

### van de Schoot 2021

van de Schoot, R., de Bruin, J., Schram, R., Zahedi, P., de Boer, J., Weijdema, F., Kramer, B., Huijts, M., Hoogerwerf, M., Ferdinands, G., Harkema, A., Willemsen, J., Ma, Y., Fang, Q., Hindriks, S., Tummers, L. & Oberski, D. L. (2021). An open source machine learning framework for efficient and transparent systematic reviews. Nature Machine Intelligence, 3, 125–133. https://doi.org/10.1038/s42256-020-00287-7

`q1 · i?` · `design · r2`

Simulation study with ASReview v0.7.2 on four labelled datasets, 15 runs each with one random inclusion and one random exclusion. The "average work saved over sampling at 95% recall for ASReview is 83%"; 95% of eligible studies were found after screening 8% to 33% of records.

> "The average work saved over sampling at 95% recall for ASReview is 83% and ranges from 67% to 92%. Hence, 95% of the eligible studies will be found after screening between only 8% to 33% of the studies."

### van de Schoot 2021 (2)

van de Schoot, R., de Bruin, J., Schram, R., Zahedi, P., de Boer, J., Weijdema, F., Kramer, B., Huijts, M., Hoogerwerf, M., Ferdinands, G., Harkema, A., Willemsen, J., Ma, Y., Fang, Q., Hindriks, S., Tummers, L. & Oberski, D. L. (2021). An open source machine learning framework for efficient and transparent systematic reviews. Nature Machine Intelligence, 3, 125–133. https://doi.org/10.1038/s42256-020-00287-7

`q1 · i?` · `design · r2`

Same simulation study, reporting the RRF@10% metric on the four labelled datasets: "the number of relevant abstracts found after reading 10% of the abstracts ranges from 70% to 100%".

> "Furthermore, the number of relevant abstracts found after reading 10% of the abstracts ranges from 70% to 100%."

## Discussion


## Related Claims
- [Rayyan's SVM-based prediction classifier achieves AUC = 0.87 and WSS@95 = 0.49 across 15 systematic review topics, saving about half the screening workload at 95% recall](rayyan-svm-classifier-auc-wss95.md) — related
- [The LR+SBERT model achieved the highest specificity and estimated time savings at 95% sensitivity among the tested learning algorithms](lr-sbert-highest-specificity-screening.md) — related
- [Applying trained ML algorithms to a follow-up meta-analysis reduced manual screening from 2373 to 711 abstracts and saved approximately two-thirds of screening time](ml-screening-reduces-workload-follow-up.md) — related
- [Sensitivity under mixed stopping criteria correlated positively with collection length in some strategy groups but not others](mixed-stopping-sensitivity-correlates-with-collection-length.md) — related
