---
type: claim
title: Higher-scoring students tend to be more reliable graders (except the very best), and students are least biased when grading peers with similar scores
description: Higher-scoring students tend to be more reliable graders (except the very best), and students are least biased when grading peers with similar scores
id: grader-grade-relates-to-grading-reliability
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-16
evidence_strength: moderate
newest_evidence: 2013
source_checked: 2026-12-24
sources:
  - id: chris-piech-2013
    resource: "https://arxiv.org/abs/1307.2579"
    title: "Chris Piech, Jonathan Huang, Zhenghao Chen, Chuong Do, Andrew Ng, Daphne Koller. (2013). Tuned Models of Peer Assessment in MOOCs. arXiv. https://arxiv.org/abs/1307.2579"
    author: Chris Piech, Jonathan Huang, Zhenghao Chen, Chuong Do, Andrew Ng, Daphne Koller
    q: 2
    i: "?"
    kind: associational
    rigour: 2
  - id: chris-piech-2013-2
    resource: "https://arxiv.org/abs/1307.2579"
    title: "Chris Piech, Jonathan Huang, Zhenghao Chen, Chuong Do, Andrew Ng, Daphne Koller. (2013). Tuned Models of Peer Assessment in MOOCs. arXiv. https://arxiv.org/abs/1307.2579"
    author: Chris Piech, Jonathan Huang, Zhenghao Chen, Chuong Do, Andrew Ng, Daphne Koller
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# Higher-scoring students tend to be more reliable graders (except the very best), and students are least biased when grading peers with similar scores

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · associational `r2` · `q2`
> **Currency** · newest study 2013 · checked against its sources 2026-12-24 (automated, 2 of 2 entries) · not reviewed by a person

## Subclaims
`q2 i?` Graders that score higher on assignments have close to monotonically decreasing biases, but students with the best grades (+1.75 z-score) are not as accurate as students who do very well (+0.75 z-score, p = 0.04). [→ Chris Piech 2013](#chris-piech-2013)
`q2 i?` Students are least biased when grading peers with similar scores; the best students significantly downgrade the worst submissions and the worst students notably inflate the best submissions. [→ Chris Piech 2013 (2)](#chris-piech-2013-2)

## Evidence

### Chris Piech 2013

Chris Piech, Jonathan Huang, Zhenghao Chen, Chuong Do, Andrew Ng, Daphne Koller. (2013). Tuned Models of Peer Assessment in MOOCs. arXiv. https://arxiv.org/abs/1307.2579

`q2 · i?` · `associational · r2`

Observational analysis of grader latent variables in the HCI datasets (Figure 2a), relating grader grade to grading residual statistics. The article reports higher-scoring students are more reliable graders, with the exception that +1.75 z-score students are less accurate than +0.75 z-score students (p = 0.04).

> "Graders that score higher on assignments have close to monotonically decreasing biases (Figure 2(a)). Getting a better grade on the homework in general makes students more reliable graders; with the notable exception that the students that get the best grades (+1.75 z-score) are not as accurate as the students who do very well (+.75 z-score,p = 0.04)."

### Chris Piech 2013 (2)

Chris Piech, Jonathan Huang, Zhenghao Chen, Chuong Do, Andrew Ng, Daphne Koller. (2013). Tuned Models of Peer Assessment in MOOCs. arXiv. https://arxiv.org/abs/1307.2579

`q2 · i?` · `associational · r2`

Observational analysis of grading residuals against gradee grade (Figure 2c) in the HCI datasets. The article reports least bias when grader and gradee have similar scores, with best students downgrading worst submissions and worst students inflating best submissions.

> "Finally, our results show that students are least biased when grading peers with similar score (Figure 2(c)). The best students signiﬁcantly downgrade the worst submissions and the worst students notably inﬂate the best submissions."

## Discussion

## Related Claims

- [Peer marks and grades show acceptably high reliability with teachers' marks in most comparison studies, but a substantial minority report low reliability](peer-assessment-adequate-reliability-most-studies.md) — the general claim this finding bears on, with the studies behind it
- [In a review of 42 studies, generative AI graded comparably to humans in 12 comparisons and worse in 11](llm-grading-mixed-against-human-raters.md) — related
- [Ranking-based evaluation is more reliable and less manipulable than numeric rating, whose scores are noisy, inflated, and inconsistent](ranking-more-reliable-than-rating-peer-grading.md) — related
- [Adjusting MOOC peer grades for each grader's bias and reliability cut grading error by 33% and 31% on two course offerings, compared with taking the median of four peer grades](probabilistic-peer-grading-reduces-rmse-over-30-percent.md) — related
