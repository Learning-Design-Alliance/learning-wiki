---
type: claim
title: Spaced recall quizzing improves long-term retention even when immediate feedback is not provided
description: Spaced recall quizzing improves long-term retention even when immediate feedback is not provided
id: testing-effect-persists-without-immediate-feedback
status: review
generated:
  by: claude/unspecified
  at: 2026-12-24
evidence_strength: moderate
newest_evidence: 2024
sources:
  - id: lindquist-2024
    resource: "https://doi.org/10.1007/s11251-024-09680-w"
    title: "Lindquist, D. S., Sparrow, B. E., & Lindquist, J. M. (2024). Spaced recall reduces forgetting of fundamental mathematical concepts in a post high school precalculus course. Instructional Science, 52, 859-878. https://doi.org/10.1007/s11251-024-09680-w"
    author: "Lindquist, D. S., Sparrow, B. E., & Lindquist, J. M."
    q: 3
    i: "?"
    kind: causal
    rigour: 2
  - id: greving-richter-2018
    resource: "https://doi.org/10.3389/fpsyg.2018.02412"
    title: "Greving, S., & Richter, T. (2018). Examining the Testing Effect in University Teaching: Retrievability and Question Format Matter. *Frontiers in Psychology, 9*, 2412. [https://doi.org/10.3389/fpsyg.2018.02412](https://doi.org/10.3389/fpsyg.2018.02412)"
    author: "Greving, S., & Richter, T."
    q: 3
    i: "?"
    n: 92 students in the short-answer analysis, 91 in the multiple-choice analysis
    kind: causal
    rigour: 2
  - id: olde-bekkink-et-al-2011
    resource: "https://doi.org/10.1007/s10459-011-9291-6"
    title: "Olde Bekkink, M., Donders, R., van Muijen, G. N. P., & Ruiter, D. J. (2011). Challenging medical students with an interim assessment: a positive effect on formal examination score in a randomized controlled study. *Advances in Health Sciences Education, 17*(1), 27–37. [https://doi.org/10.1007/s10459-011-9291-6](https://doi.org/10.1007/s10459-011-9291-6)"
    author: "Olde Bekkink, M., Donders, R., van Muijen, G. N. P., & Ruiter, D. J."
    q: 3
    i: 1
    n: 404 medical and biomedical students
    kind: causal
    rigour: 2
---

# Spaced recall quizzing improves long-term retention even when immediate feedback is not provided

> **Claim** · [All claims](index.md)
> **Evidence** · 3 studies · 3 causal `r2` · `q3` · `i1` small
> **Currency** · newest study 2024 · 2 of 3 entries checked against their sources (automated) · not reviewed by a person
> **Design limits** · Lindquist 2024: groups were assigned but students were analysed as independent (read from the study by two models, 2026-10-25)

## Subclaims
`q3 i?` The retention quizzes produced statistically significant improvements in long-term retention despite the study design preventing immediate feedback and not ensuring students reviewed delayed feedback. [→ Lindquist 2024](#lindquist-2024)
`q3 i?` In a university lecture, one round of quizzing without feedback beat rereading on tests up to 23 weeks later only for short-answer questions on content most students could recall; multiple-choice questions gave no benefit. [→ Greving & Richter 2018](#greving-richter-2018)
`q3 i1` In a cluster-randomised trial with 404 students, a short quiz without feedback raised scores on the quizzed topic three days later by a small amount (effect size 0.31); long-term retention was not tested. [→ Olde Bekkink et al. 2011](#olde-bekkink-et-al-2011)

## Evidence

### Lindquist 2024

Lindquist, D. S., Sparrow, B. E., & Lindquist, J. M. (2024). Spaced recall reduces forgetting of fundamental mathematical concepts in a post high school precalculus course. Instructional Science, 52, 859-878. https://doi.org/10.1007/s11251-024-09680-w

`q3 · i?` · `causal · r2`

Authors' interpretation of the main retention result in light of the feedback design: quizzes were graded automatically with scores and worked solutions released later the same day, with no class time for discussion. No effect size is printed.

> "This is worth noting because even without a way of providing immediate feedback or ensuring that students engaged with that feedback later, the RQs produced statistically significant improvements in students' long-term retention (see Sect. 3). Consequently, even in classroom situations where providing immediate feedback is not possible, quizzing alone is still effective in improving long-term retention."

### Greving & Richter 2018

Greving, S., & Richter, T. (2018). Examining the Testing Effect in University Teaching: Retrievability and Question Format Matter. *Frontiers in Psychology, 9*, 2412. [https://doi.org/10.3389/fpsyg.2018.02412](https://doi.org/10.3389/fpsyg.2018.02412)

`q3 · randomised field experiment` · `i? · no effect size reported` · `n=92 students in the short-answer analysis, 91 in the multiple-choice analysis` · `causal · r2`

In seven sessions of a university psychology lecture, students spent the last 10 minutes reviewing eight points by answering short-answer questions, answering multiple-choice questions, or reading summary statements, assigned at random each time. They got no feedback. Unannounced tests followed 1, 12 and 23 weeks after the last session. Short-answer questions beat rereading only for the content students found easiest to recall during practice (46 to 81% correct; one-tailed p = 0.032), not for medium or hard content. Multiple-choice questions showed no benefit (β = −0.42, p = 0.078, leaning towards rereading). The paper prints no scores by condition. Each point was quizzed once, so this is not a spaced series of quizzes like the one in the precalculus study.

> "Planned contrasts revealed a testing effect only for items with high retrievability (z = 1.85, p = 0.032, one-tailed) but not for items with medium (z = −0.74, p = 0.771, one-tailed) or low retrievability (z = −0.66, p = 0.746, one-tailed)"

### Olde Bekkink et al. 2011

Olde Bekkink, M., Donders, R., van Muijen, G. N. P., & Ruiter, D. J. (2011). Challenging medical students with an interim assessment: a positive effect on formal examination score in a randomized controlled study. *Advances in Health Sciences Education, 17*(1), 27–37. [https://doi.org/10.1007/s10459-011-9291-6](https://doi.org/10.1007/s10459-011-9291-6)

`q3 · cluster-randomised trial` · `i1 · small effect, 0.31 on the tested topic` · `n=404 medical and biomedical students` · `causal · r2`

Small work groups of second-year medical and biomedical students (404 analysed) were randomly given a seven-question multiple-choice quiz during a pathology session, once or twice, or no quiz. They got no explicit feedback on the results. On the course examination three days later, the quizzed groups scored 0.47 points higher out of 10 on the quizzed topic (p = 0.007, effect size 0.31) and 0.29 points higher overall. Taking the quiz twice within two hours was no better than once. The delay was three days and the quiz was not spaced over weeks, so this does not show long-term retention.

> "For the questions in the formal examination related to the topic of tumour pathology, the score amounted to 0.47 points higher (p = 0.007)"

## Discussion

All three studies found some benefit of quizzing without immediate feedback, but they are not the same test. The precalculus study used repeated quizzes with scores and solutions released later the same day, and measured retention after months. The two added studies gave no feedback at all and quizzed each point once or twice within a single session. One found a small gain after three days (Olde Bekkink et al. 2011). The other followed students for up to 23 weeks and found a gain only for short-answer questions on content most students could recall (Greving and Richter 2018). When many answers are wrong, or questions are multiple choice, leaving out feedback may remove the benefit. Other studies on this question were found but could not be read in full, so they are not weighed here: Greving et al. (2022); Hao et al. (2026).

## Related Claims

- [Classroom testing (quizzing) significantly boosts student academic achievement to a medium extent (g = 0.499).](classroom-quizzing-medium-effect-achievement.md) — the general claim this finding bears on, with the studies behind it
- [Spaced recall quizzing significantly improves overall post-test performance on fundamental mathematics, with no significant difference on the exam covering current material](spaced-recall-improves-posttest-without-harming-new-learning.md) — related
- [Weekly spaced recall quizzes on fundamental concepts significantly improve 6-month retention of those concepts in a precalculus course](spaced-recall-quizzes-improve-long-term-retention-fundamental-math-concepts.md) — related
- [Spaced retrieval practice produced better final retention than massed retrieval in laboratory experiments and one calculus course, despite lower success during practice, but not reliably across eight other STEM courses](spaced-retrieval-outperforms-massed-retrieval-despite-lower-initial-recall.md) — related
- [Spaced Retrieval Improves Retention](spaced-retrieval-improves-retention.md) — a broader claim this one bears on
- [Feedback Enhances Retrieval Practice](feedback-enhances-retrieval-practice.md) — related
- [Retrieval practice improves long-term retention](retrieval-practice-improves-retention.md) — related
- [The keyword method group significantly outperformed the traditional group on a delayed recall posttest three weeks later](keyword-method-delayed-recall-advantage.md) — related
- [Quiz improvement is interpreted by the authors as retention of workshop content, since students received no performance feedback between quizzes](quiz-gain-interpreted-as-content-retention.md) — a narrower finding that bears on this claim
- [Spaced and massed anatomy instruction produced no significant difference in long-term knowledge retention among DPT students](spaced-massed-anatomy-retention-null-dpt.md) — related
- [Medical students who studied the material before quizzing themselves rated their own recall higher than quiz-only students, with 20 more minutes per session](study-quiz-group-higher-recall-accuracy.md) — a narrower finding that bears on this claim
- [Increasing the spacing of retrieval practice improves within-semester retention of precalculus knowledge on the final exam](spacing-retrieval-practice-within-semester-precalc.md) — related
- [Secondary classes with weekly quizzes scored better on final exams than classes with only one or two quizzes](rosenshine-weekly-quizzes-better-final-exams.md) — related
- [Testing effects are strongest at long retention delays of several days to weeks](testing-effects-strongest-long-delays.md) — related
- [In applied classroom studies, immediate feedback on quizzes outperformed delayed feedback by 0.28 standard deviations on criterion examinations](applied-studies-immediate-feedback-es-028.md) — related
- [Testing effect operates in a realistic ongoing medical curriculum even without explicit feedback](testing-effect-in-ongoing-medical-curriculum.md) — a course trial without explicit feedback, tested after three days
- [Retrieval Failure Reduces Benefit](retrieval-failure-reduces-benefit.md) — why quizzing without feedback may fail when most answers are wrong
- [Retrieval practice with feedback yields higher recall than restudy, which yields higher recall than no-feedback retrieval practice](feedback-retrieval-outperforms-restudy-and-nrp.md) — a study in which retrieval without feedback did worse than restudy
