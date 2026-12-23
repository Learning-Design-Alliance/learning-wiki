---
type: claim
title: Automated evaluation of a 10-question assessment cost $0.00275 per student using GLM 4.7 Flash
description: Automated evaluation of a 10-question assessment cost $0.00275 per student using GLM 4.7 Flash
id: edhivo-evaluation-unit-cost
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: weak
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: moraish-kapoor-and-jiawei-zhou-2026
    resource: "https://arxiv.org/abs/2610.36654"
    title: "Moraish Kapoor and Jiawei Zhou. (2026). Edhivo: An AI-Native Platform for Scalable Assessment and Instant Feedback in Higher Education. https://arxiv.org/abs/2610.36654"
    author: Moraish Kapoor and Jiawei Zhou
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Automated evaluation of a 10-question assessment cost $0.00275 per student using GLM 4.7 Flash

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` At OpenRouter pricing for GLM 4.7 Flash, a 10-question assessment cost $0.00275 per student, and a 200-student cohort could be graded for under $0.55. [→ Moraish Kapoor and Jiawei Zhou 2026](#moraish-kapoor-and-jiawei-zhou-2026)

## Evidence

### Moraish Kapoor and Jiawei Zhou 2026

Moraish Kapoor and Jiawei Zhou. (2026). Edhivo: An AI-Native Platform for Scalable Assessment and Instant Feedback in Higher Education. https://arxiv.org/abs/2610.36654

`q2 · i?` · `design · r2`

Cost-efficiency analysis from the evaluation section, using per-question token counts and OpenRouter pricing for GLM 4.7 Flash to compute per-student and per-cohort costs (Table 4).

> "At OpenRouter pricing for GLM 4.7 Flash, a 10-question assessment costs $0.00275 per student, meaning a 200-student cohort can be graded for under $0.55 (Table 4)."

## Discussion


## Related Claims
- [Edhivo's automated evaluation is projected to save over 8 hours of open-ended grading for a 200-student assessment, assuming 5 minutes per student by hand](edhivo-grading-latency-reduction.md) — related
- [An on-premises LLM autograder graded a 200-student course at 1–3 minutes wall-clock time per submission across a full term](lata-onprem-autograder-throughput.md) — related
- [Human scoring and feedback for HDR takes about 11 minutes 30 seconds per learner, while GPT-based scoring and feedback is nearly instant](hdr-human-scoring-time-burden.md) — related
- [A pilot deployment of Edhivo supported high-frequency formative pre/post assessments across a full semester with a 36-student cohort](edhivo-pilot-high-frequency-formative-assessment.md) — related
