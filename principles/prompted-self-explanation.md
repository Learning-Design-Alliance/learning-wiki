---
type: principle
id: prompted-self-explanation
title: Prompted Self-Explanation
description: "Prompting learners to explain the reasoning behind worked steps or text they study, rather than leaving them to study it alone, tends to improve understanding and transfer; the gain shrinks when time is equated and depends on the prompt's form, its timing and the learner's prior knowledge."
canonical: true
status: review
generated:
  by: claude/unspecified
  at: 2026-12-05
sources:
  - id: bisra-2018
    resource: "https://doi.org/10.1007/s10648-018-9434-x"
    title: "Bisra, K., Liu, Q., Nesbit, J. C., Salimi, F., & Winne, P. H. (2018). Inducing Self-Explanation: a Meta-Analysis. Educational Psychology Review, 30(3), 703–725"
    author: "Bisra, K.; Liu, Q.; Nesbit, J. C.; Salimi, F.; Winne, P. H."
  - id: rittle-johnson-loehr-2017
    resource: "https://doi.org/10.3758/s13423-016-1079-5"
    title: "Rittle-Johnson, B., & Loehr, A. M. (2017). Eliciting explanations: Constraints on when self-explanation aids learning. Psychonomic Bulletin & Review, 24, 1501–1510"
    author: "Rittle-Johnson, B.; Loehr, A. M."
  - id: chi-1989
    resource: "https://doi.org/10.1207/s15516709cog1302_1"
    title: "Chi, M. T. H., Bassok, M., Lewis, M., Reimann, P., & Glaser, R. (1989). Self-explanations: How students study and use examples in learning to solve problems. Cognitive Science, 13(2), 145–182"
    author: "Chi, M. T. H.; Bassok, M.; Lewis, M.; Reimann, P.; Glaser, R."
  - id: berthold-2009
    resource: "https://doi.org/10.1007/s11251-008-9051-z"
    title: "Berthold, K., Eysink, T. H. S., & Renkl, A. (2009). Assisting self-explanation prompts are more effective than open prompts when learning with multiple representations. Instructional Science"
    author: "Berthold, K.; Eysink, T. H. S.; Renkl, A."
  - id: koedinger-2009
    resource: "https://doi.org/10.4324/9780203876428-29"
    title: "Koedinger, K. R., Aleven, V., Roll, I., & Baker, R. (2009). In vivo experiments on whether supporting metacognition in intelligent tutoring systems yields robust learning. In Handbook of Metacognition in Education. Routledge"
    author: "Koedinger, K. R.; Aleven, V.; Roll, I.; Baker, R."
  - id: koedinger-booth-klahr-2013
    resource: "https://doi.org/10.1126/science.1238056"
    title: "Koedinger, K. R., Booth, J. L., & Klahr, D. (2013). Instructional complexity and the science to constrain it. Science, 342(6161), 935–937"
    author: "Koedinger, K. R.; Booth, J. L.; Klahr, D."
  - id: aleven-koedinger-2002
    resource: "https://doi.org/10.1207/s15516709cog2602_1"
    title: "Aleven, V. A. W. M. M., & Koedinger, K. R. (2002). An effective metacognitive strategy: Learning by doing and explaining with a computer-based Cognitive Tutor. Cognitive Science, 26(2), 147–179"
    author: "Aleven, V. A. W. M. M.; Koedinger, K. R."
---

# Prompted Self-Explanation

> **Principle** · [All principles](index.md)
> **Evidence** · 92 claims (52 for, 31 mixed, 9 against) · 59 studies (41 causal, 10 review, 3 theoretical, 2 quant-synthesis, 2 associational, 1 design), `q1`–`q4` · 23 of 59 report an effect size · 85 claims rest on one study

## Conditional relationship

When a learner studies a worked solution, a text or a diagram, asking them to explain to themselves why each step or statement holds, and how it connects to a principle, tends to produce better understanding and transfer than studying the same material without the request. The prompt is the design move; the learner's [self-explanation](../elements/self-explanation.md) is the activity it is meant to cause. This page is the principle behind that move, as the LearnLab instructional-principles list and Koedinger, Booth & Klahr (2013) state it; the element page describes the activity itself.

The relationship is qualified in four ways that the wiki's evidence records. **Time:** the average gain shrinks when the comparison condition gets the same time, and against extra practice problems at equal time it was not detected in elementary mathematics. **Form:** prompts that point the learner at the principle, or offer a partial explanation to complete, did better than open "explain this" prompts in one study, and children asked to explain rarely gave conceptual reasons on their own. **Timing and prior knowledge:** one review places prompts before instruction ahead of prompts during or after it, and in one apprenticeship study the better direction of the prompt (anticipating the next step, or explaining the last one) depended on prior knowledge. **Goal:** explaining helps learners abstract a general pattern, and can cost recall of details and exceptions. The [worked examples principle](worked-examples.md) is its nearest neighbour: much of the evidence prompts explanation of worked examples.

## Fitting the design to a situation

Ask for three facts when the brief omits them: **what will learners be studying when the prompt appears (a worked solution, a text, a diagram, their own attempt)?**, **is the goal a general principle and transfer, or exact recall of details?**, and **is there time to add explanation, or must it replace other practice at equal time?**

| If the brief says… | Then change… | Basis |
|---|---|---|
| Learners study worked examples or solved steps and the goal is transfer to new problems | Add a prompt at each example asking which principle or rule justifies a step, not only what the step does; expect a moderate average gain on immediate tests | [Prompting self-explanation improves understanding and problem solving on immediate tests](../claims/self-explanation-improves-conceptual-understanding.md) [+S]; [Prompting works across a range of instructional conditions](../claims/self-explanation-effective-across-instructional-conditions.md) [+M] |
| Practice happens in a step-based tutor (geometry, algebra) | Ask learners to name the reason for each step (the rule or theorem it uses) alongside the answer; expect the gain on explanation and on problems with missing information more than on routine answer items, where the explaining group did as well while completing half as many problems | [Static self-explanation prompts in the Geometry Cognitive Tutor](../claims/self-explanation-prompts-geometry-tutor-robust-learning.md) [+M]; [Prompts added to tutored practice, without extra time, were reported to improve explanation and conceptual transfer](../claims/self-explanation-prompts-improve-transfer.md) [+W]; [Answer items did not differ despite half as many problems](../claims/answer-items-no-difference-self-explanation-tutor.md) [+M]; [Explaining steps in the Geometry Cognitive Tutor raised pretest-to-post-test gains](../claims/self-explanation-cognitive-tutor-experiment1-gains.md) [+M] |
| Learners are novices with little prior knowledge of the principle | Use assisting prompts (a partial explanation with a gap to fill, or a choice among principles) rather than an open "explain why" | [The assisting self-explanation prompt effect](../claims/assisting-self-explanation-prompt-effect.md) [+M]; [Assisting prompts particularly foster conceptual knowledge](../claims/assisting-prompts-foster-conceptual-knowledge.md) [+M] |
| Young children (elementary mathematics) | Prompt explanation of a correct solution after instruction, and expect procedural transfer rather than conceptual gains; children rarely gave conceptual reasons, and when asked to invent a method and then explain it, more of them settled on an incorrect one | [Prompted self-explanation improved children's procedural transfer, and the benefit lasted two weeks](../claims/self-explanation-promotes-transfer-regardless-of-condition.md) [+M]; [Explaining during invention encouraged an incorrect procedure](../claims/self-explanation-can-encourage-incorrect-procedure-invention.md) [-M]; [Children rarely gave conceptual rationales](../claims/self-explanations-rarely-conceptual.md) [~M]; [Evidence is mixed for elementary pupils, and effects shrink at equal time](../claims/self-explanation-mixed-elementary.md) [~M] |
| Time is fixed, and explaining would replace practice problems | Do not assume the prompt wins; at equal time it has not beaten extra practice in elementary mathematics or a fixed-length video, and it adds 30–100% to study time when self-paced. Prefer it where transfer or explanation is the goal | [No benefit over extra practice at equal time](../claims/self-explanation-no-benefit-over-extra-practice.md) [-M]; [No benefit in instructional video when time was controlled](../claims/self-explanation-prompts-no-learning-benefit-controlled-time.md) [-M]; [Self-explanation substantially increases time on task](../claims/self-explanation-time-on-task-cost.md) [~M]; [With tutor time capped equally, the explaining group's advantage was marginal and sat on reason and missing-information items](../claims/self-explanation-cognitive-tutor-experiment2-time-controlled.md) [~W] |
| The goal is recall of specific facts, details or exceptions to a rule | Use retrieval practice rather than explanation prompts; explaining favoured the general pattern over item details and led learners to overlook exceptions | [Self-explanation promotes transfer of general patterns but can reduce recall of details](../claims/self-explanation-improves-transfer-reduces-detail-recall.md) [~M]; [Instructional explanations and retrieval practice can be equally or more effective](../claims/instructional-explanations-sometimes-equal-or-better-than-self-explanation.md) [~M] |
| Learners compare contrasting cases (two solution methods, two examples) | Add a prompt to explain the similarities and differences; the cases alone did not improve learning in the same study | [Prompts led students to notice more similarities and differences](../claims/self-explanation-improves-comparison-noticing.md) [+M]; [Prompts improved conceptual learning of fraction division](../claims/self-explanation-prompts-improve-conceptual-fraction-division-learning.md) [+M]; [Contrasting cases alone gave no benefit](../claims/contrasting-cases-alone-no-fraction-division-benefit.md) [~M] |
| Prompts can be placed before, during or after instruction | Place a prompt before instruction where possible; any placement helped in the review | [Prompts before instruction are most effective](../claims/self-explanation-prompts-before-instruction-most-effective.md) [+M] |
| Learners study a video model of a procedure (vocational diagnosis) | Choose the prompt's direction by prior knowledge: anticipating the next step for learners with more prior knowledge, explaining the step just shown for those with less | [Prior knowledge moderated the better prompt direction](../claims/prior-knowledge-moderates-prompt-direction-strategy-description.md) [~M] |
| Explanations must be written without looking back at the material (closed book) | Keep the material visible while learners explain, unless they were first prompted to process it actively; closed-book prompts reduced the number of explanations, which carried the immediate advantage | [Closed-book prompts reduced self-explanations without prior active processing](../claims/closed-book-prompts-reduce-self-explanations-without-active-processing.md) [~M]; [Generated explanations mediated the open-book advantage](../claims/self-explanations-mediate-open-book-immediate-advantage.md) [+M] |
| Heuristic worked examples for modelling tasks in lower secondary | Expect no added benefit from prompts on top of the examples, and possibly a cost; check the load the prompts add | [Prompts added no benefit to heuristic worked examples](../claims/self-explanation-prompts-no-added-benefit.md) [-M]; [Prompts increased intrinsic and extraneous load in video learning](../claims/self-explanation-prompts-increase-intrinsic-extraneous-load.md) [~M] |
| Explanations can be read and answered automatically (an LLM or tutor gives feedback) | Ask for an open explanation and return feedback on it; a menu of explanations did not differ from control in the same experiment, and ordinary problem accuracy did not change | [Open-ended explanation with LLM feedback raised transfer explanation quality](../claims/llm-open-ended-self-explanation-nei-transfer-explanation-quality.md) [+M]; [No difference on ordinary post-test accuracy](../claims/no-condition-difference-post-test-problem-solving-accuracy.md) [~M] |
| Several units follow one another in a course (physics) | Keep prompting in the first unit even if the later unit has none; in one study prompting in electricity accelerated learning of magnetism | [Prompting accelerated future learning in physics](../claims/self-explanation-accelerated-future-learning-physics.md) [+M] |
| The learners are adults or university students | Carry the average gain over with more confidence than for children; the meta-analytic effect was largest at university level | [Effects are slightly smaller for elementary and high school than university](../claims/self-explanation-mixed-elementary.md) [~M] |

## The evidence by question

Each question links a general claim whose page gathers the studies behind it in one table, a row per distinct study, with those that count against it. No effect is averaged.

- *Does prompting learners to explain what they study or solve improve their understanding, and on which outcomes?* [Prompting learners to self-explain improves understanding and problem solving on immediate tests by a moderate average amount, with little evidence yet on delayed or classroom gains.](../claims/self-explanation-improves-conceptual-understanding.md) [+S]
- *When is self-explaining worth its extra time, and what can it cost compared with being given an explanation or practising retrieval?* [Self-explanation prompts beat unguided studying for equal time, but show no overall advantage over instructional explanations and can be weaker than repeated testing](../claims/instructional-explanations-sometimes-equal-or-better-than-self-explanation.md) [~M]
- *Does prompting learners to self-explain help them solve new kinds of problems, and does that last?* [Prompted self-explanation improves children's procedural transfer on mathematical equivalence problems regardless of instructional condition, and the benefit persists over a 2-week delay](../claims/self-explanation-promotes-transfer-regardless-of-condition.md) [+M]
- *When learners already study worked examples, does adding self-explanation prompts help them learn more?* [Self-explanation prompts improve undergraduates' conceptual learning of fraction division from worked examples](../claims/self-explanation-prompts-improve-conceptual-fraction-division-learning.md) [+M]
- *Do learners who explain better, or more, learn more?* [Learning gains from worked-out examples are substantially predicted by qualitative differences in self-explanation characteristics even when time-on-task is controlled](../claims/self-explanation-quality-predicts-learning-gains.md) [+M]
- *Which kinds of self-explanation prompt produce the best explanations and learning?* [The assisting self-explanation prompt effect: assisting prompts elicit high-quality self-explanations and deep understanding](../claims/assisting-self-explanation-prompt-effect.md) [+M]
- *Does self-explaining help learners judge how well they understand?* [A self-explanation instruction during rereading improves monitoring accuracy for all readers above mere rereading (Experiment 2)](../claims/self-explanation-improves-metacomprehension-accuracy.md) [+M]

## Default design, while the dose is untested

A proposal a designer can act on and revise. The wiki's claims test whether a prompt helps, and which form; none of them tests the number of prompts or the progression across sessions, so those steps are labelled untested.

1. **Prompt on the material that carries the principle.** Attach the prompt to a worked step, a diagram or a short passage, not to a whole lesson. Evidence: the claims in the first two rows of the table above.
2. **Ask for the reason, and name the kind of reason.** "Which rule or principle makes this step correct?" rather than "explain this". For novices, give the start of the explanation or a short list of principles to choose from. Evidence: the assisting-prompt claims and, for young children, the finding that they rarely gave conceptual reasons, both linked in the table above.
3. **Let the learner see the material while explaining.** Evidence: the closed-book row of the table above.
4. **Return feedback on the explanation** where a tutor, a peer or a system can read it, and supply the correct reason when the learner's is wrong. Evidence: the LLM-feedback claim in the table above, one experiment; for children inventing methods, the incorrect-procedure finding in the same table is the reason not to leave a wrong explanation standing.
5. **Dose within a session: one prompt per worked example or per key step,** not per line. Untested; the claims do not compare prompt counts.
6. **Progression across sessions: assisting prompts early, open prompts later, then fade the prompts** once the learner's explanations name the right principle unprompted on two or three consecutive examples. Untested; the fading criterion is a proposal, and it borrows the fading idea from the [worked examples principle](worked-examples.md).
7. **Budget the time.** Expect self-paced explaining to take 30–100% longer than studying alone; if time is fixed, decide what it replaces. Evidence: the time-on-task claim in the table above.

## Observation, state and explanation

Record what the learner wrote or said under stated conditions (prompt form, material visible or not, time allowed). The quality of an explanation is an observation; "understands the principle" is an inference from it.

| Response | Plausible explanations | Observation that could change the interpretation |
|---|---|---|
| Paraphrases the step ("then I subtracted 3") without a reason | Prompt read as "describe"; principle unknown; low effort | Re-prompt with an assisting prompt naming the kind of reason; if the learner then picks the right principle, the open prompt, not the knowledge, was the problem |
| Names the right principle on studied examples, fails a changed problem | Principle recalled as a label tied to surface features; transfer not yet built | Give a problem with the same principle and different surface, and ask for the principle before the answer |
| Gives a confident but wrong reason | A misconception expressed in the explanation; an invented procedure | Ask the learner to apply their reason to a case where it gives the wrong answer; supply the correct reason afterwards |
| Writes long explanations, learns little | Explanations correlated with prior knowledge rather than gain; effort spent on wording | Score explanation content (principle named, step justified) rather than length; [quality, not quantity, predicted gains](../claims/self-explanation-quality-predicts-learning-gains.md) [+M] in one study |
| Skips or games the prompt | Time pressure; prompt seen as busywork; game context | Look at time per prompt and at whether answers are copied; check whether the prompt is required for progress |

These probes can shift confidence among explanations; a single response does not identify a cause.

## Evidence and qualifications

- [Average effect](../claims/self-explanation-improves-conceptual-understanding.md) [+S]: across 69 effect sizes from 64 reports, prompting self-explanation improved learning by g = .55 across task types, subjects and levels ([Bisra et al. 2018](https://doi.org/10.1007/s10648-018-9434-x)). A narrative review of mathematics finds the classroom and delayed evidence much thinner than the immediate laboratory evidence (Rittle-Johnson 2017 on the claim page).
- [Time-equated effect](../claims/self-explanation-mixed-elementary.md) [~M]: a later meta-analytic summary reports 0.55 falling to 0.41 SD when time on task is equated, and 0.48 elementary, 0.43 high school, 0.61 university. These are between-condition averages, not a forecast for one learner.
- [Alternatives](../claims/instructional-explanations-sometimes-equal-or-better-than-self-explanation.md) [~M]: across six studies, prompted self-explanation with worked examples did not differ from receiving instructional explanations; retrieval practice did better for long-term retention. The principle claims an advantage over studying without the prompt, not over every alternative.
- [Prompt form](../claims/assisting-self-explanation-prompt-effect.md) [+M]: the assisting-prompt evidence is one study ([Berthold et al. 2009](https://doi.org/10.1007/s11251-008-9051-z)), with probability learning from multiple representations; carrying it to other domains is a transported implication.
- [Tutor experiments](../claims/self-explanation-cognitive-tutor-experiment1-gains.md) [+M]: in two geometry Cognitive Tutor experiments, students who named the theorem behind each step gained more than students who only solved problems ([Aleven & Koedinger 2002](https://doi.org/10.1207/s15516709cog2602_1)). With tutor time held equal, the advantage was marginal and concentrated on reason and missing-information items ([time-controlled experiment](../claims/self-explanation-cognitive-tutor-experiment2-time-controlled.md) [~W]). The tutor logs showed [no faster learning rate](../claims/self-explanation-no-faster-learning-rate.md) [~M] over the first 237 steps, and the explaining group's errors leaned toward [omission rather than commission](../claims/explanation-condition-error-type-pattern.md) [~W]; its edge on hard-to-guess answer items [did not reach significance](../claims/guessability-post-test-null-difference.md) [~W].
- Grain: most single-study claims here rest on one experiment each, and many lack a printed effect size on the claim page (`i?`). Do not rank them by the label next to the link.

## Claims

- [Both peer instruction and self-explanation significantly improve post-test comprehension scores relative to pre-test](../claims/pi-and-se-improve-comprehension-prepost.md) [+W]
- [Both PI and SE improve transfer performance versus no intervention, with no significant difference between them](../claims/pi-se-transfer-versus-control.md) [+W]
- [Across all post-test open-ended transfer explanations combined, the open-ended condition shows a marginally significant advantage over control (β=+7.3%, p=.057, d=0.38).](../claims/combined-open-ended-transfer-explanation-marginal-advantage.md) [~W]
- [No condition differences at posttest on problem-solving skills practiced in the tutor](../claims/no-condition-differences-practiced-skills-posttest.md) [-W]
- [Peer instruction improves student scores and comprehension compared with traditional lecture and with self-explanation](../claims/peer-instruction-improves-scores-comprehension.md) [-W]
- [Telling adults how a simulated system works improved their answers about it but not their control of it, unless they also gave a reason aloud for each move](../claims/verbal-instruction-raises-answers-not-control-unless-learners-think-aloud.md) [+M]
- [Undergraduates who paused after every ten trials to record advice for a partner controlled a simulated system somewhat better than those who only practised](../claims/advising-an-unseen-partner-improved-own-control.md) [+W]

## Related Principles

- [Example-Rule Coordination](example-rule-coordination.md)

## Related pages

- [Self-explanation](../elements/self-explanation.md): the activity the prompt is meant to produce.
- [Self-explanation prompts](../strategies/self-explanation-prompts.md) and [prompt learners to self-explain during study](../strategies/prompt-learners-to-self-explain-during-study.md): concrete recipes.
- [Worked examples](worked-examples.md): the material most prompts in the evidence are attached to.
- [Error analysis](error-analysis.md): explaining why an incorrect solution is wrong, LearnLab's corrective self-explanation.
- [Self-regulated learning](self-regulated-learning.md): explaining as a monitoring strategy.

## Further evidence, not yet read against this model

Claims in the wiki that bear on prompted self-explanation and have not yet been read against the model above.

- [Anticipatory prompts induced lower extraneous load than retrospective prompts](../claims/anticipatory-prompts-lower-extraneous-load.md) [~M]
- [Learning from examples depends on the explaining mode: principle-based prompts and guided comparison improve transfer](../claims/examples-facilitate-explaining.md) [+M]
- [Students who self-explain worked examples learn more effectively](../claims/self-explanation-effect-worked-examples.md) [+M]
- [Self-explanation improves abstract transfer of logical rules](../claims/self-explanation-improves-abstract-transfer.md) [+M]
- [Self-explanation effects held on far-transfer but not near-transfer questions in a geometry classroom](../claims/self-explanation-far-transfer-geometry-classroom.md) [~M]
- [Adding a self-explanation feature to a game improved transfer](../claims/self-explanation-feature-improved-game-transfer.md) [+M]
- [Multiple graphical representations helped only with self-explanation prompts](../claims/multiple-graphical-representations-benefit-with-self-explanation-prompts.md) [+M]
- [Open and assisting prompts foster procedural knowledge with multiple representations](../claims/self-explanation-prompts-foster-procedural-knowledge.md) [+M]
- [A self-explanation prompt raised accuracy on the next CS1 problem](../claims/self-explanation-prompt-improves-subsequent-cs1-accuracy.md) [+M]
- [Self-explanation after example pairs raised problem solving in physiotherapy students](../claims/self-explanation-higher-posttest-problem-solving-physiotherapy.md) [+M]
- [Self-explanation learners invested less effort on the post-test](../claims/self-explanation-lower-mental-effort-posttest.md) [+M]
- [Self-explanation during rereading improved monitoring accuracy](../claims/self-explanation-improves-metacomprehension-accuracy.md) [+M]
- [Neither rereading nor self-explanation changed comprehension scores](../claims/monitoring-effects-without-test-performance-gains.md) [~M]
- [Self-explaining did not improve retrospective monitoring accuracy](../claims/self-explanation-null-complexity-hurts-monitoring.md) [~M]
- [Prompts increased monitoring statements but not access to prior knowledge](../claims/self-explanation-increases-monitoring-not-knowledge-access.md) [~M]
- [Prompts were associated with more accurate encoding of problem structure](../claims/self-explanation-structure-encoding-mental-model-revision.md) [+M]
- [Neither prompts nor instruction improved children's conceptual knowledge of equivalence](../claims/neither-manipulation-improved-conceptual-knowledge.md) [~M]
- [Self-explanation and direct instruction both improved procedural learning, additively](../claims/self-explanation-and-instruction-improve-procedural-learning.md) [+M]
- [Instruction raised accuracy; self-explanation raised generalisation to a new format](../claims/instruction-boosts-accuracy-self-explanation-boosts-generalization.md) [+M]
- [Self-explanation promotes invention of correct procedures](../claims/self-explanation-promotes-procedure-invention.md) [+M]
- [Requiring self-explanations did not improve word-problem solving](../claims/self-explanation-no-effect-procedural-word-problems.md) [-M]
- [Worked examples with prompts did not beat business-as-usual problem solving](../claims/we-self-explanation-no-advantage-over-bau.md) [-M]
- [Navigation features and prompts did not interact in video learning](../claims/no-interaction-navigation-prompts-learning.md) [~M]
- [Closed-book prompts showed no added value at the delayed posttest](../claims/closed-book-no-delayed-posttest-added-value.md) [~M]
- [Scaffolded prompts before error-based self-explanation improved explanation quality, and monitoring accuracy only against no prompts](../claims/scaffolded-prompts-error-based-self-explanation-study2.md) [+M]
- [Self-explanation with GenAI feedback raised critical reading comprehension](../claims/genai-feedback-self-explanation-critical-reading-advantage.md) [+M]
- [Self-explanation alone did not improve critical reading comprehension](../claims/self-explanation-alone-no-comprehension-gain.md) [-M]
- [Hypothetico-deduction was slightly better than small-group self-explanation for diagnosis](../claims/hypothetico-deduction-outperforms-small-group-self-explanation-diagnostic-accuracy.md) [~M]
- [Peer instruction outperformed self-explanation for physiology comprehension](../claims/pi-outperforms-se-physiology-comprehension.md) [~M]
- [Medical students given residents' self-explanations with prompts did better on diagnostic performance than those who solved word puzzles, in one study](../claims/self-explanation-prompts-beats-word-puzzles-diagnostic-performance.md) [+M]
- [An adaptive experiment reallocated most students to the self-explanation prompt](../claims/adaptive-bandit-reallocates-majority-to-better-condition.md) [+M]
- [Self-explaining a worked journal entry improved strategy use and transfer](../claims/worked-example-self-explanation-journal-transfer.md) [+M]
- [Self-explanation with worked examples improved programming skills](../claims/self-explanation-worked-examples-improve-programming-skills.md) [+M]
- [No overall difference between embedded self-explanation and explanatory feedback](../claims/no-overall-differences-self-explanation-vs-explanatory-feedback.md) [~M]
- [Self-explanation beat explanatory feedback on near transfer, controlling for levels completed](../claims/self-explanation-advantage-near-transfer-controlling-levels.md) [+M]
- [Inhibitory control moderated the benefit of a self-explanation game](../claims/inhibitory-control-threshold-self-explanation-benefit.md) [~M]
- [Successful learners give more principle-based and anticipative explanations](../claims/successful-learners-self-explanation-patterns.md) [+M]
- [Explanation quality correlated with prior and post-test knowledge, not with gains](../claims/self-explanation-quality-correlations-null-gain.md) [~M]
- [iSTART training improved self-explanation quality](../claims/istart-improved-self-explanation-quality.md) [+M]
- [iSTART was as effective as human-delivered self-explanation training](../claims/istart-as-effective-as-sert.md) [+M]
- [Students asked for future-self explanations by an AI chatbot finished a concept task faster and rated their own understanding lowest, but their graded understanding was not significantly higher](../claims/future-self-explanations-calibrated-underconfidence.md) [~W]
- [Log data suggested that SE-Coach's explicit tutorial interventions prompted self-explanation](../claims/se-coach-interventions-stimulate-self-explanation.md) [+W]
- [Students who elaborated on the prompts better had higher argumentation competence after the intervention (Study 1, experimental condition, η² = 0.24)](../claims/prompt-elaboration-quality-large-effect-posttest.md) [+M] — attached 2026-12-06 from Klopp et al. (2020), which proposed "Provide instructional support (prompts referring to the error and avoidance strategy, plus elaborated feedback) when learning from advocatory errors or erroneous examples"; tests this page's relationship.
- [Automatic prompting was as effective as human prompting for learning with the computer interface](../claims/automatic-prompting-equivalent-to-human-prompting.md) [~W] — attached 2026-12-12 from Hausmann et al. (2002), which proposed "Incorporate automated content-free prompting into computer learning environments to elicit typed self-explanation".
- [Prompted students typed more self-explanations than unprompted students in a separate experiment, and both prompted groups scored higher on vocabulary after the session than before](../claims/prompting-increases-typed-self-explanation-and-learning.md) [+W] — attached 2026-12-12 from Hausmann et al. (2002), which proposed "Incorporate automated content-free prompting into computer learning environments to elicit typed self-explanation"; tests this page's relationship.
- [College students gave self-explanations and learned under both human and automatic computer content-free prompting, with no difference between the two](../claims/computer-prompted-self-explanation-human-automatic-equivalent.md) [+W] — attached 2026-12-12 from Gholson et al. (2006), which proposed "Prompt vicarious learners to self-explain using content-free prompts during computer-based instruction"; tests this page's relationship.
- [Pilot evaluations found that one-at-a-time SE-Coach hints rarely triggered additional self-explanations beyond the hinted item](../claims/one-at-a-time-hints-pilot-failure.md) [~W] — attached 2026-12-12 from Cristina Conati (2000), which proposed "Provide incremental support to self-explanation, giving each student the minimum intervention sufficient to trigger constructive self-explanations"; tests this page's relationship.
- [Prompting eighth-graders to self-explain a biology text produced larger learning gains than reading the same text twice.](../claims/prompted-self-explanation-outperforms-rereading-biology.md) [+W] — attached 2026-12-12 from Chi (2000), which proposed "Prompt learners to self-explain studied material and steer their explanations toward knowledge inferences."; tests this page's relationship.
- [Across the physics and biology studies, students who generated more self-explanations learned more.](../claims/more-self-explanations-correlate-with-better-learning.md) [+W] — attached 2026-12-12 from Chi (2000), which proposed "Prompt learners to self-explain studied material and steer their explanations toward knowledge inferences.".
- [Prompted self-explanation produced greater learning gains than prompted talking aloud.](../claims/self-explaining-beats-talking-aloud.md) [+W] — attached 2026-12-12 from Chi (2000), which proposed "Prompt learners to self-explain studied material and steer their explanations toward knowledge inferences."; tests this page's relationship.
- [Among the upper half of learners in each condition, prompted self-explanation and analogical comparison of worked examples each gave higher multiple-choice conceptual scores than reading worked examples in classroom physics](../claims/self-explanation-analogy-conceptual-gains-classroom-physics.md) [+W] — attached 2026-12-12 from Timothy J. Nokes (2003), which proposed "Prompt students to self-explain the relations between principles and worked-example steps before giving them expert explanations"; tests this page's relationship.

## Key Sources

- Koedinger, K. R., Booth, J. L., & Klahr, D. (2013). Instructional complexity and the science to constrain it. *Science, 342*(6161), 935–937. [doi:10.1126/science.1238056](https://doi.org/10.1126/science.1238056) — names prompted self-explanation as one of its instructional principles; the LearnLab wiki's [Prompted self-explanation principle](https://learnlab.org/mediawiki-1.44.2/index.php?title=Prompted_self-explanation_principle) page lists its studies.
- Bisra, K., Liu, Q., Nesbit, J. C., Salimi, F., & Winne, P. H. (2018). Inducing Self-Explanation: a Meta-Analysis. *Educational Psychology Review, 30*(3), 703–725. [doi:10.1007/s10648-018-9434-x](https://doi.org/10.1007/s10648-018-9434-x)
- Rittle-Johnson, B., & Loehr, A. M. (2017). Eliciting explanations: Constraints on when self-explanation aids learning. *Psychonomic Bulletin & Review, 24*, 1501–1510. [doi:10.3758/s13423-016-1079-5](https://doi.org/10.3758/s13423-016-1079-5)
- Chi, M. T. H., Bassok, M., Lewis, M., Reimann, P., & Glaser, R. (1989). Self-explanations: How students study and use examples in learning to solve problems. *Cognitive Science, 13*(2), 145–182. [doi:10.1207/s15516709cog1302_1](https://doi.org/10.1207/s15516709cog1302_1)
- Berthold, K., Eysink, T. H. S., & Renkl, A. (2009). Assisting self-explanation prompts are more effective than open prompts when learning with multiple representations. *Instructional Science*. [doi:10.1007/s11251-008-9051-z](https://doi.org/10.1007/s11251-008-9051-z)
- Koedinger, K. R., Aleven, V., Roll, I., & Baker, R. (2009). In vivo experiments on whether supporting metacognition in intelligent tutoring systems yields robust learning. In *Handbook of Metacognition in Education*. Routledge. [doi:10.4324/9780203876428-29](https://doi.org/10.4324/9780203876428-29)
- Aleven, V. A. W. M. M., & Koedinger, K. R. (2002). An effective metacognitive strategy: Learning by doing and explaining with a computer-based Cognitive Tutor. *Cognitive Science, 26*(2), 147–179. [doi:10.1207/s15516709cog2602_1](https://doi.org/10.1207/s15516709cog2602_1)
