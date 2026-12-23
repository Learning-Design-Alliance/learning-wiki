---
type: claim
title: "Edhivo's automated evaluation is projected to save over 8 hours of open-ended grading for a 200-student assessment, assuming 5 minutes per student by hand"
description: "Edhivo's automated evaluation is projected to save over 8 hours of open-ended grading for a 200-student assessment, assuming 5 minutes per student by hand"
id: edhivo-grading-latency-reduction
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: weak
newest_evidence: 2026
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

# Edhivo's automated evaluation is projected to save over 8 hours of open-ended grading for a 200-student assessment, assuming 5 minutes per student by hand

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` For open-ended responses, cohort evaluation ran asynchronously in approximately 15–20 seconds, and even with a human audit phase the platform is projected to save over 8 hours for a 200-student assessment. [→ Moraish Kapoor and Jiawei Zhou 2026](#moraish-kapoor-and-jiawei-zhou-2026)

## Evidence

### Moraish Kapoor and Jiawei Zhou 2026

Moraish Kapoor and Jiawei Zhou. (2026). Edhivo: An AI-Native Platform for Scalable Assessment and Instant Feedback in Higher Education. https://arxiv.org/abs/2610.36654

`q2 · i?` · `design · r2`

Scalability analysis from the evaluation section: the evaluation model processes the entire cohort asynchronously in about 15–20 seconds; assuming a 5 min/student human baseline, the article calculates that the platform "reduces grading time by over 8 hours for a 200-student assessment" (Table 3). This is a projection: the pilot had 36 students.

> "Even including a human audit phase (estimated at 2.5 min/student), the platform reduces grading time by over 8 hours for a 200-student assessment (Table 3)."

## Discussion


## Related Claims
- [Automated evaluation of a 10-question assessment cost $0.00275 per student using GLM 4.7 Flash](edhivo-evaluation-unit-cost.md) — related
- [Human scoring and feedback for HDR takes about 11 minutes 30 seconds per learner, while GPT-based scoring and feedback is nearly instant](hdr-human-scoring-time-burden.md) — related
- [The AI feedback system returns responses in under a second for MCQs and about six seconds for open-ended questions, and its reusable prompt is roughly 2.77 times more time-efficient to prepare than equivalent educator text](ai-feedback-response-time-and-authoring-efficiency.md) — related
- [Automated AI assessment systems reduce grading time and improve evaluation consistency in nursing education](automated-ai-assessment-reduces-grading-time-bias.md) — a broader claim this one bears on
- [A pilot deployment of Edhivo supported high-frequency formative pre/post assessments across a full semester with a 36-student cohort](edhivo-pilot-high-frequency-formative-assessment.md) — related
- [Edhivo is estimated to cut assessment authoring from 30 minutes to about 5.2 minutes including human review](edhivo-authoring-time-savings.md) — related
