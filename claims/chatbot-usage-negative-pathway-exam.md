---
type: claim
title: "Students who used an AI chatbot more scored lower on the next exam, while use of a structured proof-review tool showed no significant association"
description: "Students who used an AI chatbot more scored lower on the next exam, while use of a structured proof-review tool showed no significant association"
id: chatbot-usage-negative-pathway-exam
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-21
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-12-24
sources:
  - id: chen-2026
    resource: "https://doi.org/10.1007/978-3-032-29763-1_41"
    title: "Chen, E., Judicke, S., Beigh, K., Tang, X., Wang, Y., Yuan, M., Xiao, Z., Li, C., Li, S., Luttmer, R., Singh, S., Yampolsky, M., Parikh, N., Zhao, Y., Chen, M., Huang, C., Mohanty, A., Johnson, G., Mackey, J., Lin, J., & Koedinger, K. (2026). Chat-Based Support Alone May Not Be Enough: Comparing Conversational and Embedded LLM Feedback for Mathematical Proof Learning. arXiv. [doi:10.1007/978-3-032-29763-1_41](https://doi.org/10.1007/978-3-032-29763-1_41)"
    author: "Chen, E., Judicke, S., Beigh, K., Tang, X., Wang, Y., Yuan, M., Xiao, Z., Li, C., Li, S., Luttmer, R., Singh, S., Yampolsky, M., Parikh, N., Zhao, Y., Chen, M., Huang, C., Mohanty, A., Johnson, G., Mackey, J., Lin, J., & Koedinger, K."
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Students who used an AI chatbot more scored lower on the next exam, while use of a structured proof-review tool showed no significant association

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · checked against its sources 2026-12-24 (automated, 1 of 1 entry) · not reviewed by a person
> **Design limits** · Chen 2026: the comparison group also received the intervention (read from the study by two models, 2026-11-21)

## Subclaims
`q2 i?` Chatbot usage was negatively associated with Midterm 3 performance after controlling for self-efficacy and Midterm 2, whereas proof-review usage was not significantly associated with it. [→ Chen 2026](#chen-2026)

## Evidence

### Chen 2026

Chen, E., Judicke, S., Beigh, K., Tang, X., Wang, Y., Yuan, M., Xiao, Z., Li, C., Li, S., Luttmer, R., Singh, S., Yampolsky, M., Parikh, N., Zhao, Y., Chen, M., Huang, C., Mohanty, A., Johnson, G., Mackey, J., Lin, J., & Koedinger, K. (2026). Chat-Based Support Alone May Not Be Enough: Comparing Conversational and Embedded LLM Feedback for Mathematical Proof Learning. arXiv. [doi:10.1007/978-3-032-29763-1_41](https://doi.org/10.1007/978-3-032-29763-1_41)

`q2 · i?` · `causal · r2`

Serial mediation analysis with bootstrapped confidence intervals (5,000 resamples) in the Midterm 2→Midterm 3 interval. The article reports chatbot usage "negatively associated with Midterm 3" while proof-review usage was not. Students chose how much to use each tool, and the authors caution that struggling students may both seek more chatbot help and score lower.

> "Critically, chatbot usage was negatively associated with Midterm 3 (B = −0.031, p = .011), whereas proof-review usage was not (B = 0.068, p = .312)."

## Discussion


## Related Claims
- [Bootstrapped indirect effects confirmed a partial mediation pathway from self-efficacy to Midterm 3 via chatbot usage, but not via proof-review usage](partial-mediation-self-efficacy-chatbot-pathway.md) — related
- [Students with lower Midterm 2 scores used both GPTutor tools more frequently during the subsequent interval](lower-prior-performance-higher-tool-usage.md) — related
- [Students who used LLMs on assignments scored significantly lower than non-users on the first midterm (large effect size), but this gap narrowed and was non-significant on the later midterms](llm-users-lower-midterm1-score-gap-narrowed.md) — related
- [Students whose LLM use was mostly student-driven support scored higher on Midterm 1 than LLM-driven users (about 10%), but the two groups converged on later midterms](student-driven-support-better-early-midterms.md) — related
