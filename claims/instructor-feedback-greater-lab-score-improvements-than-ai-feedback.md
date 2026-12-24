---
type: claim
title: "In one small programming course, instructor feedback improved lab scores more than AI feedback; trials in other subjects find a teacher advantage on some outcomes and equivalence on others"
description: "In one small programming course, instructor feedback improved lab scores more than AI feedback; trials in other subjects find a teacher advantage on some outcomes and equivalence on others"
id: instructor-feedback-greater-lab-score-improvements-than-ai-feedback
status: review
generated:
  by: claude/unspecified
  at: 2026-12-24
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: er-2024
    resource: "https://doi.org/10.1111/bjet.13558"
    title: "Er, Erkan; Akçapınar, Gökhan; Bayazıt, Alper; Noroozi, Omid; Banihashem, Seyyed Kazem. (2024). Assessing student perceptions and use of instructor versus AI-generated feedback. British Journal of Educational Technology. https://doi.org/10.1111/bjet.13558"
    author: Er, Erkan; Akçapınar, Gökhan; Bayazıt, Alper; Noroozi, Omid; Banihashem, Seyyed Kazem
    q: 3
    i: "?"
    kind: causal
    rigour: 1
  - id: weidlich-et-al-2025
    resource: "https://doi.org/10.1016/j.caeo.2025.100300"
    title: "Weidlich, J., Gotsch, F., Schudel, K., Marusic-Würscher, C., Mazzarella, J., Bolten, H., Bütler, D., Luger, S., Wohlfender, B., & Merki, K. M. (2025). Teacher, peer, or AI? Comparing effects of feedback sources in higher education *Computers and Education Open, 9*, 100300. [https://doi.org/10.1016/j.caeo.2025.100300](https://doi.org/10.1016/j.caeo.2025.100300)"
    author: "Weidlich, J., Gotsch, F., Schudel, K., Marusic-Würscher, C., Mazzarella, J., Bolten, H., Bütler, D., Luger, S., Wohlfender, B., & Merki, K. M."
    q: 3
    i: 3
    n: 90 university students (31 teacher, 30 peer, 29 AI)
    kind: causal
    rigour: 2
  - id: deriba-et-al-2026
    resource: "https://doi.org/10.1007/s10209-025-01268-6"
    title: "Deriba, F. G., Saqr, M., & Tukiainen, M. (2026). Does the impact of GenAI persist in learning? comparing AI and instructor feedback on accessibility. *Universal Access in the Information Society, 25*(1), 29. [https://doi.org/10.1007/s10209-025-01268-6](https://doi.org/10.1007/s10209-025-01268-6)"
    author: "Deriba, F. G., Saqr, M., & Tukiainen, M."
    q: 2
    i: "?"
    n: 81 computer science undergraduates
    kind: causal
    rigour: 1
  - id: liu-shi-2026
    resource: "https://doi.org/10.3389/fpsyg.2026.1918748"
    title: "Liu, Y., & Shi, M. (2026). As effective as the teacher, but less motivating: a randomized controlled comparison of AI-generated and teacher feedback on students’ writing performance and intrinsic motivation. *Frontiers in Psychology, 17*, 1918748. [https://doi.org/10.3389/fpsyg.2026.1918748](https://doi.org/10.3389/fpsyg.2026.1918748)"
    author: "Liu, Y., & Shi, M."
    q: 3
    i: 0
    n: 190 undergraduates in the two feedback groups (287 analysed)
    kind: causal
    rigour: 2
---

# In one small programming course, instructor feedback improved lab scores more than AI feedback; trials in other subjects find a teacher advantage on some outcomes and equivalence on others

> **Claim** · [All claims](index.md)
> **Evidence** · 4 studies · 4 causal `r1`–`r2` · `q2`–`q3` · `i0`–`i3`
> **Currency** · newest study 2026 · 1 of 4 entries checked against their sources (automated) · not reviewed by a person

## Subclaims
`q3 i?` In a randomised controlled trial, students who received instructor feedback improved their lab scores significantly more than students who received AI feedback, controlling for midterm scores (group coefficient −4.97, p = 0.04). [→ Er 2024](#er-2024)
`q3 i3` With the source hidden, teacher feedback improved the argumentation and formal quality of a written assignment more than AI feedback, but not its content. [→ Weidlich et al. 2025](#weidlich-et-al-2025)
`q2 i?` In a web development course, instructor and AI feedback led to similar revised assignments, but the instructor group scored higher on an exam two months later. [→ Deriba et al. 2026](#deriba-et-al-2026)
`q3 i0` When feedback was matched in length and criteria, AI and teacher feedback produced equivalent essay revisions in a randomised trial. [→ Liu & Shi 2026](#liu-shi-2026)

## Evidence

### Er 2024

Er, Erkan; Akçapınar, Gökhan; Bayazıt, Alper; Noroozi, Omid; Banihashem, Seyyed Kazem. (2024). Assessing student perceptions and use of instructor versus AI-generated feedback. British Journal of Educational Technology. https://doi.org/10.1111/bjet.13558

`q3 · i?` · `causal · r1`

Robust ANCOVA (OLS with HC3 robust standard errors) on 35 students (18 instructor, 17 AI) in a randomised controlled trial, with change in lab scores as dependent variable and midterm scores as covariate. The group coefficient was −4.97 (p = 0.04); the midterm covariate was not significant (0.01, p = 0.83).

> "Given the coefficient for the group variable (−4.97) and its statistical significance ( p = 0.04), students who received AI feedback had a significantly lower average change in scores compared to those who received instructor feedback after accounting for their midterm scores."

### Weidlich et al. 2025

Weidlich, J., Gotsch, F., Schudel, K., Marusic-Würscher, C., Mazzarella, J., Bolten, H., Bütler, D., Luger, S., Wohlfender, B., & Merki, K. M. (2025). Teacher, peer, or AI? Comparing effects of feedback sources in higher education *Computers and Education Open, 9*, 100300. [https://doi.org/10.1016/j.caeo.2025.100300](https://doi.org/10.1016/j.caeo.2025.100300)

`q3 · randomised field experiment` · `i3 · large effect, d = 0.82, for argumentation quality` · `n=90 university students (31 teacher, 30 peer, 29 AI)` · `causal · r2`

Students in an education course revised a written assignment after feedback from a teacher, a peer or a custom GPT-4 system, without being told the source. With first-draft quality controlled, teacher feedback led to better argumentation than AI feedback (3.04 against 2.59, d = 0.82, p = .006) and better formal quality (d = 0.63, p = .049). Content quality did not differ by source (p = .591). The task was an academic text, not a programming lab.

> "difference between teacher feedback (M = 3.04, 95 % CI [2.84, 3.24]) and LLM feedback (M = 2.59, 95 % CI [2.38, 2.79]), t (84) = 3.15, p = .006, Cohen’s d = 0.82."

### Deriba et al. 2026

Deriba, F. G., Saqr, M., & Tukiainen, M. (2026). Does the impact of GenAI persist in learning? comparing AI and instructor feedback on accessibility. *Universal Access in the Information Society, 25*(1), 29. [https://doi.org/10.1007/s10209-025-01268-6](https://doi.org/10.1007/s10209-025-01268-6)

`q2 · quasi-experiment` · `i? · no effect size reported` · `n=81 computer science undergraduates` · `causal · r1`

Students in a web development course revised a website accessibility audit after written feedback from their instructor or from ChatGPT with a set prompt. Scores on the revised assignment did not differ (7.86 with instructor feedback, 8.03 with AI). On an exam two months later the instructor group scored higher (7.21 against 5.27 out of 10, p < 0.001). The authors call the study quasi-experimental and do not say how students were placed in groups.

> "The instructor-feedback group significantly outperformed the AI-feedback group in the delayed exam (W = 452.0, p < 0.001)."

### Liu & Shi 2026

Liu, Y., & Shi, M. (2026). As effective as the teacher, but less motivating: a randomized controlled comparison of AI-generated and teacher feedback on students’ writing performance and intrinsic motivation. *Frontiers in Psychology, 17*, 1918748. [https://doi.org/10.3389/fpsyg.2026.1918748](https://doi.org/10.3389/fpsyg.2026.1918748)

`q3 · randomised experiment with an equivalence test` · `i0 · negligible difference between AI and teacher, d = 0.01` · `n=190 undergraduates in the two feedback groups (287 analysed)` · `causal · r2`

Undergraduates in an academic writing course were randomised to feedback on an essay from a language model, from an instructor, or to no real feedback, and then revised it. Feedback was matched for length and criteria, and raters did not know the group. Revised essays scored the same after AI and teacher feedback (adjusted means 54.70 and 54.58 of 100, d = 0.01), within the equivalence margin of 0.35 standard deviations set in advance (p = 0.011). Both groups beat the control group. This was one revision of an essay, not gains across programming labs.

> "The two feedback conditions were statistically equivalent within a prespecified equivalence margin of ±0.35 standard deviations."

## Discussion

Studies of teacher and AI feedback do not agree. Teacher feedback did better on lab scores in this small programming trial, on argumentation and form (not content) in a written assignment, and on an exam two months later in a web development course, where the revised assignment itself did not differ. In the largest trial, with feedback matched in length and criteria, essay revisions were equivalent. The differences may lie in how the AI feedback was produced, the task and the timing of the test; no study here separates these.

## Related Claims
- [GPT-4 outperformed GPT-3.5 and human instructors in producing feedback containing effective feedback components such as feeding-up and process-level information](gpt4-outperforms-on-effective-feedback-components.md) — related
- [Learners receiving ChatGPT-generated hints showed statistically significant learning gains compared to a no-hint control in an online mathematics tutoring experiment](chatgpt-hints-significant-gains-versus-control.md) — related
- [Personalized ChatGPT-supported feedback in an augmented-reality quantum physics laboratory improved learning outcomes and directed visual attention](chatgpt-ar-lab-feedback-improves-outcomes.md) — related
- [Students' initial knowledge level (midterm scores) did not significantly influence improvement in lab scores, indicating it did not confound the feedback-source difference](midterm-knowledge-did-not-confound-feedback-use.md) — related
- [The ChatGPT group achieves significantly greater essay score improvement than the other three groups](chatgpt-greater-essay-score-improvement.md) — related
- [Reviews citing one randomised trial (Bastani et al. 2025) report that unrestricted GPT-4 access in high-school mathematics raised assisted practice performance but left students worse off after withdrawal](gpt4-access-harms-learning-after-withdrawal.md) — related
- [Individual reviewed studies reported statistically significant knowledge and skill gains from e-learning interventions compared with controls](elearning-significant-gains-individual-studies.md) — reports the opposite
- [ChatGPT feedback significantly improved university students' answer scores in an AR quantum cryptography lab experiment, with a large effect](chatgpt-feedback-improves-ar-quantum-crypto-lab-scores.md) — related
- [In the AIEB module, AI tool access showed no statistically significant difference in exam marks versus control, alongside reduced score variability.](aieb-ai-tool-no-score-improvement.md) — related
- [Negative affect toward received feedback did not differ significantly between the AI-assisted and self-generated feedback groups](no-significant-affect-difference-ai-peer-feedback.md) — related
- [ChatGPT usage for practical assignments did not statistically significantly affect lab work scores in a first-year object-oriented programming course](chatgpt-no-lab-work-score-difference.md) — related
- [Revised accessibility-audit assignment scores did not differ significantly between students given AI-generated and instructor feedback](ai-feedback-comparable-short-term-accessibility-assignment.md) — reports the opposite
- [Feedback source (human tutor vs GPT-4) had no significant effect on ENL students' posttest writing scores](feedback-source-no-posttest-effect-enl.md) — no significant difference between AI and human tutor feedback in second-language writing
- [Students who received instructor feedback scored higher on a delayed accessibility exam than students who received AI-generated feedback](instructor-feedback-beats-ai-feedback-delayed-accessibility-exam.md) — instructor feedback ahead on a later exam in a web development course
