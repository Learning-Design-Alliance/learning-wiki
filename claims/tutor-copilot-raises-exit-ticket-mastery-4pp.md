---
type: claim
title: Students whose tutors have access to Tutor CoPilot are 4 percentage points more likely to master lesson topics (pass exit tickets) in live K-12 math tutoring
description: Students whose tutors have access to Tutor CoPilot are 4 percentage points more likely to master lesson topics (pass exit tickets) in live K-12 math tutoring
id: tutor-copilot-raises-exit-ticket-mastery-4pp
aliases: [llm-suggestions-human-tutors-mastery-gain, situational-tutoring-guidance-raises-topic-mastery]
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-12
evidence_strength: strong
newest_evidence: 2026
sources:
  - id: rose-e-wang-2024
    resource: "https://doi.org/10.48550/arxiv.2410.03017"
    title: "Rose E. Wang, Ana T. Ribeiro, Carly D. Robinson, Susanna Loeb, and Dora Demszky. (2024). Tutor CoPilot: A Human-AI Approach for Scaling Real-Time Expertise. arXiv:2410.03017v2. https://arxiv.org/abs/2410.03017 [doi:10.48550/arxiv.2410.03017](https://doi.org/10.48550/arxiv.2410.03017)"
    author: Rose E. Wang, Ana T. Ribeiro, Carly D. Robinson, Susanna Loeb, and Dora Demszky
    q: 4
    i: "?"
    kind: causal
    rigour: 2
  - id: rose-e-wang-2025-2
    resource: "https://arxiv.org/abs/2410.03017"
    title: "Rose E. Wang, Ana T. Ribeiro, Carly D. Robinson, Susanna Loeb, and Dora Demszky. (2025). Tutor CoPilot: A Human-AI Approach for Scaling Real-Time Expertise. arXiv:2410.03017v2. https://arxiv.org/abs/2410.03017"
    author: Rose E. Wang, Ana T. Ribeiro, Carly D. Robinson, Susanna Loeb, and Dora Demszky
    q: 4
    i: "?"
    kind: causal
    rigour: 3
  - id: rose-e-wang-2025-3
    resource: "https://arxiv.org/abs/2410.03017"
    title: "Rose E. Wang, Ana T. Ribeiro, Carly D. Robinson, Susanna Loeb, and Dora Demszky. (2025). Tutor CoPilot: A Human-AI Approach for Scaling Real-Time Expertise. arXiv:2410.03017v2. https://arxiv.org/abs/2410.03017"
    author: Rose E. Wang, Ana T. Ribeiro, Carly D. Robinson, Susanna Loeb, and Dora Demszky
    q: 4
    i: "?"
    kind: causal
    rigour: 3
  - id: kirk-vanacore-2026
    resource: "https://doi.org/10.48550/arxiv.2602.19303"
    title: "Kirk Vanacore, Ryan S. Baker, Avery H. Closser, and Jeremy Roschelle. (2026). The Path to Conversational AI Tutors: Integrating Tutoring Best Practices and Targeted Technologies to Produce Scalable AI Agents. arXiv preprint. https://arxiv.org/abs/2602.19303 [doi:10.48550/arxiv.2602.19303](https://doi.org/10.48550/arxiv.2602.19303)"
    author: Kirk Vanacore, Ryan S. Baker, Avery H. Closser, and Jeremy Roschelle
    q: 3
    i: "?"
    kind: review
    rigour: 2
  - id: mutlu-cukurova-2026
    resource: "https://orcid.org/0000-0001-5843-4854"
    title: "Mutlu Cukurova. (2026). What do you mean by 'human–AI collaboration'? Prerequisite functions and the affordances needed to achieve it. Submitted to the Handbook of AI and the Future of Education. https://orcid.org/0000-0001-5843-4854"
    author: Mutlu Cukurova
    q: 2
    i: "?"
    kind: causal
    rigour: "?"
---

# Students whose tutors have access to Tutor CoPilot are 4 percentage points more likely to master lesson topics (pass exit tickets) in live K-12 math tutoring

> **Claim** · [All claims](index.md)
> **Evidence** · 4 studies (5 entries) · 3 causal `r2`–`r3`, 1 review `r2` · `q2`–`q4`
> **Currency** · newest study 2026 · 2 of 5 entries checked against their sources (automated) · not reviewed by a person
> **Design limits** · Rose E. Wang 2025 (2): groups were assigned but students were analysed as independent (read from the study by two models, 2026-10-25)

## Subclaims

`q4 i?` In the intent-to-treat analysis of a preregistered RCT (session exit tickets took the place of the initial preregistered outcome, end-of-year MAP math scores, which showed no significant improvement), students working with treatment tutors were 4 p.p. more likely to pass exit tickets (62%→66%, p<0.01). [→ Rose E. Wang 2024](#rose-e-wang-2024)
`q4 i?` Conditional on attempting, students were 3 p.p. more likely to pass the exit ticket (p<0.05); they were also 2 p.p. more likely to attempt it, a result not significant after the multiple-hypothesis correction. [→ Rose E. Wang 2025 (2)](#rose-e-wang-2025-2)
`q4 i?` In a 2SLS analysis of tutors who actually used the tool, students were 14 p.p. more likely to pass exit tickets (p<0.01). [→ Rose E. Wang 2025 (3)](#rose-e-wang-2025-3)

`q3 i?` Providing human tutors with real-time LLM-generated pedagogical suggestions increased the probability of students mastering knowledge components by 4 percentage points on average, particularly for lower-performing or less-experienced tutors. [→ Kirk Vanacore 2026](#kirk-vanacore-2026)

`q2 i?` In a randomised controlled trial of a human–AI system in live tutoring, situational-level real-time guidance for tutors raised students' topic mastery by four percentage points overall and by nine for students of lower-rated tutors. [→ Mutlu Cukurova 2026](#mutlu-cukurova-2026)

## Evidence

### Rose E. Wang 2024

Rose E. Wang, Ana T. Ribeiro, Carly D. Robinson, Susanna Loeb, and Dora Demszky. (2024). Tutor CoPilot: A Human-AI Approach for Scaling Real-Time Expertise. arXiv:2410.03017v2. https://arxiv.org/abs/2410.03017 [doi:10.48550/arxiv.2410.03017](https://doi.org/10.48550/arxiv.2410.03017)

`q4 · i?` · `causal · r2`

Intent-to-treat regression from the preregistered randomized controlled trial (900 tutors initially assigned, 783 with study sessions; 4,136 sessions), with student covariates and school-by-grade fixed effects. The article reports a significant positive treatment effect: "4 percentage points (p.p.) more likely to pass their exit tickets (p< 0.01". No standardized effect size is printed.

> "Students working with treatment tutors were 4 percentage points (p.p.) more likely to pass their exit tickets (p< 0.01, 62%→ 66% student passing rate from control to treatment)."

### Rose E. Wang 2025 (2)

Rose E. Wang, Ana T. Ribeiro, Carly D. Robinson, Susanna Loeb, and Dora Demszky. (2025). Tutor CoPilot: A Human-AI Approach for Scaling Real-Time Expertise. arXiv:2410.03017v2. https://arxiv.org/abs/2410.03017

`q4 · i?` · `causal · r3`

Same ITT analysis, secondary session-level measures from Table 1. Conditional passing was significant (p<0.05); the 2 p.p. rise in attempting the exit ticket "is not significant once we account for the multiple hypothesis correction". Both estimates are positive (3 and 2 percentage points), but the article prints no standardized effect size for either, so the magnitude is coded `i?`.

> "We also found that conditional on attempting an exit ticket, students were 3 p.p. more likely to pass it (p <0.05) when they worked with a tutor with access to Tutor CoPilot."

### Rose E. Wang 2025 (3)

Rose E. Wang, Ana T. Ribeiro, Carly D. Robinson, Susanna Loeb, and Dora Demszky. (2025). Tutor CoPilot: A Human-AI Approach for Scaling Real-Time Expertise. arXiv:2410.03017v2. https://arxiv.org/abs/2410.03017

`q4 · i?` · `causal · r3`

Two-stage least squares analysis disentangling actual use from mere access, summarised in the Results section after the main intent-to-treat estimate and detailed in Supplementary Information section H. Students of tutors who used the tool were "14 p.p. more likely to pass their exit tickets (p <0.01) on average". No standardized effect size is printed.

> "Supplementary Information section H reports treatment-on-the-treated results using a two-stage least square instrumental variable model to estimate the impact of using Tutor CoPilot during the session, rather than just having access to it, showing students were 14 p.p. more likely to pass their exit tickets (p <0.01) on average."

### Kirk Vanacore 2026

Kirk Vanacore, Ryan S. Baker, Avery H. Closser, and Jeremy Roschelle. (2026). The Path to Conversational AI Tutors: Integrating Tutoring Best Practices and Targeted Technologies to Produce Scalable AI Agents. arXiv preprint. https://arxiv.org/abs/2602.19303 [doi:10.48550/arxiv.2602.19303](https://doi.org/10.48550/arxiv.2602.19303)

`q3 · i?` · `review · r2`

The review reports this large-scale randomized controlled trial by Wang et al., a human-in-the-loop design where humans review and edit AI-generated messages. The printed gain is a positive "4 percentage points on average"; no standardized effect size is printed, so the magnitude is coded `i?`. The review does not name Tutor CoPilot, the population or the exit-ticket measure; it describes the outcome as mastering knowledge components, and those details come from the trial itself (Wang et al. entries above).

> "In a large-scale randomized controlled trial, Wang et al. [78] found that providing human tutors with real-time, LLM-generated pedagogical suggestions increased the probability of students mastering knowledge components by 4 percentage points on average."

### Mutlu Cukurova 2026

Mutlu Cukurova. (2026). What do you mean by 'human–AI collaboration'? Prerequisite functions and the affordances needed to achieve it. Submitted to the Handbook of AI and the Future of Education. https://orcid.org/0000-0001-5843-4854

`q2 · i?` · `causal · r?`

The chapter reports, citing Wang et al., a randomised controlled trial of a human–AI system in live tutoring in which "situational-level real-time guidance for tutors raised students' topic mastery by four percentage points overall", and by nine points for students of lower-rated tutors. The chapter does not name Tutor CoPilot, K-12 mathematics or the exit-ticket measure; those details come from the trial itself (Wang et al. entries above).

> "in a randomised controlled trial of a human–AI system in live tutoring, situational-level real-time guidance for tutors raised students' topic mastery by four percentage points overall, and by nine for the students of lower-rated tutors"

## Discussion



## Related Claims

- [Tutor Copilot No Significant Effects Secondary Outcomes](tutor-copilot-no-significant-effects-secondary-outcomes.md)
- [Tutor Copilot Benefits Concentrated Among Lower Rated Tutors](tutor-copilot-benefits-concentrated-among-lower-rated-tutors.md)
- [Tutors with Tutor CoPilot access prompted students to explain more, and encouraged them generically less, than control tutors; less answer-giving appeared only in secondary analyses](tutor-copilot-shifts-tutors-toward-understanding-fostering-strategies.md) — related
- [Tutors perceive Tutor CoPilot as helpful for on-the-spot explanations but flag suggestions that are not grade-level appropriate and 'too smart'](tutors-perceive-tutor-copilot-helpful-but-grade-level-issues.md) — related
- [In one RCT, a content-rich prompt-engineered generative AI chat tutor improved performance and engagement in a Harvard physics course](genai-chat-tutor-rct-physics-improved-performance.md) — related
- [In one uncontrolled pre-post study, tutors' probability of encountering pedagogical opportunities rose from 61.1% pre-training to 68.9% post-training, and execution quality within those opportunities rose from 65.5% to 68.1%](post-training-opportunity-and-execution-gains.md) — related
- [Human tutoring has a medium effect over no tutoring, and one small study found no reliable difference in learning when tutors only prompted students instead of explaining and giving feedback](tutoring-effectiveness-comes-from-scaffolding-and-feedback.md) — related
- [Human oversight remained necessary alongside AI-based tutoring, especially for misconceptions and advanced topics](human-oversight-necessary-alongside-ai-tutoring.md) — related
- [Only about 35% of GPT-4's feedback passes a simulated-student helpfulness test, which also rejects much feedback that human coders approved](gpt-feedback-passes-automated-helpfulness-35-percent.md) — related
- [The red/green sticky-note system for in-class support requests and exit-ticket feedback was popular and coincided with a rise in the Feedback criterion score from 0.47 to 1.32](sticky-note-formative-feedback-system.md) — related
- [Students given weekly access to the Rori AI math tutor showed substantially higher math growth scores than control students (d = 0.36, p < 0.001)](rori-ai-tutor-math-growth-gains.md) — related
- [Tutor CoPilot access increased tutors' use of high-quality teaching strategies and produced significant student mastery gains, especially for lower-rated tutors' students](tutor-copilot-close-the-loop-learning-gains.md) — a broader claim this one bears on
- [Students who do not master a skill quickly in ASSISTments or the Cognitive Tutor are likely to struggle and will probably never master the skill](slow-mastery-predicts-never-mastering.md) — related
