---
type: claim
title: Limiting verbose Math Agent guidance sharply reduced answer giveaway but decreased cognitive engagement
description: Limiting verbose Math Agent guidance sharply reduced answer giveaway but decreased cognitive engagement
id: math-agent-guidance-limit-tradeoff
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: mixed
newest_evidence: 2026
sources:
  - id: udeshi-2026
    resource: "https://doi.org/10.1007/978-3-032-29755-6_14"
    title: "Udeshi, T., Khazenzon, A., Khan, K., Breen, N., Corwin, R., DiGiano, C., Weatherholtz, K., Zaluski, M. (2026). Methodologies for Improving the Quality of AI Tutoring in K-12 Education. https://sites.google.com/khanacademy.org/aied2026supplementalmaterial/home [doi:10.1007/978-3-032-29755-6_14](https://doi.org/10.1007/978-3-032-29755-6_14)"
    author: Udeshi, T., Khazenzon, A., Khan, K., Breen, N., Corwin, R., DiGiano, C., Weatherholtz, K., Zaluski, M.
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Limiting verbose Math Agent guidance sharply reduced answer giveaway but decreased cognitive engagement

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person
> **Design limits** · Udeshi 2026: the intervention came bundled with another change (read from the study by two models, 2026-10-25)

## Subclaims
`q2 i?` Focusing the Math Agent on analyzing student math steps decreased tutor giving away the final answer by 85.5% ± 5.56% and time-to-first-token latency by 7.85% ± 0.57%, increased behavioral engagement by 7.66% ± 2.25%, but decreased cognitive engagement by 18.09% ± 7.45%. [→ Udeshi 2026](#udeshi-2026)

## Evidence

### Udeshi 2026

Udeshi, T., Khazenzon, A., Khan, K., Breen, N., Corwin, R., DiGiano, C., Weatherholtz, K., Zaluski, M. (2026). Methodologies for Improving the Quality of AI Tutoring in K-12 Education. https://sites.google.com/khanacademy.org/aied2026supplementalmaterial/home [doi:10.1007/978-3-032-29755-6_14](https://doi.org/10.1007/978-3-032-29755-6_14)

`q2 · i?` · `causal · r2`

Live experiment removing the Math Agent's verbose guidance section, hypothesizing it was no longer necessary with recent LLM improvements. The authors report the guidance section "previously was influencing the LLM response too much and diluting the main workflow system prompt."

> "Tutor giving away final answer decreased by 85.5% ± 5.56% ● Cognitive engagement decreased by 18.09% ± 7.45% ● Time to first token latency (P50) decreased by 7.85% ± 0.57% ● Behavioral engagement increased by 7.66% ± 2.25%"

## Discussion
Problems in the article itself, found on checking this page against it: The problem-attempt-history results are listed as significant, but both printed 95% intervals include zero (3.37% ± 3.79%; 2.49% ± 2.69%).

## Related Claims
- [Model selection experiments show newer models are not strict improvements, with component-specific effects on quality metrics](model-migration-component-specific-metric-effects.md) — related
- [Giving an AI tutor student mastery data slightly raised conversation turns or next-item correctness, depending on the data given; gains from attempt-history summaries were within the margin of error](student-context-personalization-improves-tutor-metrics.md) — related
- [Reducing Math Agent output and disabling it for non-math courses reduced latency and increased behavioral engagement](math-agent-reduction-livelatency-engagement-gains.md) — related
- [Prompting is a major source of AI-assisted cognitive effort: copying prompts reduces effort but not time, and verbose model responses can make AI-assisted completion slower than predicted](prompting-effort-and-verbose-response-costs.md) — related
- [Instances occurred where the Teacher LLM directly provided the final answer, bypassing the intended cognitive process, and can be programmatically filtered](collaborative-cheating-teacher-provides-answer.md) — related
- [Recent developments in instructional research and instructional design models support guidance during instruction](recent-design-models-support-guidance-during-instruction.md) — related
- [Adolescent students' stated pre-chat intentions with an AI math tutor tilt strongly toward scaffolded support rather than answer offloading](forethought-intentions-learning-oriented-genai-tutor.md) — related
- [Tutors with Tutor CoPilot access prompted students to explain more, and encouraged them generically less, than control tutors; less answer-giving appeared only in secondary analyses](tutor-copilot-shifts-tutors-toward-understanding-fostering-strategies.md) — related
- [GPT-4 generates targeted corrective feedback for 66% of student errors, but 35% of hints are too general, incorrect, or give away the answer](gpt4-feedback-66-percent-targeted-35-percent-flawed.md) — related
- [In one study of computer-assisted language learning, most students (85%) worked through error correction on their own, while lower-proficiency learners made more use of system help](learners-prefer-own-error-correction-85-percent.md) — related
