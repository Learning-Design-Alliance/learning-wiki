---
type: claim
title: "Adjusting MOOC peer grades for each grader's bias and reliability cut grading error by 33% and 31% on two course offerings, compared with taking the median of four peer grades"
description: "Adjusting MOOC peer grades for each grader's bias and reliability cut grading error by 33% and 31% on two course offerings, compared with taking the median of four peer grades"
id: probabilistic-peer-grading-reduces-rmse-over-30-percent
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

# Adjusting MOOC peer grades for each grader's bias and reliability cut grading error by 33% and 31% on two course offerings, compared with taking the median of four peer grades

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2013 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2016**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On the first HCI offering, probabilistic models reduced RMSE on ground-truth grade prediction from 7.95 to 5.30 (33%); on the second offering from 6.43 to 4.73 (31%). The comparison was the median of four peer grades, and the true grade was the mean of all the students who graded that submission, not the staff grade. [→ Chris Piech 2013](#chris-piech-2013)

## Evidence

### Chris Piech 2013

Piech, C., Huang, J., Chen, Z., Do, C., Ng, A., & Koller, D. (2013). Tuned Models of Peer Assessment in MOOCs. arXiv:1307.2579. https://arxiv.org/abs/1307.2579

`q2 · i?` · `design · r2`

Simulation-based evaluation on two Coursera HCI offerings (63,199 peer grades total), comparing probabilistic models against the median-of-four-peer-grades baseline on ground-truth submissions, three to five per assignment, each graded by about 160 students on average. The models were developed on the first offering and tested on the second. The article reports RMSE reductions of "33% from 7.95 to 5.30" and "31% from 6.43 to 4.73"; for the second offering, grades within 10pp rose from 88% to 97%.

> "In our experiments we are able to reduce the RMS error on our prediction of the ground truth grade by 33% from 7.95 to 5.30. Similarly, on the second oﬀering of the course we were able to reduce error by 31% from 6.43 to 4.73."

## Discussion

## Related Claims

- [Peer marks and grades show acceptably high reliability with teachers' marks in most comparison studies, but a substantial minority report low reliability](peer-assessment-adequate-reliability-most-studies.md) — the general claim this finding bears on, with the studies behind it
- [In MOOC peer grading with four grades per submission, correcting for each grader's bias gave 95% of the gain in accuracy, and modelling grader reliability added little](grader-bias-estimation-dominates-accuracy-gains.md) — related
- [Adding a MOOC student's bias and reliability as a peer grader to their assignment grade improved prediction of who would take part in the next assignment, from an AUC of 0.93 to 0.98](grader-bias-reliability-predict-future-participation.md) — related
- [Consensus-based reviewer weighting reduces peer-grading errors and tolerates bias in noisy environments](consensus-weighting-improves-peer-grading-accuracy.md) — related
- [MOOC peer graders who took a moderate time, about 20 minutes on most assignments, graded more consistently than those who took longer, and the fastest graders were unreliable and slightly generous](grading-time-sweet-spot-twenty-minutes.md) — related
- [Higher-scoring students tend to be more reliable graders (except the very best), and students are least biased when grading peers with similar scores](grader-grade-relates-to-grading-reliability.md) — related
- [Human Graders of Open-Ended Work Agree With Each Other Less Than Treating One Grade as Ground Truth Implies](human-graders-agree-less-than-single-grade-ground-truth-implies.md) — related
