---
type: claim
title: Tutors with Tutor CoPilot access prompted students to explain more, and encouraged them generically less, than control tutors; less answer-giving appeared only in secondary analyses
description: Tutors with Tutor CoPilot access prompted students to explain more, and encouraged them generically less, than control tutors; less answer-giving appeared only in secondary analyses
id: tutor-copilot-shifts-tutors-toward-understanding-fostering-strategies
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-12
evidence_strength: moderate
newest_evidence: 2025
sources:
  - id: rose-e-wang-2024
    resource: "https://doi.org/10.48550/arxiv.2410.03017"
    title: "Rose E. Wang, Ana T. Ribeiro, Carly D. Robinson, Susanna Loeb, and Dora Demszky. (2024). Tutor CoPilot: A Human-AI Approach for Scaling Real-Time Expertise. arXiv:2410.03017v2. https://arxiv.org/abs/2410.03017 [doi:10.48550/arxiv.2410.03017](https://doi.org/10.48550/arxiv.2410.03017)"
    author: Rose E. Wang, Ana T. Ribeiro, Carly D. Robinson, Susanna Loeb, and Dora Demszky
    q: 3
    i: "?"
    kind: causal
    rigour: 3
  - id: rose-e-wang-2025-2
    resource: "https://arxiv.org/abs/2410.03017"
    title: "Rose E. Wang, Ana T. Ribeiro, Carly D. Robinson, Susanna Loeb, and Dora Demszky. (2025). Tutor CoPilot: A Human-AI Approach for Scaling Real-Time Expertise. arXiv:2410.03017v2. https://arxiv.org/abs/2410.03017"
    author: Rose E. Wang, Ana T. Ribeiro, Carly D. Robinson, Susanna Loeb, and Dora Demszky
    q: 3
    i: "?"
    kind: causal
    rigour: 3
---

# Tutors with Tutor CoPilot access prompted students to explain more, and encouraged them generically less, than control tutors; less answer-giving appeared only in secondary analyses

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 2 causal `r3` · `q3`
> **Currency** · newest study 2025 · 1 of 2 entries checked against their sources (automated) · not reviewed by a person
> **Design limits** · Rose E. Wang 2025 (2): groups were assigned but students were analysed as independent (read from the study by two models, 2026-10-25)

## Subclaims
`q3 i?` In a logit regression on 241,005 classified tutor messages, treatment tutors used "prompting the student to explain" approximately 10% more than control tutors, and control tutors used generic encouragement approximately 10% more; both differences were robust across specifications and multiple-testing adjustments. [→ Rose E. Wang 2024](#rose-e-wang-2024)
`q3 i?` In an alternative specification (z-scored log odds, not accounting for repeated pairs), control tutors appeared to rely more on strategies that directly lead students to the solution or provide passive support, such as giving away the answer or providing the solution strategy; in the main specification, reduced answer-giving appeared only among the highest-rated and the most experienced treatment tutors. [→ Rose E. Wang 2025 (2)](#rose-e-wang-2025-2)

## Evidence

### Rose E. Wang 2024

Rose E. Wang, Ana T. Ribeiro, Carly D. Robinson, Susanna Loeb, and Dora Demszky. (2024). Tutor CoPilot: A Human-AI Approach for Scaling Real-Time Expertise. arXiv:2410.03017v2. https://arxiv.org/abs/2410.03017 [doi:10.48550/arxiv.2410.03017](https://doi.org/10.48550/arxiv.2410.03017)

`q3 · i?` · `causal · r3`

Classifier-based analysis of the RCT sessions' 350,000+ chat messages: fine-tuned classifiers (test F1 0.65–0.90) labeled strategies in 241,005 tutor messages, and a logit regression with standard errors clustered by student-tutor pair compared usage across conditions (Figure 3). No standardized effect size is printed for the strategy differences.

> "This strategy was used approximately 10% more in treatment sessions compared to control sessions. In contrast, control tutors were more likely to “encourage students in a generic way” compared to treatment tutors, using this strategy 10% more."

### Rose E. Wang 2025 (2)

Rose E. Wang, Ana T. Ribeiro, Carly D. Robinson, Susanna Loeb, and Dora Demszky. (2025). Tutor CoPilot: A Human-AI Approach for Scaling Real-Time Expertise. arXiv:2410.03017v2. https://arxiv.org/abs/2410.03017

`q3 · i?` · `causal · r3`

Alternative analysis of the same classified messages, using z-scored log odds that do not account for repeated student-tutor pairs (Figure 8). In the main regression, giving away the answer and giving the solution strategy did not differ significantly between the groups. The article characterizes control tutors' strategies as solution-focused and passive, which help students complete tasks but do less to develop deeper understanding. No effect size is printed for this contrast.

> "In contrast, control tutors tended to rely on strategies that focus on directly leading students to the solution or providing passive support."

## Discussion

## Related Claims

- [Automated feedback emails raise instructors' uptake of student contributions slightly, by about 7% of the control mean](automated-feedback-improves-teacher-uptake.md) — the general claim this finding bears on, with the studies behind it
- [Tutor Copilot Raises Exit Ticket Mastery 4Pp](tutor-copilot-raises-exit-ticket-mastery-4pp.md)
- [Tutor CoPilot's benefit is largest for lower-rated and less-experienced tutors (9 p.p. and 7 p.p.), diminishing as tutor effectiveness increases](tutor-copilot-benefits-concentrated-among-lower-rated-tutors.md) — related
- [Tutors perceive Tutor CoPilot as helpful for on-the-spot explanations but flag suggestions that are not grade-level appropriate and 'too smart'](tutors-perceive-tutor-copilot-helpful-but-grade-level-issues.md) — related
- [Human tutoring has a medium effect over no tutoring, and one small study found no reliable difference in learning when tutors only prompted students instead of explaining and giving feedback](tutoring-effectiveness-comes-from-scaffolding-and-feedback.md) — a broader claim this one bears on
- [Offloading work to AI costs learning: students given answers did well in practice but scored lower on an unassisted exam](gpt4-access-harms-learning-after-withdrawal.md) — a broader claim this one bears on
- [Limiting verbose Math Agent guidance sharply reduced answer giveaway but decreased cognitive engagement](math-agent-guidance-limit-tradeoff.md) — related
- [Giving an AI tutor student mastery data slightly raised conversation turns or next-item correctness, depending on the data given; gains from attempt-history summaries were within the margin of error](student-context-personalization-improves-tutor-metrics.md) — related
- [More than 70% of teachers' help giving to students with ASD consisted of providing direct feedback, explaining, or instructing](teacher-help-giving-dominantly-direct.md) — related
- [Tutor CoPilot access increased tutors' use of high-quality teaching strategies and produced significant student mastery gains, especially for lower-rated tutors' students](tutor-copilot-close-the-loop-learning-gains.md) — a broader claim this one bears on
- [Treatment students showed significantly higher teacher-rated classroom engagement, with an effect size of 0.47 SD, participating more in discussions and giving up less quickly](mooc-treatment-higher-classroom-engagement.md) — related
- [Human-human pair programming shows mixed results across quality, productivity, satisfaction, learning and cost; early human-AI pairing studies are mixed on quality and productivity, with little on learning or cost](pair-programming-mixed-outcomes-both-paradigms.md) — related
