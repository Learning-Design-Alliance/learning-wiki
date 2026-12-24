---
type: claim
title: "Students questioning an LLM course agent tended to repeat the same kind of question, and only 3.92% of coded interactions reached higher-order thinking"
description: "Students questioning an LLM course agent tended to repeat the same kind of question, and only 3.92% of coded interactions reached higher-order thinking"
id: lower-order-self-transition-lock
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: li-2026
    resource: "https://doi.org/10.1186/s40594-026-00641-y"
    title: "Li, X., Liu, Z., Jiang, S., Chen, J., & Chen, W. (2026). The impact of an LLM-based educational agent on learning achievement, cognitive dynamics, and student perceptions in computer science education. International Journal of STEM Education. https://doi.org/10.1186/s40594-026-00641-y"
    author: "Li, X., Liu, Z., Jiang, S., Chen, J., & Chen, W."
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Students questioning an LLM course agent tended to repeat the same kind of question, and only 3.92% of coded interactions reached higher-order thinking

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` In student-agent interaction nearly every type of question, lower-order and higher-order alike, tended to be followed by another of the same type, and 3.92% of coded behaviors were higher-order (54.52% lower-order, 41.56% medium-order). [→ Li 2026](#li-2026)

## Evidence

### Li 2026

Li, X., Liu, Z., Jiang, S., Chen, J., & Chen, W. (2026). The impact of an LLM-based educational agent on learning achievement, cognitive dynamics, and student perceptions in computer science education. International Journal of STEM Education. https://doi.org/10.1186/s40594-026-00641-y

`q2 · i?` · `causal · r2`

Lag sequential analysis of student-agent logs (17,856 coded behaviors) shows the strongest self-transitions for Understand (z = 49.08) and Application (z = 51.48), which the authors interpret as learners locked in routine processing. Their own coding framework classes Application as medium-order, and higher-order codes also repeated themselves (Creating z = 25.97, Evaluate z = 26.44). In the control class, 31.37% of the 102 coded behaviors with the instructor were higher-order.

> "strong self-transition loops were observed within lower-order states, such as Understand (z = 49.08) and Application (z = 51.48), indicating that learners tend to become "locked" in routine information processing rather than progressing to Analysis or Creating"

## Discussion


## Related Claims
- [Student-agent interaction produced far more help-seeking but a non-uniform cognitive distribution dominated by lower-order engagement (54.52%), unlike the balanced distribution of student-instructor interaction](agent-context-lower-order-dominance.md) — a broader claim this one bears on
- [Student-agent interaction featured a significant Query-Evaluation-Query verification loop (RM-QR-EA), distinct from the linear QR-UN path of student-instructor interaction](query-evaluation-verification-loop.md) — related
- [High CT students used the AICA for code understanding and debugging while low CT students used it for direct answer retrieval](ct-groups-differ-aica-behavioral-patterns.md) — related
