---
type: claim
title: Earlier access to GPTutor was associated with higher homework scores but this benefit did not transfer to exam scores
description: Earlier access to GPTutor was associated with higher homework scores but this benefit did not transfer to exam scores
id: gptutor-earlier-access-homework-not-exam
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-21
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: chen-2026
    resource: "https://doi.org/10.1007/978-3-032-29763-1_41"
    title: "Chen, E., Judicke, S., Beigh, K., Tang, X., Wang, Y., Yuan, M., Xiao, Z., Li, C., Li, S., Luttmer, R., Singh, S., Yampolsky, M., Parikh, N., Zhao, Y., Chen, M., Huang, C., Mohanty, A., Johnson, G., Mackey, J., Lin, J., & Koedinger, K. (2026). Chat-Based Support Alone May Not Be Enough: Comparing Conversational and Embedded LLM Feedback for Mathematical Proof Learning. arXiv. [doi:10.1007/978-3-032-29763-1_41](https://doi.org/10.1007/978-3-032-29763-1_41)"
    author: "Chen, E., Judicke, S., Beigh, K., Tang, X., Wang, Y., Yuan, M., Xiao, Z., Li, C., Li, S., Luttmer, R., Singh, S., Yampolsky, M., Parikh, N., Zhao, Y., Chen, M., Huang, C., Mohanty, A., Johnson, G., Mackey, J., Lin, J., & Koedinger, K."
    q: 3
    i: 1
    kind: causal
    rigour: 2
  - id: chen-2026-2
    resource: "https://doi.org/10.1007/978-3-032-29763-1_41"
    title: "Chen, E., Judicke, S., Beigh, K., Tang, X., Wang, Y., Yuan, M., Xiao, Z., Li, C., Li, S., Luttmer, R., Singh, S., Yampolsky, M., Parikh, N., Zhao, Y., Chen, M., Huang, C., Mohanty, A., Johnson, G., Mackey, J., Lin, J., & Koedinger, K. (2026). Chat-Based Support Alone May Not Be Enough: Comparing Conversational and Embedded LLM Feedback for Mathematical Proof Learning. arXiv. [doi:10.1007/978-3-032-29763-1_41](https://doi.org/10.1007/978-3-032-29763-1_41)"
    author: "Chen, E., Judicke, S., Beigh, K., Tang, X., Wang, Y., Yuan, M., Xiao, Z., Li, C., Li, S., Luttmer, R., Singh, S., Yampolsky, M., Parikh, N., Zhao, Y., Chen, M., Huang, C., Mohanty, A., Johnson, G., Mackey, J., Lin, J., & Koedinger, K."
    q: 3
    i: "?"
    kind: causal
    rigour: 2
---

# Earlier access to GPTutor was associated with higher homework scores but this benefit did not transfer to exam scores

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q3` · `i1` small
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i1` Earlier access to GPTutor was associated with higher homework scores (small-to-medium standardized effect), but this benefit did not transfer to independent exam assessments. [→ Chen 2026](#chen-2026)
`q3 i?` No significant group differences were found on Midterm 2 or Midterm 3 exam scores by access condition. [→ Chen 2026 (2)](#chen-2026-2)

## Evidence

### Chen 2026

Chen, E., Judicke, S., Beigh, K., Tang, X., Wang, Y., Yuan, M., Xiao, Z., Li, C., Li, S., Luttmer, R., Singh, S., Yampolsky, M., Parikh, N., Zhao, Y., Chen, M., Huang, C., Mohanty, A., Johnson, G., Mackey, J., Lin, J., & Koedinger, K. (2026). Chat-Based Support Alone May Not Be Enough: Comparing Conversational and Embedded LLM Feedback for Mathematical Proof Learning. arXiv. [doi:10.1007/978-3-032-29763-1_41](https://doi.org/10.1007/978-3-032-29763-1_41)

`q3 · i1` · `causal · r2`

Mixed-effects regression on homework scores in a staggered-access study with 148 students. The article reports "a small-to-medium standardized effect (β = 0.23)" for earlier access on HW5–HW6 scores.

> "After adjustment, earlier access was associated with higher HW5–HW6 scores (B = 2.71, SE = 1.22, 95% CI[0.32, 5.09], p = .026), corresponding to a small-to-medium standardized effect (β = 0.23)."

### Chen 2026 (2)

Chen, E., Judicke, S., Beigh, K., Tang, X., Wang, Y., Yuan, M., Xiao, Z., Li, C., Li, S., Luttmer, R., Singh, S., Yampolsky, M., Parikh, N., Zhao, Y., Chen, M., Huang, C., Mohanty, A., Johnson, G., Mackey, J., Lin, J., & Koedinger, K. (2026). Chat-Based Support Alone May Not Be Enough: Comparing Conversational and Embedded LLM Feedback for Mathematical Proof Learning. arXiv. [doi:10.1007/978-3-032-29763-1_41](https://doi.org/10.1007/978-3-032-29763-1_41)

`q3 · i?` · `causal · r2`

OLS regressions predicting exam scores from condition controlling for Midterm 1 showed "no significant group differences"; equivalence was not tested.

> "In contrast, OLS regressions predictingMidterm 2andMidterm 3from condition (controlling forMidterm 1) showed no significant group differences (Midterm 2: B = −2.32, p = .134;Midterm 3: B = 2.46, p = .283)."

## Discussion

## Related Claims

- [Across 133 studies, mostly in higher education and with ChatGPT, learners who use a language model score higher on knowledge and skill outcomes than those who do not (g = 0.75), with widely varying results](qualification-moderators-role-duration.md) — the general claim this finding bears on, with the studies behind it
- [Students received significantly higher homework scores during GenAI-evaluation periods, but this advantage did not transfer to downstream exams](genai-homework-advantage-no-transfer.md) — possibly the same claim (merge candidate)
- [Prior GenAI-solution evaluation showed no significant benefit on exam problems structurally aligned with the homework, with the midterm comparison inconclusive due to a floor effect](genai-aligned-exam-null-floor-effect.md) — related
- [Timely feedback on homework increases learning, and computer platforms providing immediate feedback help teachers adapt](timely-feedback-improves-homework-learning.md) — related
