---
type: claim
title: "Adding a MOOC student's bias and reliability as a peer grader to their assignment grade improved prediction of who would take part in the next assignment, from an AUC of 0.93 to 0.98"
description: "Adding a MOOC student's bias and reliability as a peer grader to their assignment grade improved prediction of who would take part in the next assignment, from an AUC of 0.93 to 0.98"
id: grader-bias-reliability-predict-future-participation
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-16
evidence_strength: moderate
newest_evidence: 2013
recheck_by: 2016
sources:
  - id: chris-piech-2013
    resource: "https://arxiv.org/abs/1307.2579"
    title: "Piech, C., Huang, J., Chen, Z., Do, C., Ng, A., & Koller, D. (2013). Tuned Models of Peer Assessment in MOOCs. arXiv:1307.2579. https://arxiv.org/abs/1307.2579"
    author: "Piech, C., Huang, J., Chen, Z., Do, C., Ng, A., & Koller, D."
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# Adding a MOOC student's bias and reliability as a peer grader to their assignment grade improved prediction of who would take part in the next assignment, from an AUC of 0.93 to 0.98

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2013 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2016**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In a classification task predicting whether a student participates in the next assignment, adding grader bias and reliability to a linear classifier with the student's grade improved AUC from 0.93 to 0.98 (a 5pp improvement). This is a prediction, not evidence that grading peers keeps students in the course. [→ Chris Piech 2013](#chris-piech-2013)

## Evidence

### Chris Piech 2013

Piech, C., Huang, J., Chen, Z., Do, C., Ng, A., & Koller, D. (2013). Tuned Models of Peer Assessment in MOOCs. arXiv:1307.2579. https://arxiv.org/abs/1307.2579

`q2 · i?` · `associational · r2`

Classification experiment on HCI dataset logs predicting next-assignment participation (dropout), using a linear SVM with grade, bias, and reliability features (Figure 4b, AUC = 0.97605 for all features). The article does not say whether the AUC was computed on students held out from fitting. The authors' reading is that grader properties "capture a dimension of their engagement which is missed by their assignment grade".

> "Our results (Figure 4(b)) show that including grader bias and reliability improved our predictive ability by 5pp from an area under the curve (AUC) score of 0.93 to an AUC of 0.98."

## Discussion


## Related Claims
- [Adjusting MOOC peer grades for each grader's bias and reliability cut grading error by 33% and 31% on two course offerings, compared with taking the median of four peer grades](probabilistic-peer-grading-reduces-rmse-over-30-percent.md) — related
- [On the CASED challenge test set, all participating engagement-prediction methods converge near random-chance performance, with the best F1 Macro at 0.52](cased-challenge-methods-near-random-chance.md) — related
- [The Rasch assessment model demonstrates high discriminative performance with area under the curve of 0.93](rasch-model-high-discriminative-performance.md) — related
- [In MOOC peer grading with four grades per submission, correcting for each grader's bias gave 95% of the gain in accuracy, and modelling grader reliability added little](grader-bias-estimation-dominates-accuracy-gains.md) — related
- [Students' records on their earlier assignments predicted whether they would complete their next online maths assignment better than counts of their daily actions did](prior-assignment-statistics-most-predictive.md) — related
- [MOOC peer graders who took a moderate time, about 20 minutes on most assignments, graded more consistently than those who took longer, and the fastest graders were unreliable and slightly generous](grading-time-sweet-spot-twenty-minutes.md) — related
