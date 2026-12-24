---
type: element
id: hints
title: Hints
description: Hints are partial prompts or cues that help learners continue a task without fully giving away the answer.
canonical: true
status: review
generated:
  by: codex/unspecified
  at: 2026-04-07
sources:
  - id: koedinger-2007
    resource: "https://doi.org/10.1007/s10648-007-9049-0"
    title: "Koedinger, K. R., & Aleven, V. (2007). Exploring the assistance dilemma in experiments with cognitive tutors. *Educational Psychology Review, 19*(3), 239-264"
    author: "Koedinger, K. R., & Aleven, V"
  - id: wood-1976
    resource: "https://doi.org/10.1111/j.1469-7610.1976.tb00381.x"
    title: "Wood, D., Bruner, J. S., & Ross, G. (1976). The role of tutoring in problem solving. *Journal of Child Psychology and Psychiatry, 17*(2), 89-100"
    author: "Wood, D., Bruner, J. S., & Ross, G"
---

# Hints

> **Element** · [All elements](index.md)
> **Evidence** · 42 claims (19 for, 21 mixed, 2 against) · 32 studies (16 causal, 7 design, 3 associational, 2 review, 2 qualitative, 1 quant-synthesis, 1 theoretical), `q1`–`q3` · 5 of 32 report an effect size · 40 claims rest on one study

## Description
Hints are partial prompts or cues that help learners continue a task without fully giving away the answer. They are useful when the design goal is to preserve productive struggle while reducing the chance of stuckness, confusion, or abandonment.

## Design Implications

### Context
#### Requirements
- **A task learners can still attempt**: Hints are most useful when learners retain meaningful work to do.
- **Graduated support**: Strong implementations move from light cueing to more explicit help only as needed.
- **Alignment to the misconception or step**: Hints need to target the actual obstacle.
#### Constraints
- **Over-helping**: Hints that reveal too much can bypass learning.
- **Weak targeting**: Generic hints frustrate learners if they do not address the real issue.

### Target Learners
- Learners who are engaged but temporarily stuck on a problem, procedure, or draft move.

### Target Learning Goals
- Maintain momentum while supporting independence and strategy use.

### Affordances
- [Scaffolding and Fading](../principles/scaffolding-and-fading.md)
- [Immediate Feedback](../principles/immediate-feedback.md)
- [Guided Practice](../principles/guided-practice.md)

### Claims
<!-- Claims bearing on this element, each a link to a claim page followed by its evidence tag, e.g. [+M] -->
- [K-12 learners preferred incremental hints and multiple attempts over immediately revealed solutions](../claims/learners-prefer-incremental-hints-over-solutions.md) [+W]
- [GPT-4 generates targeted corrective feedback for 66% of student errors, but 35% of hints are too general, incorrect, or give away the answer](../claims/gpt4-feedback-66-percent-targeted-35-percent-flawed.md) [~W]
- [Advanced students showed reduced attempts with all hint types, while novices did not clearly benefit and made slightly more submissions with Single-Issue Feedback](../claims/advanced-students-attempt-reduction-novices-not.md) [~W]
- [Learning gains showed significant main effects of hint condition and subject, with no significant condition-by-subject interaction](../claims/condition-subject-main-effects-no-interaction.md) [~W]
- [Persistence and performance costs concentrate among participants who used the AI to obtain direct solutions, while hint-users resemble controls](../claims/persistence-costs-concentrated-among-direct-solution-users.md) [+W]
- [Learning gains from ChatGPT-generated hints were not statistically significantly different from human tutor-authored hints, though ChatGPT gains were numerically higher in all subjects](../claims/chatgpt-gains-equivalent-human-tutor-hints.md) [~W]
- [Low-performing students access solutions more often than higher-performing students, while hint access does not differ across quartiles](../claims/solution-access-differs-hints-do-not.md) [~W]
- [Stimulus and phonemic cues did not notably help adult struggling readers name objects on the BNT](../claims/cues-did-not-help-adult-struggling-readers-naming.md) [-W]
- [Hint Factory MDP-generated hints gave correct next-step hints over 80% of the time and a pilot showed students solved more logic proofs with hints](../claims/hint-factory-mdp-hints-effective.md) [+W]
- [Feedback effects on time to solution did not differ significantly between novice and advanced students, though predicted trends suggest feedback was more beneficial for advanced students](../claims/no-significant-feedback-expertise-interaction.md) [~W]
- [Students incorrectly considered partially hinting images helpful](../claims/students-misjudge-hint-images-as-helpful.md) [~W]
- [Children give more disempowering help (right answers) to peers portrayed as incompetent and more empowering help (hints) to competent peers](../claims/children-disempowering-help-incompetent-peers.md) [~W]
- [Children aged 6–9 think peers who receive hints will learn more than peers who receive correct answers](../claims/children-hint-recipients-learn-more.md) [+W]
- [Children aged 7–9 give more empowerment help (hints) to competent peers and more non-empowerment help (answers) to incompetent peers](../claims/children-differentiate-help-by-peer-competence.md) [~W]
- [Assertions significantly increase unsolicited hint usage (justification and needed rates) over Messages for students regardless of prior proficiency](../claims/assertions-increase-unsolicited-hint-usage.md) [+M] — attached 2026-10-27 from Mehak Maniktala et al. (2020), which proposed "Assertions: unsolicited hint steps presented in the workspace as partially-worked example steps".
- [For low prior proficiency students, unsolicited hint usage rates correlate negatively with posttest solution length, while hint frequency does not correlate](../claims/hint-needed-rate-correlates-shorter-proofs-low-proficiency.md) [~W]
- [Students rarely request on-demand hints in this tutor, with no significant differences between conditions or proficiency groups](../claims/on-demand-hint-requests-rare-and-equivalent.md) [~W]
- [ITAP's average hint chain length (5.62 token edits) is shorter than the token length of the teacher solution (8.27), suggesting personalized paths](../claims/itap-hint-chains-shorter-than-teacher-solution.md) [~W]
- [In the hidden-wizard WOZ II study, students' reactions to the wizard's Slack hints were mostly positive, though some hints were read without discussion](../claims/woz2-hidden-wizard-hints-mostly-positive.md) [~W]
- [Next-Step hints outperform Waypoint hints during training on time, steps, accuracy, and score](../claims/next-step-hints-outperform-waypoints-training.md) [+W]
- [Next-Step hints outperform Waypoint hints on posttest total steps and accuracy](../claims/next-step-hints-outperform-waypoints-posttest.md) [+W]
- [Waypoint hints show lower justification and adoption rates than Next-Step hints](../claims/waypoints-lower-justification-adoption.md) [~M]
- [Hint-level feedback about violated domain principles produced faster and more effective learning than other feedback levels in SQL-Tutor](../claims/hint-level-feedback-superior-sql-tutor.md) [+W]
- [Uncontrolled hint use can considerably reduce students' learning and autonomous solving capacity](../claims/uncontrolled-hint-use-reduces-learning.md) [~W]
- [Adding hints to multiple-try feedback increases students' performance during the e-learning learning phase in an authentic university statistics course](../claims/hints-in-multiple-try-feedback-increase-learning-phase-performance.md) [+W]
- [Hints in multiple-try feedback marginally reduce students' metacognitive bias score](../claims/hints-marginal-bias-score-reduction.md) [+W]
- [Hints in multiple-try feedback reduce the likelihood of making errors during the learning phase](../claims/hints-in-multiple-try-feedback-reduce-learning-phase-errors.md) [+W]
- [Hints in multiple-try feedback do not significantly improve performance on the immediate test taken directly after the learning phase](../claims/hints-no-significant-immediate-testing-effect.md) [~W]
- [Most interviewed students did not use NNG 4's tutorial and hint options, and preferred harder game difficulty](../claims/nng4-tutorial-hint-largely-unused-preferred-difficulty.md) [~W]
- [Teachers and students expect PAs to scaffold self-regulated learning by providing hints and questions rather than directly giving solutions](../claims/pa-scaffolding-hints-not-solutions.md) [+W]
- [In one meta-analysis of U.S. K-12 studies, tutoring systems that offer worked examples or on-demand hints outperform classroom instruction](../claims/its-on-demand-features-significant-effects.md) [+W]
- [Students gave positive feedback on DPP and rated guided problem solving highly, but hints, chat, and participation-rate display were rated less useful](../claims/student-feedback-dpp-sceppsys.md) [-W]
- [University students rated GPT-generated programming hints positively, though a minority found them not useful](../claims/gpt-hints-rated-useful-programming.md) [+W] — attached 2026-11-19 from Maciej Pankiewicz et al. (2023), which proposed "RunCode automated assessment platform extended with GPT-3.5 hint generation via API".
- [On tasks with GPT hints enabled, the experimental group scored higher on successful submissions averaged across attempts, with statistically parallel improvement slopes](../claims/gpt-hints-higher-successful-submissions.md) [+W] — attached 2026-11-19 from Maciej Pankiewicz et al. (2023), which proposed "RunCode automated assessment platform extended with GPT-3.5 hint generation via API"; tests this page's relationship.
- [The EN→EN hint generation strategy yields the highest average student gains across setups](../claims/en-to-en-hint-strategy-highest-gains.md) [+W] — attached 2026-11-21 from Junior Cedric Tonga et al. (2025), which proposed "LLM-based student-tutor interaction simulation pipeline for multilingual math hinting".
- [Hint language substantially impacts student gains, with English hints generally most effective from larger tutors but native-language hints competitive in specific cases](../claims/hint-language-impacts-student-gains.md) [+W] — attached 2026-11-21 from Junior Cedric Tonga et al. (2025), which proposed "LLM-based student-tutor interaction simulation pipeline for multilingual math hinting".
- [In one ASSISTments video-versus-text hint experiment, choosing each student's hint with a model of individual effects had lower estimated policy risk than giving every student the same hint type](../claims/rcn-outperforms-ta-nt-cfr-assistments.md) [~W]
- [No reliable difference by age (under 22 or over 22) was detected in how much better IELTS candidates wrote with interactive rather than pre-scripted dynamic assessment hints](../claims/no-da-age-interaction-writing-accuracy.md) [~W]
- [In a mathematics tutoring log, students who went straight to a hint tended to spend less time on the question than students who attempted it](../claims/hint-takers-spend-less-time-than-attempters.md) [~W]
- [Undergraduates who practised Reversi with ordinary discs improved on practised and similar problems with or without move hints, but no reliable gain was detected when the discs were replaced by hard-to-read L shapes](../claims/two-types-of-germane-load-related-to-intrinsic-load.md) [~W]
- [Among students with no prior correctness, LLM-generated hints raise the odds of independently correcting a wrong answer versus correctness feedback alone (OR 1.15)](../claims/llm-hints-raise-immediate-correction-odds-struggling-students.md) [+W]

## The evidence by question

- *Do hints during practice improve learning over no hints, and do AI-written hints work as well as tutor-written ones?* [Learners receiving ChatGPT-generated hints showed statistically significant learning gains compared to a no-hint control in an online mathematics tutoring experiment](../claims/chatgpt-hints-significant-gains-versus-control.md) [+M]
- *Should help stop at a hint rather than give the solution, and what happens when learners can get the answer directly?* [Persistence and performance costs concentrate among participants who used the AI to obtain direct solutions, while hint-users resemble controls](../claims/persistence-costs-concentrated-among-direct-solution-users.md) [+M]

## Related Elements
- [Feedback](feedback.md)
- [Coaching](coaching.md)
- [Worked Examples](worked-examples.md)

## Patterns That Use This Element
- [Mastery Learning](../patterns/mastery-learning.md)
- [Game-Based Mastery Learning (e.g., Duolingo Pattern)](../patterns/game-based-mastery-learning.md)

## Examples

- A tutoring system offers a first hint that points to the next subgoal, then a later hint that shows the relevant formula.
- A writing teacher gives a prompt about evidence quality instead of rewriting the paragraph for the student.
- [Provide subgoal hints alongside step hints in proof construction](../strategies/subgoal-hints-in-proof-tutoring.md)
- [Sequence lightly scaffolded hints before heavily scaffolded hints so scaffolding fades](../strategies/light-then-heavy-scaffolded-hints.md)
- [Provide visual cues or hints for self-exploration before direct instruction to promote transfer in online tutorials](../strategies/cues-before-direct-instruction-online-tutorials.md)
- [Use AI tutor prompts that push students to generate their own answers rather than receive solutions](../strategies/ai-tutor-generate-answers-strategy.md)
- [Provide the AI scaffold after independent work as a second opinion, or on demand for less motivated learners](../strategies/ai-scaffold-second-opinion-on-demand.md)

## Key Sources
- Koedinger, K. R., & Aleven, V. (2007). Exploring the assistance dilemma in experiments with cognitive tutors. *Educational Psychology Review, 19*(3), 239-264. [https://doi.org/10.1007/s10648-007-9049-0](https://doi.org/10.1007/s10648-007-9049-0)
- Wood, D., Bruner, J. S., & Ross, G. (1976). The role of tutoring in problem solving. *Journal of Child Psychology and Psychiatry, 17*(2), 89-100. [https://doi.org/10.1111/j.1469-7610.1976.tb00381.x](https://doi.org/10.1111/j.1469-7610.1976.tb00381.x)
