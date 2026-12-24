---
type: principle
id: help-seeking
title: Help Seeking
description: "Learners gain more from available help when they ask for it at the right moments and use it to understand rather than to get the answer; feedback on how they seek help improves the seeking, but in the wiki's evidence it has not yet improved what they learn in the domain."
canonical: true
status: review
generated:
  by: claude/unspecified
  at: 2026-12-05
sources:
  - id: roll-2011
    resource: "https://doi.org/10.1016/j.learninstruc.2010.07.004"
    title: "Roll, I., Aleven, V., McLaren, B. M., & Koedinger, K. R. (2011). Improving students' help-seeking skills using metacognitive feedback in an intelligent tutoring system. Learning and Instruction, 21(2), 267–280"
    author: "Roll, I.; Aleven, V.; McLaren, B. M.; Koedinger, K. R."
  - id: koedinger-booth-klahr-2013
    resource: "https://doi.org/10.1126/science.1238056"
    title: "Koedinger, K. R., Booth, J. L., & Klahr, D. (2013). Instructional complexity and the science to constrain it. Science, 342(6161), 935–937"
    author: "Koedinger, K. R.; Booth, J. L.; Klahr, D."
---

# Help Seeking

> **Principle** · [All principles](index.md)
> **Evidence** · 49 claims (11 for, 36 mixed, 2 against) · 36 studies (15 causal, 12 associational, 5 review, 2 design, 1 quant-synthesis, 1 qualitative), `q1`–`q3` · 9 of 36 report an effect size · 47 claims rest on one study

## Conditional relationship

When help is available during practice (hints, a glossary, a teacher, a peer, an AI assistant), a learner who asks when they are stuck on something they cannot work out, reads the help, and uses it to understand the step tends to learn more than one who avoids help when they need it or clicks through to the answer. The LearnLab principles list treats this as an instructional principle (help seeking, Roll); the design moves are how help is offered and whether learners get feedback on how they use it.

The wiki's evidence qualifies it in three ways. **Seeking well can be taught, but learning has not followed:** in classroom geometry studies, a Help Tutor that gave feedback on help-seeking errors reduced those errors and made students read hints longer, some of it months after the feedback ended, while domain learning did not differ from control. **Who benefits:** in one study help seeking was associated with better outcomes for learners with low prior knowledge and not for those with high. **Goals and social setting shape it:** performance goals and a sense of threat go with avoiding help or seeking answers instead of explanations, and learners who are behind sometimes do not seek help because they do not see that they need it. The relationship between help seeking and learning in this page is largely associational; only the Help Tutor and a few other experiments manipulated anything.

## Fitting the design to a situation

Ask for three facts when the brief omits them: **what help will be available, and does it end in the answer (a bottom-out hint, a solution, an AI reply)?**, **how much do these learners already know about the task?**, and **is the goal the domain skill, or also becoming an independent learner who seeks help well?**

| If the brief says… | Then change… | Basis |
|---|---|---|
| Practice runs in a tutor with graded hints that end in the answer | Expect many students to click through to the answer; log hint levels and time per hint, and treat a fast run to the bottom-out hint as a help-seeking error rather than as use of help | [Most student actions did not follow the help-seeking model; clicking through hints was the most common error](../claims/help-seeking-error-rate-73-percent.md) [~M]; [Help-seeking errors were stable across units](../claims/help-seeking-errors-stable-across-units.md) [~M] |
| The goal includes better help seeking itself | Give feedback on help-seeking errors (asking too fast, skipping hint text, avoiding help when stuck) during practice; expect fewer errors, longer hint reading and fewer bottom-out requests while it runs, with some of it lasting after it stops | [Metacognitive feedback reduced help-seeking errors](../claims/metacognitive-feedback-improves-help-seeking-behavior.md) [+M]; [Comprehensive support reduced hint errors](../claims/study2-comprehensive-support-reduces-hint-errors.md) [+M]; [Help-seeking gains partly transferred after support ended](../claims/help-seeking-transfer-after-extended-support.md) [+M]; [Help Tutor feedback gave lasting help-seeking improvement](../claims/help-tutor-feedback-lasting-help-seeking-improvement.md) [+M] |
| The goal is the domain skill, and the plan relies on help-seeking feedback to raise it | Do not expect a domain gain from the feedback alone; in the classroom studies domain learning did not differ from control | [The Help Tutor had no effect on domain learning gains](../claims/help-seeking-feedback-no-domain-gain.md) [-M]; [No domain learning differences](../claims/help-tutor-no-domain-learning-gains.md) [-M]; [No effect on avoidance or paper measures](../claims/help-tutor-no-effect-avoidance-paper-measures.md) [~M] |
| Learners have little prior knowledge of the task | Make help easy to reach and expect it to matter most for them; for high-prior-knowledge learners the association was absent | [For low-knowledge learners, help seeking went with better outcomes](../claims/aptitude-process-interactions-help-seeking.md) [~M] |
| Some learners never ask, problem after problem | Watch for students who request no hint across a problem set while failing; they were more likely to wheel-spin. Offer help or a worked example to them rather than waiting for a request | [Hint avoidance related to wheel-spinning](../claims/hint-avoidance-related-greater-wheel-spinning.md) [~M] |
| Young learners or low achievers judge their own need | Do not rely on self-referral alone; some low-achieving second graders overestimated their ability and did not ask when they needed to. Check in on them | [Illusory confidence kept some low achievers from seeking help](../claims/low-achievers-illusory-confidence-no-help-seeking.md) [~M] |
| The class is driven by grades or competition (performance goals) | Frame the task around learning and say that asking is expected; performance-goal sixth graders sought help maladaptively more often, and adaptive help seeking predicted performance only for third graders given learning goals | [Performance goals went with maladaptive help seeking in sixth grade](../claims/performance-goals-maladaptive-help-seeking-sixth-graders.md) [~M]; [Adaptive help seeking helped third graders under learning goals](../claims/adaptive-help-seeking-performance-third-graders-learning-goals.md) [+M] |
| Learners turn to peers in class | Make the teacher visibly available as a helper; perceived teacher help predicted more adaptive and less answer-seeking help between peers later in the year | [Perceived teacher help predicted adaptive peer help seeking](../claims/teacher-help-predicts-adaptive-and-lower-expedient-help-seeking.md) [+M] |
| Help comes from a generative AI chatbot | Prompt learners to state what they are stuck on and to judge the answer before using it; chatbot users skipped diagnosing their question and evaluating the help | [Chatbot users bypassed metacognitive stages of help seeking](../claims/genai-chatbot-increased-executive-help-seeking-reduced-metacognition.md) [~M]; [AI help seeking is itself a skill](../claims/ai-help-seeking-is-a-skill.md) [~M] |
| An AI tutor gives hints and may be wrong | Saying the agent can make mistakes raised hint requests, with the system unchanged; decide whether more requests are what you want | [A fallibility warning increased hint requests](../claims/ai-fallibility-warning-increases-help-seeking.md) [~M] |
| Learners can choose between asking for help and answering "don't know" | Expect them to ask less than they withhold, and expect withholding, not help, to raise the accuracy of what they submit | [Help seeking was used less often than withholding](../claims/help-seeking-less-frequent-than-withholding.md) [~M]; [Withholding, not help seeking, raised output accuracy](../claims/withholding-improves-output-bound-accuracy-help-seeking-not.md) [~M] |
| A short session with an AI coach that guides how to ask | Use a coach that structures the request; in one small randomised study, the 30 of 40 participants who returned a week later had kept more of their knowledge gain with it, though gains right after the session did not differ significantly | [HelpCoach raised one-week retention](../claims/helpcoach-greater-knowledge-retention-one-week.md) [+M] |
| Learners study the final, bottom-out hint | Give time to read it; time on bottom-out hints correlated positively with learning, read as self-explaining the worked step | [Bottom-out hint time related to learning](../claims/bottom-out-hint-time-positive-learning-relation.md) [~M] |

## The evidence by question

Each question links a general claim whose page gathers the studies behind it in one table, a row per distinct study, with those that count against it. No effect is averaged.

- *Do learners who ask for more help, or use it more carefully, learn more?* [AHS is frequently positively associated with academic performance among preservice teachers, but one study found a negative association explained by help-abuse](../claims/ahs-academic-performance-mixed-pst.md) [~M]
- *Does feedback on how learners ask for help raise what they learn of the subject?* [Metacognitive help-seeking feedback did not improve domain-level learning gains in either study](../claims/help-seeking-feedback-no-domain-gain.md) [-M]
- *Are the learners who need help most the least likely to ask for it?* [Math achievement is negatively related to avoidance of help seeking, suggesting students who need help most are least likely to ask for it](../claims/math-achievement-negatively-related-avoidance-help-seeking.md) [~M]
- *Do learners ask for more and better help when the goal is to learn than when it is to look able?* [Children under salient task goals requested help for more unsolved puzzles than children under salient ego goals](../claims/task-goal-prompts-more-help-requests-than-ego-goal.md) [~W]
- *Do learners ask for on-demand help well when they need it, and can that be taught?* [Preliminary evidence suggests effective AI help-seeking is itself a skill whose benefits may be unevenly distributed among students, so access to an assistant is not equivalent to effective help-seeking](../claims/ai-help-seeking-is-a-skill.md) [~M]
- *Do hints given on demand at the step where the learner is stuck improve learning over working without them?* [Learners receiving ChatGPT-generated hints showed statistically significant learning gains compared to a no-hint control in an online mathematics tutoring experiment](../claims/chatgpt-hints-significant-gains-versus-control.md) [~M]

## Default design, while the dose is untested

A proposal. The wiki's claims test feedback on help seeking and describe who seeks help; none tests a hint structure or a schedule directly, so those steps are labelled.

1. **Offer graded help on demand:** a first hint that points at the relevant principle, a second that names the step, a last that gives it. Untested as a structure in the claims here; on-demand hints in tutors carry a positive average effect in one meta-analysis ([on-demand features showed significant effects](../claims/its-on-demand-features-significant-effects.md) [+M]).
2. **Make the answer cost a moment:** require the learner to read each hint level before the next opens. The Help Tutor feedback that lengthened hint reading is the nearest evidence (linked in the table above).
3. **Give feedback on help-seeking errors** during the first weeks: on asking before trying a familiar step, on skipping hint text, and on persisting without help after repeated errors. Evidence: the Help Tutor claims linked in the table above; no domain gain was found, so pair it with domain instruction rather than replacing any.
4. **Watch for the two extremes in the logs:** learners who click through to the answer and learners who never ask while failing. Untested as a policy; the claims above describe both patterns.
5. **Progression across sessions: feedback on, then off.** Run feedback for a unit or a month, then remove it and check whether hint reading and help-seeking errors hold. Untested as a schedule; the Roll studies supported months 1 and 3 and tested transfer in month 4.
6. **Frame asking as expected.** Say at the start that using help well is part of the task, and keep the teacher visible as a helper. Evidence: the goal and teacher-help claims linked in the table above, all associational.

## Observation, state and explanation

| Response | Plausible explanations | Observation that could change the interpretation |
|---|---|---|
| Requests every hint to the last within seconds | Gaming; answer-seeking; hints unreadable; genuinely lost | Time per hint level, and whether the learner can do the same step unaided next time |
| Never asks, keeps failing | Help avoidance (threat, stigma); illusory confidence; does not know help exists | Ask whether they knew about the help and how sure they were; offer it directly once |
| Asks often, succeeds with help, fails without it | Help used to get through, not to learn; task too far beyond current knowledge | An unaided changed item after the help; a step down in difficulty |
| Asks peers for answers, not explanations | Performance goals; time pressure; peers as the only helpers | Goal framing in the class; whether the teacher is seen as available |

## Evidence and qualifications

- The Help Tutor evidence is one research group's classroom studies in geometry (Roll et al. 2011 and Koedinger et al. 2008 on the claim pages, summarised in Aleven 2016). Help-seeking behaviour improved with effect sizes up to d = 1.47 on in-tutor error rates; domain learning did not differ.
- The goals, teacher-help and prior-knowledge claims are associational: they say who seeks help, not what seeking help causes.
- One observational study found high hint users scoring about 0.15 SD lower on an algebra posttest than matched low users ([high hint users scored lower](../claims/high-hint-users-lower-posttest-observational.md) [~M]); heavy use may mark struggle rather than cause lower scores.

## Claims

- [Seventh-grade girls asked for slightly fewer hints and made slightly fewer attempts per problem than boys in the same classes on ASSISTments maths homework, with no reliable difference detected in time spent or accuracy](../claims/girls-fewer-hint-requests-attempts-assistments.md) [~W]
- [Persistent students who asked for more than one answer-giving hint while leaving some problems without hints were more often stuck in unproductive persistence than persistent students overall](../claims/two-types-wheel-spinning-students-assistments.md) [~W]
- [In a mathematics tutoring log, students who went straight to a hint tended to spend less time on the question than students who attempted it](../claims/hint-takers-spend-less-time-than-attempters.md) [~W]
- [Over 12 weeks of graduated whole-class prompting on essay revision, one class of English learners went from mostly silence or requests for hints to mostly correcting errors on their own](../claims/reciprocity-shifted-toward-self-regulation.md) [~W]
- [Performance goals are significantly negatively correlated with instrumental help use both before and after feedback in an ILE](../claims/performance-goals-negative-instrumental-help-ile.md) [+W]
- [Age and academic achievement interacted in asking for global instrumental explanations, with low-achieving 2nd-graders most often asking none](../claims/age-achievement-interaction-instrumental-explanations.md) [~W]
- [Participants seek AI advice less frequently when accuracy carries monetary stakes](../claims/stakes-reduce-ai-advice-seeking.md) [~W]
- [Almost all students used help at least once, and more help was used before feedback than after wrong-answer feedback](../claims/help-use-descriptive-before-after-feedback.md) [~W]
- [Help-seeking's within-school effect on literacy varies by school location: positive in urban and suburban schools, negative in rural schools](../claims/help-seeking-literacy-varies-by-location.md) [~W]

## Examples

- [Encouraging Students to Ask for Help](../strategies/encouraging_students_to_ask_for_help.md)
- [Encouraging Help-Seeking Behavior](../strategies/encouraging_help-seeking_behavior.md)
- [Skip or negotiate help delivery to protect independence, but provide help when confidence is low](../strategies/conditional-help-delivery-tactic.md)
- [Teachers should explicitly explain how and when to seek help from peers and monitor expedient help exchanges](../strategies/teach-explicit-peer-help-seeking-norms.md)

## Related pages

- [Help-seeking](../strategies/help-seeking.md) (strategy) and [hints](../elements/hints.md) (element).
- [Prompted self-explanation](prompted-self-explanation.md): reading a bottom-out hint as a worked step to explain.
- [Self-regulated learning](self-regulated-learning.md): help seeking as a self-regulatory strategy.

## Further evidence, not yet read against this model

- [Adaptive help seeking is distinct from dependent help seeking](../claims/adaptive-versus-dependent-help-seeking.md) [~M]
- [Math achievement related negatively to avoiding help](../claims/math-achievement-negatively-related-avoidance-help-seeking.md) [~M]
- [Most of 15 computing students surveyed said they sometimes avoided asking for help even when they needed it](../claims/students-avoid-help-seeking-despite-need.md) [~W]
- [Help Tutor improved in-tutor help seeking for some action types](../claims/help-tutor-improved-in-tutor-help-seeking.md) [+M]
- [Help seeking indexed learning transfer](../claims/help-seeking-indexes-learning-transfer.md) [~M]
- [Uncontrolled hint use reduced learning](../claims/uncontrolled-hint-use-reduces-learning.md) [~M]
- [Help-seeking model construct validity](../claims/help-seeking-model-construct-validity.md) [~M]
- [Threats and benefits influence avoidance and adaptive help seeking](../claims/threats-benefits-influence-avoidance-benefits-predict-adaptive-help-seeking.md) [~M]
- [Dyads made fewer hint requests](../claims/dyads-fewer-hint-requests.md) [~M]
- [Joint explanation led to fewer on-demand hints](../claims/joint-explanation-fewer-on-demand-hints.md) [~M]
- [On-demand hint requests were rare and equivalent across conditions](../claims/on-demand-hint-requests-rare-and-equivalent.md) [~M]
- [Effort regulation buffers help seeking's link to AI dependency](../claims/effort-regulation-buffers-help-seeking-predicts-ai-dependency.md) [~M]
- [Children under salient task goals requested help for more unsolved puzzles than children under salient ego goals](../claims/task-goal-prompts-more-help-requests-than-ego-goal.md) [~W] — attached 2026-12-12 from Butler et al. (1995), which proposed "Present tasks as opportunities to learn and improve rather than as tests of ability to promote adaptive help seeking".
- [Task goals increased requests for instrumental hints but did not affect requests for executive solutions](../claims/task-goal-increases-hint-requests-not-solutions.md) [+W] — attached 2026-12-12 from Butler et al. (1995), which proposed "Present tasks as opportunities to learn and improve rather than as tests of ability to promote adaptive help seeking".

## Key Sources

- Roll, I., Aleven, V., McLaren, B. M., & Koedinger, K. R. (2011). Improving students' help-seeking skills using metacognitive feedback in an intelligent tutoring system. *Learning and Instruction, 21*(2), 267–280. [doi:10.1016/j.learninstruc.2010.07.004](https://doi.org/10.1016/j.learninstruc.2010.07.004)
- Koedinger, K. R., Booth, J. L., & Klahr, D. (2013). Instructional complexity and the science to constrain it. *Science, 342*(6161), 935–937. [doi:10.1126/science.1238056](https://doi.org/10.1126/science.1238056) — the LearnLab wiki's [help seeking principle](https://learnlab.org/mediawiki-1.44.2/index.php?title=Roll_help_seeking_principle) page lists its studies.
