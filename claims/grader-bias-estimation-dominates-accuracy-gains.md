---
type: claim
title: "In MOOC peer grading with four grades per submission, correcting for each grader's bias gave 95% of the gain in accuracy, and modelling grader reliability added little"
description: "In MOOC peer grading with four grades per submission, correcting for each grader's bias gave 95% of the gain in accuracy, and modelling grader reliability added little"
id: grader-bias-estimation-dominates-accuracy-gains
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
    kind: design
    rigour: 2
---

# In MOOC peer grading with four grades per submission, correcting for each grader's bias gave 95% of the gain in accuracy, and modelling grader reliability added little

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2013 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2016**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The single change of estimating each grader's bias (Model PG1-bias) is responsible for 95% of the reduction in RMSE against the median of four peer grades: from 7.95 to 5.42 on the first course offering, where the best model reached 5.30, and from 6.43 to 4.84 on the second, where the best reached 4.73. Modeling grader precision did little to improve performance. [→ Chris Piech 2013](#chris-piech-2013)

## Evidence

### Chris Piech 2013

Piech, C., Huang, J., Chen, Z., Do, C., Ng, A., & Koller, D. (2013). Tuned Models of Peer Assessment in MOOCs. arXiv:1307.2579. https://arxiv.org/abs/1307.2579

`q2 · i?` · `design · r2`

Simulation-based evaluation on the HCI datasets (Table 2): four peer grades were drawn at random for each ground-truth submission, and the estimated grade was compared with the mean grade of the many students who had graded it, not with the staff grade. The article reports that the bias-only model "is responsible for 95% of our reduction in RMSE", and that on a synthetic dataset generated from Model PG1, reliability is hard to estimate with only four grades per student, becoming notable only with more than 10 assignments graded.

> "But the single change that provides the most signiﬁcant gains in accuracy is obtained by estimating each grader's bias (Model PG1-bias ). This simple model is responsible for 95% of our reduction in RMSE."

## Discussion


## Related Claims
- [Adjusting MOOC peer grades for each grader's bias and reliability cut grading error by 33% and 31% on two course offerings, compared with taking the median of four peer grades](probabilistic-peer-grading-reduces-rmse-over-30-percent.md) — related
- [Adding a MOOC student's bias and reliability as a peer grader to their assignment grade improved prediction of who would take part in the next assignment, from an AUC of 0.93 to 0.98](grader-bias-reliability-predict-future-participation.md) — related
- [MOOC peer graders who took a moderate time, about 20 minutes on most assignments, graded more consistently than those who took longer, and the fastest graders were unreliable and slightly generous](grading-time-sweet-spot-twenty-minutes.md) — related
