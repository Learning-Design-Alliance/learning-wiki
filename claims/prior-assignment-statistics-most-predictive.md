---
type: claim
title: "Students' records on their earlier assignments predicted whether they would complete their next online maths assignment better than counts of their daily actions did"
description: "Students' records on their earlier assignments predicted whether they would complete their next online maths assignment better than counts of their daily actions did"
id: prior-assignment-statistics-most-predictive
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-09
evidence_strength: weak
newest_evidence: 2023
recheck_by: 2026
sources:
  - id: adam-c-sales-2023
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/646"
    title: "Adam C. Sales, Ethan B. Prihar, Johann A. Gagnon-Bartsch, Neil T. Heffernan (2023). Using Auxiliary Data to Boost Precision in the Analysis of A/B Tests on an Online Educational Platform: New Data and New Results. Journal of Educational Data Mining, Volume 15, No 2. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/646"
    author: Adam C. Sales, Ethan B. Prihar, Johann A. Gagnon-Bartsch, Neil T. Heffernan
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# Students' records on their earlier assignments predicted whether they would complete their next online maths assignment better than counts of their daily actions did

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person · recheck by 2026: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In 5-fold cross-validation, neural networks predicted whether ASSISTments students would complete their next skill builder best from statistics on their previous assignments (AUC 0.755), almost as well from their overall prior statistics (0.743), and least well from daily action counts (0.658); combining all three gave a small further gain (0.770). [→ Adam C. Sales 2023](#adam-c-sales-2023)

## Evidence

### Adam C. Sales 2023

Adam C. Sales, Ethan B. Prihar, Johann A. Gagnon-Bartsch, Neil T. Heffernan (2023). Using Auxiliary Data to Boost Precision in the Analysis of A/B Tests on an Online Educational Platform: New Data and New Results. Journal of Educational Data Mining, Volume 15, No 2. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/646

`q2 · i?` · `associational · r2`

Four neural networks were trained on log data from ASSISTments students who were not in any experiment and compared by 5-fold cross-validation (Table 2). Completion accuracy ran from 0.743 (daily actions) to 0.774 (combined). None of the models predicted the number of problems needed to reach mastery well (R² of 0.007 to 0.048), and on that outcome prior student statistics did about as well as prior assignment statistics. No significance test of the differences between models is reported.

> "Based on Table 2, statistics on prior assignments were the most predictive of students' assignment performance, followed by the students' overall prior performance statistics, and then their daily action history, which was the least predictive of their performance on their next assignment. Combining these datasets together led to predictions of a higher quality than any individual dataset could achieve."

## Discussion


## Related Claims
- [Adding a MOOC student's bias and reliability as a peer grader to their assignment grade improved prediction of who would take part in the next assignment, from an AUC of 0.93 to 0.98](grader-bias-reliability-predict-future-participation.md) — related
- [Counting a student's total past correct answers and attempts improved prediction of the next answer, while counts by recent time window helped a neural network on two datasets but not logistic regression](time-window-features-null-for-lr-boost-nonlinear.md) — related
- [Logistic regression with well-chosen features predicted students' next answers best on four of nine tutoring datasets, and Deep Knowledge Tracing did on the other five](best-lr-and-dkt-lead-markov-methods-lag-nine-datasets.md) — related
