---
type: claim
title: "MOOC peer graders who took a moderate time, about 20 minutes on most assignments, graded more consistently than those who took longer, and the fastest graders were unreliable and slightly generous"
description: "MOOC peer graders who took a moderate time, about 20 minutes on most assignments, graded more consistently than those who took longer, and the fastest graders were unreliable and slightly generous"
id: grading-time-sweet-spot-twenty-minutes
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-16
evidence_strength: moderate
newest_evidence: 2013
sources:
  - id: chris-piech-2013
    resource: "https://arxiv.org/abs/1307.2579"
    title: "Piech, C., Huang, J., Chen, Z., Do, C., Ng, A., & Koller, D. (2013). Tuned Models of Peer Assessment in MOOCs. arXiv:1307.2579. https://arxiv.org/abs/1307.2579"
    author: "Piech, C., Huang, J., Chen, Z., Do, C., Ng, A., & Koller, D."
    q: 1
    i: "?"
    kind: associational
    rigour: 1
---

# MOOC peer graders who took a moderate time, about 20 minutes on most assignments, graded more consistently than those who took longer, and the fastest graders were unreliable and slightly generous

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r1` · `q1`
> **Currency** · newest study 2013 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q1 i?` Students grading with time z-score around -0.25 have significantly lower residual standard deviations (p-value < 0.001, diff = 0.3 standard deviations) than students with time z-score > -0.20; snap graders (z-score < -0.30) are unreliable and tend to slightly inflate grades. [→ Chris Piech 2013](#chris-piech-2013)

## Evidence

### Chris Piech 2013

Piech, C., Huang, J., Chen, Z., Do, C., Ng, A., & Koller, D. (2013). Tuned Models of Peer Assessment in MOOCs. arXiv:1307.2579. https://arxiv.org/abs/1307.2579

`q1 · i?` · `associational · r1`

Observational analysis of tens of thousands of peer grades in the HCI datasets, comparing grading residual to time spent grading (Figure 4a). The article reports the sweet spot "corresponds to around 20 minutes grading" for most assignments and is only visible with normalized grading times. The residual is the distance from the model's estimated true score. Graders chose how long to spend, so this is an association and does not show that asking for 20 minutes would improve grading.

> "Students who grade assessments with a time that has a z-score of around -0.25 have signiﬁcantly lower residual standard deviations (withp-value< 0.001, diﬀ = 0.3 standard deviations) than students who take a long time to grade (i.e., time spent grading has a z-score > -0.20)."

## Discussion


## Related Claims
- [Pooling Repeated LLM Grades Does Not Improve Agreement on Short Answers](pooling-repeated-llm-grades-does-not-improve-agreement.md) — related
- [Higher-scoring students tend to be more reliable graders (except the very best), and students are least biased when grading peers with similar scores](grader-grade-relates-to-grading-reliability.md) — related
- [Ranking-based evaluation is more reliable and less manipulable than numeric rating, whose scores are noisy, inflated, and inconsistent](ranking-more-reliable-than-rating-peer-grading.md) — related
- [Adding a MOOC student's bias and reliability as a peer grader to their assignment grade improved prediction of who would take part in the next assignment, from an AUC of 0.93 to 0.98](grader-bias-reliability-predict-future-participation.md) — related
- [In MOOC peer grading with four grades per submission, correcting for each grader's bias gave 95% of the gain in accuracy, and modelling grader reliability added little](grader-bias-estimation-dominates-accuracy-gains.md) — related
- [Adjusting MOOC peer grades for each grader's bias and reliability cut grading error by 33% and 31% on two course offerings, compared with taking the median of four peer grades](probabilistic-peer-grading-reduces-rmse-over-30-percent.md) — related
