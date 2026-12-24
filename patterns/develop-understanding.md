---
type: pattern
id: develop-understanding
title: Develop Understanding
description: "For a learner meeting a concept or principle, a lesson that elicits their existing ideas, explains the idea while refuting any wrong one, guides its use with self-explanation prompts, checks on a changed item and connects it by comparing cases is expected to improve explanation and prediction on new cases, though no claim tests the sequence as a whole; its components are tested separately."
canonical: true
status: review
generated:
  by: claude/unspecified
  at: 2026-10-05
author: Pearson
grain_size: lesson
---

# Develop Understanding

> **Pattern** · [All patterns](index.md)
> **Evidence** · 52 claims (30 for, 20 mixed, 2 against) · 72 studies (38 causal, 12 review, 11 quant-synthesis, 4 qualitative, 4 theoretical, 2 design, 1 associational), `q1`–`q4` · 21 of 72 report an effect size · 39 claims rest on one study

## Description and scope

A reusable lesson policy for teaching a `concept` or `principle` so that learners can explain it and use it on new cases (`conceptual-understanding`, `near-transfer`), not only recall it: **elicit what learners already think about the idea → explain and represent the new idea, naming any common wrong idea and saying why it fails → guide learners through examples and short applications while they explain each step to themselves → check understanding on a changed item and repair what the check shows → connect the idea to contrasting cases, related ideas and later use**. Over several sessions, support moves from teacher-supplied examples to learner-generated ones, and the check moves from the next item to a changed item a week or more later.

It sits beside two converted patterns and does not repeat their models. [Gagné's nine events](gagnes-9-events-of-instruction.md) is the general lesson architecture for any structured target; this page is a five-step specialisation of it for a conceptual target, where the distinctive work is surfacing and confronting prior ideas and getting learners to explain and connect. The [Direct Instruction pattern](direct-instruction.md) is the sibling policy for teaching a structured target explicitly and handing over on unaided success; this pattern uses the same explain–guide–check spine and adds explanation prompts, misconception repair and connection-making. Single steps are governed by converted principles: [Activation](../principles/activation.md) for step 1 and [Guided Practice](../principles/guided-practice.md) for step 3. For a target that must be induced from examples and non-examples, use [Concept Attainment](concept-attainment.md); for a `complex-skill` practised as a whole, see [Merrill's First Principles of Instruction](4cid-four-component-instructional-design.md).

**No claim in this wiki tests Develop Understanding as a sequence**, against a lesson that explains and then sets independent practice, or against anything else. The claims that bear on it test single components: prompting learners to self-explain against not prompting them; refutation or conflict-producing instruction against standard exposition for learners holding a misconception; explicit or guided instruction against unassisted discovery; comparing cases side by side against studying them one at a time; contingent against fixed support. Each is carried to this pattern by extrapolation, and the page says how far. The sequence below is the earlier page's, kept as the default, with each step's evidence status stated; the response-dependent branches are an **untested design proposal**.

## Inputs: establish the design brief

| Field | Record or elicit |
|---|---|
| Learner and starting observation | Before instruction, a prediction or explanation of one familiar case the idea governs ("what will happen, and why?"), with the reasoning given and how confidently it was offered. Record task-specific `expertise` as observed (`novice`, `intermediate`, `advanced`, or `?`), age band (`child`, `adolescent`, `adult`) and setting. A blank answer does not show that nothing is known; a fluent one does not show that it is accurate. |
| The idea and its known wrong versions | What the `concept` or `principle` is, the relationship or reason a learner should be able to state, and the common wrong ideas about it (from earlier classes, the subject's literature, or the starting responses). Whether element interactivity is `low` or `high` for these learners. |
| Context and activities | Setting (`classroom`, `online-self-paced`, `online-instructor-led`, `workplace-clinical`), `single-session` or `days-weeks`, lesson length, group size, whether someone can read learners' explanations during the lesson and respond, and which representations are available (diagram, simulation, worked case, text). |
| Learner-valued goal | Ask what the learner wants to be able to do with the idea (explain it to someone, use it at work, pass an exam, make sense of something they noticed). Record disagreement with the designer objective. |
| Designer objective | Which capability the assessment will weigh: stating the relationship, explaining why a case comes out as it does, predicting a new case, choosing between this idea and a neighbouring one, or using it in a later task. |
| Outcome | An item the learner has not seen, in a changed representation or context, asking for a prediction and a reason, scored apart from recall of the definition; immediate or `delayed`; and whether the idea must be used inside a richer task (`near-transfer`, `far-transfer`). |

A request to "help learners understand X" does not specify these. Ask for the idea, the wrong ideas likely to be held, the starting response and the test item before choosing the examples, the prompts or the number of sessions.

## Sequence and conditional policy

The default sequence keeps the earlier page's five steps; the label after each says what supports it. Timings are for one 50-minute lesson and are untested proposals.

1. **Elicit what learners already think (5–8 minutes).** Ask for a prediction or explanation of a familiar case the new idea governs, in writing and privately before any discussion, so wrong ideas surface rather than hide behind the confident few. Ask for the relation the lesson will use, not for "everything you know about the topic". *Evidence status: activation of topic knowledge on its own has often shown little effect ([advance organizers and topic activation](../claims/activation-improves-learning.md) [~M]: an organizer meta-analysis was favourable, and a randomized experiment with 88 primary pupils found no comprehension gain from activating topic knowledge, while activating metacognitive knowledge helped). Its purpose here is to find the wrong ideas step 2 must confront. Governed by the [Activation principle](../principles/activation.md).*
2. **Explain and represent the idea, and refute the wrong one (10–15 minutes).** Give a clear explanation with one representation that shows the relationship (a diagram, a worked case, a simulation run). Where step 1 or the subject's literature shows a common wrong idea, name it, show a case where it predicts the wrong result, and explain why the correct idea predicts the right one. *Evidence status: [standard exposition rarely dislodges a misconception, while refutation text and conflict-producing instruction more often do](../claims/misconceptions-interfere-with-new-learning.md) [+M] (a meta-analysis and a review in science and reading education, read from abstracts, no pooled effect recorded). For `novice` learners, explaining the idea rather than leaving them to find it is supported by [explicit instruction against unassisted discovery](../claims/minimal-guidance-less-effective-for-novices.md) [+S].*
3. **Guide learners through examples and short applications while they explain each step (15–20 minutes).** Two or three worked cases, then two or three cases for learners to work, each with a prompt to explain why the step or outcome follows ("which part of the idea tells you that?"). Prompts name the principle or the gap, not "explain this to yourself". Help is given in response to what the explanation shows: a cue, then a more specific hint, then a demonstration. *Evidence status: [prompting learners to self-explain while studying or solving](../claims/self-explanation-improves-conceptual-understanding.md) [+S] (a meta-analysis of 69 effect sizes, g = .55, across task types, subjects and levels; evidence for classroom settings and delayed tests is much more limited, per a mathematics meta-analysis). [Contingent support](../claims/contingent-scaffolding-improves-learning.md) [+M] beat fixed or no support in one-to-one tutoring of children; untested at class scale. How the guided round is run is governed by the [Guided Practice principle](../principles/guided-practice.md).*
4. **Check understanding on a changed item and repair (5–10 minutes).** One item in a representation or context not used in steps 2–3, asking for a prediction and a reason, answered by every learner before any discussion. Repair what the answers show (rows below), and re-check with a second changed item. *Evidence status: untested as a step here; from the earlier page. The [practice-present experiment](../claims/practice-presence-raises-cbi-posttest-achievement.md) [+M] supports keeping a performance step in a lesson; it did not test a check of understanding.*
5. **Connect the idea (5–10 minutes).** Put two cases side by side, one where the idea applies and one where a neighbouring idea applies, or two surface-different cases governed by the same idea, and ask learners what they share and how they differ; then link the idea to an earlier topic and to where it will be used next. *Evidence status: [comparing cases side by side](../claims/comparing-contrasting-cases-improves-learning.md) [+M] (a meta-analysis of 57 experiments, d = .50, larger when learners look for similarities and when the principle comes after the comparison; one experiment with seventh-graders found comparison raised procedural knowledge and flexibility but not conceptual knowledge).*

**Dose and progression across sessions (untested proposals).** Most conceptual targets need more than one lesson. A default arc for a unit of three to five sessions:

- **Session 1:** the full five steps, teacher-supplied examples in one representation, explanation prompts with sentence starters ("this happens because…"), one changed-item check at the end.
- **Sessions 2–3:** open with two retrieval items on the idea and one prediction item on a new case (5 minutes); then a second representation (if the first was a diagram, a data table or a narrative case); learners explain without sentence starters; add contrasting cases and the cases where the wrong idea most often returns.
- **Final session:** learners generate their own example and non-example and explain them to a peer; a changed-context task that uses the idea inside a larger problem.
- **Delayed check:** one or two weeks after the last session, an unseen prediction-and-reason item, because a misconception that seems repaired on the day can return on a delayed or unfamiliar item (the misconceptions claim's discussion, not a tested finding).
- **Moving on:** a learner moves from guided to independent cases once they give a correct prediction with a correct reason on two consecutive changed items without prompts; one who already does this at step 1 skips steps 2–3 and goes to step 5 or to independent application ([expertise reversal](../claims/expertise-reversal-effect.md) [~M]). The threshold is an untested proposal; record it and adjust it locally.

Between steps, choose the next activity provisionally from what the learner does:

| Observation | Discriminating probe | Proposed action, with its uncertainty |
|---|---|---|
| A confident, wrong prediction at step 1 | Ask for the reasoning, then a prediction for a case where that reasoning gives a clearly wrong answer. | If the same idea recurs on a differently worded case, treat it as a held misconception: in step 2, name it and show the discrepant case before giving the correct account. If it does not recur, it may have been a guess; teach as planned. Neither branch is tested. |
| Correct definition stated, wrong prediction on the changed item | Give a near case in the lesson's own representation and one in a new representation. | Right in the old representation, wrong in the new: the idea may be tied to one representation; add a second representation and a comparison of the two. Wrong in both: the explanation has not been connected to cases; return to worked cases with explanation prompts. Proposed. |
| Explanations that restate the step without a reason ("because you add them") | Ask which part of the idea licenses the step, or offer two candidate reasons to choose between. | If they can choose but not produce a reason, give principle-naming prompts or partial explanations to complete, and fade them later. If they cannot choose either, the idea itself has not been grasped; re-explain with a contrasting case. The self-explanation evidence notes open prompts can produce restatement; the branch is untested. |
| Correct answers during guided cases, wrong on the unaided changed item | A matched item with prompts kept, then one with prompts removed. | Fade the prompts in steps and add cases before re-checking; do not repeat the whole explanation by default. Proposed. |
| Correct prediction and reason at step 1 | One harder changed item and a request to say where the idea stops applying. | Skip to connection and to cases at the boundary of the idea; guided worked cases may be redundant for this learner ([expertise reversal](../claims/expertise-reversal-effect.md) [~M]). One success does not establish the threshold. |
| Correct on the day, wrong idea back a week later | Re-ask the step 1 prediction in a new context; record what happened in between. | Add the discrepant case and a spaced retrieval item to the next sessions rather than lengthening the first lesson. Whether that prevents the return is untested here. |

These rows are proposals for local observation, untested with learners. A probe is itself a learning exposure, and one contrast does not identify a cause.

## Fitting the design to a situation

**The three facts that most change the decision:**

- **What learners already think about the idea, and whether it is wrong.** A coherent wrong idea is not removed by a clear explanation alone, and a learner who already explains the idea needs little of steps 2–3. If unstated, ask: what do learners predict about one familiar case, and why?
- **The learner's task-specific expertise.** For a `novice`, explaining the idea and guiding its use beats leaving them to discover it; for an `advanced` learner, the same worked cases and prompts can become redundant. If unstated, ask: can they explain one case of this idea now, unaided?
- **Whether anyone can read learners' explanations during the lesson.** The explanation prompts and contingent help depend on someone or something responding to what learners write; most contingent-support evidence is one-to-one. If unstated, ask: during guided cases, who reads a learner's explanation before the next case, and how soon?

| If the brief says… | Then change… | Basis |
|---|---|---|
| Learners are `novice` on this idea | Keep steps 2–3 in full: explain first, two or three worked cases with explanation prompts and sentence starters before any case learners work alone; give hints in response to their explanations. | [Explicit instruction against unassisted discovery](../claims/minimal-guidance-less-effective-for-novices.md) [+S]; the meta-analysis does not break results down by prior knowledge |
| Learners are `advanced`, or explain the idea correctly at step 1 | Skip the worked cases; go to boundary cases, comparison with a neighbouring idea, and use in a richer task, with selective feedback. | [Expertise reversal](../claims/expertise-reversal-effect.md) [~M] (a review of cognitive-load studies; gives no crossover point) |
| Learners hold a known, confident misconception (common in science: force and motion, seasons, heat) | Make step 2 a refutation: state the wrong idea, show a case where it fails, explain why the correct idea succeeds; return to the discrepant case in later sessions and check at a delay. | [Misconceptions and refutation](../claims/misconceptions-interfere-with-new-learning.md) [+M]; science and reading education, read from abstracts |
| Learners are `child` (under 12) | Keep explanation prompts short and oral or pointing-based; use concrete, visible cases; check each child's prediction individually rather than by show of hands. | Untested proposal; the self-explanation meta-analysis spans levels of education but the claim page does not report results by age |
| The goal is a `procedure` the learner must carry out fluently, not an idea to explain | Use the [Direct Instruction pattern](direct-instruction.md) or [Guided Practice](../principles/guided-practice.md) instead; keep one explanation prompt per worked case at most. | Untested; from the earlier page's scope ("not sufficient for highly complex skills alone") |
| The goal is a `complex-skill` performed as a whole | Embed the idea in a whole task from the start rather than teaching it as a separate lesson first. | [Whole-task practice](../claims/whole-task-performance-improves-transfer.md) [~M] (a design argument, not a study) |
| The outcome is transfer to new contexts | Use at least two representations and two surface-different cases; in step 5, ask learners to say what the cases share before the principle is restated. | [Comparing cases](../claims/comparing-contrasting-cases-improves-learning.md) [+M]; larger effects when learners look for similarities and the principle comes after, smaller on delayed tests |
| `online-self-paced`, no teacher | Make every prompt require a typed explanation before the next screen; give worked explanations to compare against; include automatically checked prediction items with feedback; end with an unseen changed item. | [Practice present in a computer-based lesson](../claims/practice-presence-raises-cbi-posttest-achievement.md) [+M] (undergraduates, one lesson, horizon not reported); the explanation-comparison step is untested |
| `classroom` with one teacher and a large group | Collect step 1 predictions and step 4 checks from every learner at once (cards, mini-whiteboards, a poll); address the commonest wrong idea with the whole class, then go to those still wrong. | Untested proposal; [contingent support](../claims/contingent-scaffolding-improves-learning.md) [~M] is shown one-to-one, and its classroom-scale effect is not |
| `single-session` only | Run the five steps once, keep step 5 to one comparison, and record that understanding at a delay was not checked. | Untested proposal |
| High stakes, or the test is weeks away | Judge readiness on an unseen changed item answered unaided, not on explanations given with prompts; add the delayed check. | Untested proposal; the self-explanation claim notes that evidence for delayed gains is much more limited |
| Instruction is in the learners' second language, or literacy is low | Let learners predict and explain orally, by drawing or by choosing between given reasons before writing them; keep the representation visual; gloss terms the objective does not include. | Untested; from the earlier page's guidance to vary representation and complexity |

Six of the twelve rows rest on a claim (novice and advanced learners, misconceptions, complex skills, transfer, and online practice), and each carries its claim beyond what was tested, as its Basis cell says: the whole-task row cites a design argument, and the online row a study of practice, not of explanation. The classroom row cites a claim only for its limit; the other five are untested proposals or the earlier page's guidance.

## Choosing configurations from evidence

- **Explanation prompts during guided use.** [Self-explanation improves conceptual understanding and problem-solving performance](../claims/self-explanation-improves-conceptual-understanding.md) [+S]: a random-effects meta-analysis of 69 effect sizes from 64 reports found prompting learners to self-explain while studying or solving improved learning outcomes, g = .55, across task types, subject areas and levels of education (read from the abstract; moderators not reported). A mathematics meta-analysis found small-to-moderate immediate gains in procedural knowledge, conceptual knowledge and transfer, with much more limited evidence in classrooms or after a delay. A small experiment with 24 eighth-graders found those prompted to self-explain each line of a circulatory-system text gained more than those who read it twice; an observational study of eight students found that those who later solved more problems had generated more self-explanations. Not settled against its sources. It supports step 3; it does not test the five-step sequence, and its discussion notes that learners lacking background can explain their way into a wrong idea, which is why step 2 comes first.
- **Confronting a held wrong idea.** [Instruction that confronts science misconceptions (conceptual-conflict interventions, refutation text) produces conceptual change more often than standard exposition](../claims/misconceptions-interfere-with-new-learning.md) [+M]: a meta-analysis of conceptual-change interventions in science and reading education found that interventions producing conceptual conflict were more effective than standard exposition, and a review of two decades of refutation-text research found refutation text more likely than expository text to produce conceptual change, with no age pattern. Both read from abstracts, no pooled effect recorded. They test interventions that overcome misconceptions, not this lesson; carry them to "where a wrong idea is held, name and refute it", no further.
- **Explaining rather than leaving novices to discover.** [Minimal guidance is less effective for novices than explicit instruction](../claims/minimal-guidance-less-effective-for-novices.md) [+S]: across 580 comparisons explicit instruction outperformed unassisted discovery (d = 0.38), and discovery enhanced with feedback, worked examples, scaffolding or elicited explanations outperformed other instruction (d = 0.30); 112 third- and fourth-graders learned the control-of-variables procedure far more often from direct instruction and transferred it as well. This places the pattern on the guided side: step 1 elicits, it does not ask learners to find the idea.
- **Comparison to connect.** [Comparing cases side by side improves learning and transfer by a moderate average amount, though in one algebra study it raised procedural knowledge and flexibility but not conceptual knowledge](../claims/comparing-contrasting-cases-improves-learning.md) [+M]: a meta-analysis of 57 experiments (336 tests) found case comparison produced more learning than single or sequential case study and other conditions, d = .50, 95% CI [.44, .56], larger when learners looked for similarities, when the principle came after the comparison, for perceptual content and on immediate tests; 128 undergraduates comparing two negotiation cases used the principle later more often than those studying them separately (48% vs 19%); 70 seventh-graders comparing algebra methods gained procedural knowledge and flexibility but not more conceptual knowledge. Supports step 5's side-by-side comparison; qualifies it for a conceptual outcome.
- **Responding to what learners show.** [Contingent scaffolding improves learning more than fixed or absent support](../claims/contingent-scaffolding-improves-learning.md) [+M]: fourth and fifth graders tutored one-to-one in long division with fully contingent support outperformed fixed, moderate or no support at an immediate and a one-month test (8 per condition); eighth graders whose tutors were told to prompt did not score reliably differently, on any question type, transfer included, from different eighth graders taught in the tutors' usual style (11 per style, not randomised); a meta-analysis of dynamic assessment ranked explicit strategy training above contingent scaffolding for cognitive tasks. Evidence is almost all one-to-one.
- **Limits.** [Expertise reversal](../claims/expertise-reversal-effect.md) [~M]: guidance that helps novices (integrated explanations, worked examples, step-by-step guidance) can become redundant for more knowledgeable learners; one review, read from its abstract. [Activation of topic knowledge](../claims/activation-improves-learning.md) [~M]: an early advance-organizer meta-analysis was favourable, while a randomized experiment with 88 primary pupils found activating topic knowledge did not improve comprehension and activating metacognitive knowledge did; a third study compared two amounts of activation with no control. So step 1 earns its place by revealing wrong ideas, not by priming. [Whole-task practice](../claims/whole-task-performance-improves-transfer.md) [~M] is a training-design argument, not a study, that whole-task practice favours transfer of complex skills; it qualifies running this pattern as a separate lesson before a `complex-skill` is practised.

Do not rank this pattern against explain-then-practise or discovery lessons from these claims: none compares the sequence, and none measures how long each step should take. Do not read fluent recall of the definition, or correct answers given with prompts, as understanding. A precise abstention names the missing comparison (this five-step lesson against explanation plus independent practice, on an unseen prediction-and-reason item at a stated delay) and the local observation that would stand in for it.

## The evidence by question

- *Does prompting learners to explain what they study or solve improve their understanding, and on which outcomes?* [Prompting learners to self-explain improves understanding and problem solving on immediate tests by a moderate average amount, with little evidence yet on delayed or classroom gains.](../claims/self-explanation-improves-conceptual-understanding.md) [+S]
- *Does naming and refuting the misconception help?* [Instruction that confronts science misconceptions (conceptual-conflict interventions, refutation text) produces conceptual change more often than standard exposition](../claims/misconceptions-interfere-with-new-learning.md) [+M]

## Phases and elements
<!-- One line per phase: the element it uses. learning-design-spec resolves an element to the packs and components that realise it. Written by sequence_designs.py --patterns where two models agreed on the element; each phase is quoted from this page's sequence. -->
1. **Elicit prior thinking** (surface wrong ideas): no wiki element named. Ask for a private written prediction or explanation of a familiar case so wrong ideas surface before discussion.
2. **Explain and refute** (teach and confront): [Addressing Student Misconceptions](../elements/addressing-student-misconceptions.md). Give a clear explanation with one representation, and where a common wrong idea exists, name it and show why it fails.
3. **Guide with self-explanation** (guided practice): [Guided Practice](../elements/guided-practice.md). Work through worked cases then learner cases, each with a prompt to explain why the step follows, with contingent help.
4. **Check and repair** (assess understanding): [Formative Assessment](../elements/formative-assessment.md). Have every learner answer a changed item with a prediction and reason, then repair what the answers show.
5. **Connect the idea** (contrast and link): [Comparing Cases](../elements/comparing-cases.md). Put contrasting or surface-different cases side by side for learners to compare, then link to earlier and later topics.

## Further evidence, not yet read against this model

Claims this page cited before the 2026-10-05 rewrite and not used as core evidence above.

- [Chunking reduces working memory load by grouping information into fewer, more meaningful units.](../claims/chunking-reduces-working-memory-load.md) [~S] — two narrative reviews and an experiment on working-memory capacity, read from abstracts. It bears on how much a single explanation in step 2 can present at once for a `novice`, and its discussion says imposed chunking stops helping once learners can chunk unaided; it does not test lessons.
- [Two novice programmers said an AI tutor became clearer once it added checkpoints and paused between ideas, and they asked for brief definitions of new terms](../claims/checkpoints-and-definitions-improved-clarity.md) [+W] — attached 2026-10-11 from Towards SocratiCode: Designing a Generative AI-Based Programming Tutor for K-12 Students t, which proposed "Socratic prompt structure with pauses, checkpoints, hints before solutions, and hard stopping points"; tests this page's relationship.
- [Closed-book prompts reduce immediate posttest performance only when learners were not prompted to actively process the instructional explanations](../claims/closed-book-prompts-lower-immediate-posttest-without-active-processing.md) [~M] — attached 2026-10-18 from Sara Hiller · Stefan Rumann · Kirsten Berthold · Julian Roelle (2020), which proposed "When prompting self-explanations of examples, prefer open-book prompts or add active processing of instructional explanations before closed-book prompts".
- [Active processing of instructional explanation prompts increase coverage of main content items](../claims/active-processing-prompts-increase-main-content-coverage.md) [+M] — attached 2026-10-18 from Sara Hiller · Stefan Rumann · Kirsten Berthold · Julian Roelle (2020), which proposed "When prompting self-explanations of examples, prefer open-book prompts or add active processing of instructional explanations before closed-book prompts".
- [Students showed growth in representational competence and conceptual understanding of particle motion across an online sequence of representational challenges](../claims/online-rca-growth-particle-motion.md) [+W] — attached 2026-10-29 from Cirkony et al. (2022), which proposed "Sequence representational challenges before introducing scientific explanations in online representation-focused units".
- [A 9th-grade class taught air pressure with conceptual change texts and concept maps scored higher on a concept post-test than a class taught traditionally](../claims/conceptual-change-texts-concept-maps-beat-traditional-air-pressure-posttest.md) [+W] — attached 2026-11-02 from Akbaş et al. (2011), which proposed "Use conceptual change texts together with concept maps to remediate misconceptions".
- [Fourth graders taught with conceptual change texts scored significantly higher on the post-test than peers taught with traditional methods](../claims/cct-posttest-favors-experimental-group.md) [+W] — attached 2026-11-02 from Orhan Dağdelen (2015), which proposed "Conceptual change text structure: question, dissatisfaction, refutation, and example-based reinforcement"; tests this page's relationship.
- [Some students who choose the wrong answer to a multiple-choice physics question can explain the correct one when asked to justify every option: 11 of 13 on one question, but only three on another](../claims/wrong-answer-students-generate-correct-explanations.md) [+W] — attached 2026-11-18 from Nolan K. Weinlader et al. (2018), which proposed "When students can generate correct reasoning among alternatives, instruction should focus on helping them select the correct reasoning rather than only presenting it".
- [Two physics instructors describe four common student misconceptions about double-slit interference, and judge the most damaging to be that constructive interference requires both pathlengths to be integer multiples of the wavelength](../claims/four-double-slit-interference-misconceptions.md) [+W] — attached 2026-11-21 from Beth Parks et al. (2022), which proposed "Design interference exercises that reinforce the pathlength-difference condition ΔL = nλ, not the condition that both pathlengths be integer multiples".
- [Particle Dobble's arbitrary, non-literal symbols are designed to dispel the Newtonian misconception that elementary particles are solid spheres](../claims/symbolic-icons-refute-solid-sphere-misconception.md) [+W] — attached 2026-11-21 from Mientus et al. (2026), which proposed "Replace literal visual representations of quantum particles with symbolic, non-literal ones to counter the billiard-ball misconception".
- [Refutation text produces a moderate positive effect on learning compared to non-refutation text conditions](../claims/refutation-text-moderate-overall-effect.md) [+M] — attached 2026-11-24 from Noah L. Schroeder et al. (2022), which proposed "Use refutation text as a simple, low-cost instructional tool for correcting misconceptions across print and electronic media".
- [Refutation text effectiveness is robust across text design features: domain, additional materials, media format, text length, and reading level did not significantly moderate the effect](../claims/refutation-text-design-features-no-moderation.md) [+M] — attached 2026-11-24 from Noah L. Schroeder et al. (2022), which proposed "Use refutation text as a simple, low-cost instructional tool for correcting misconceptions across print and electronic media".
- [Fourth graders compared fractions more accurately right after reading either a refutation or an expository text, with no significant difference in gain between the texts](../claims/refutation-expository-short-term-fraction-gains.md) [~W] — attached 2026-12-04 from Jo Van Hoof et al. (2020), which proposed "Use refutation texts to address fraction magnitude misconceptions, but anticipate overgeneralization and do not expect superiority over expository text"; tests this page's relationship.
- [Learning effects differ strongly across individual learners, with a subgroup overgeneralizing refutation information to congruent items, and prior knowledge does not moderate the text effect](../claims/individual-differences-refutation-overgeneralization.md) [~W] — attached 2026-12-04 from Jo Van Hoof et al. (2020), which proposed "Use refutation texts to address fraction magnitude misconceptions, but anticipate overgeneralization and do not expect superiority over expository text".
- [Both self-explanation and direct instruction improve procedural learning of mathematical equivalence, with additive effects that persist over a 2-week delay](../claims/self-explanation-and-instruction-improve-procedural-learning.md) [+M] — attached 2026-12-05 from Rittle-Johnson (2006), which proposed "Pair direct instruction on a correct procedure with prompts to self-explain: the combination yields the best procedural learning without sacrificing transfer".
- [Prompted self-explanation improves children's procedural transfer on mathematical equivalence problems regardless of instructional condition, and the benefit persists over a 2-week delay](../claims/self-explanation-promotes-transfer-regardless-of-condition.md) [+W] — attached 2026-12-05 from Rittle-Johnson (2006), which proposed "Pair direct instruction on a correct procedure with prompts to self-explain: the combination yields the best procedural learning without sacrificing transfer"; tests this page's relationship.

## Illustrative design instance and observation record

*Invented illustration, not a tested lesson.* A Year 8 science class of 28 (`adolescent`, `classroom`) meets the idea that the seasons are caused by the tilt of the Earth's axis, over three 50-minute lessons and a check two weeks later. At the start of lesson 1 every pupil writes a prediction: is it summer when the Earth is closest to the Sun, and why? Nineteen say yes, because closer means hotter. The teacher names that idea, shows that the Earth is closest to the Sun in January, when it is winter in the northern hemisphere, and explains tilt with a lamp and a globe and a diagram of sunlight spread over a larger or smaller area. Pupils work two cases (Australia in December, the Arctic in June), writing "this happens because…" for each, and the teacher reads them as she circulates. The check is a new case: why is midday in summer hotter than early morning? Lesson 2 opens with two retrieval items, uses a table of day lengths and temperatures as a second representation, and compares the seasons with a case where distance does matter (a planet with a very elongated orbit). In lesson 3 pupils write their own case and explain it to a partner. One pupil says he wants to know why his grandmother in Brazil has Christmas in summer; the designer's objective is a correct prediction with a correct reason on an unseen case. They agree to use his case in lesson 3. The misconceptions claim covers refutation in science classes, not this sequence; the timings and the two-week check are local choices to observe.

Record: **the idea and its known wrong versions → each learner's starting prediction and reason → explanation and representations used, and whether a wrong idea was named and refuted → cases worked, prompts given, help given → each learner's prediction and reason on the changed item → repair given and the re-check → comparison used in step 5 → candidate interpretations (idea grasped, tied to one representation, wrong idea suppressed but held, restating without a reason) and their basis → reobservation at the stated delay**. Preserve the learner's stated purpose and any change in it. An agent may summarize this record but must not fabricate missing inputs or assign numerical probabilities of understanding without a calibrated model.

## Elements and limits

[Activation](../elements/activation.md) and [prior knowledge activation](../elements/prior-knowledge-activation.md), [problem presentation](../elements/problem-presentation.md), [demonstration](../elements/demonstration.md), [worked examples](../elements/worked-examples.md), [self-explanation](../elements/self-explanation.md), [practice](../elements/practice.md), [feedback](../elements/feedback.md), [formative assessment](../elements/formative-assessment.md), [comparing cases](../elements/comparing-cases.md), [non-examples](../elements/non-examples.md) and [transfer tasks](../elements/transfer-tasks.md). Principles the pattern draws on: [Activation](../principles/activation.md), [Direct Instruction](../principles/direct-instruction.md), [Guided Practice](../principles/guided-practice.md), [Self-Explanation](../principles/cognitive-activation.md), [Cognitive Disequilibrium](../principles/cognitive-disequilibrium.md), [Analogical Reasoning](../principles/analogical-reasoning.md), [Creating Visual Representations](../principles/dual-coding.md), [Immediate Feedback](../principles/immediate-feedback.md) and [Explicit Instruction: Vocabulary](../principles/explicit-instruction-vocabulary.md).

This pattern is scoped to building understanding of a `concept` or `principle` over one lesson or a short unit. Fluent procedures, complex skills practised as whole tasks, concepts best induced from examples, and open inquiry need other configurations ([Direct Instruction](direct-instruction.md), [Merrill's First Principles](4cid-four-component-instructional-design.md), [Concept Attainment](concept-attainment.md)). The policy supports observation and design reasoning; whether this sequence produces better prediction and explanation on unseen cases than explanation followed by independent practice, for which learners, at what time cost and at what delay, remains to be tested.

## Claims

- [Self-explanation prompts improve learning outcomes with an overall weighted mean effect size of g = .55](../claims/generative-processing-improves-learning.md) [+W]
- [Self-explanation prompting is potentially effective across a range of instructional conditions](../claims/self-explanation-effective-across-instructional-conditions.md) [~W]
- [Closed-book self-explanation prompts reduce the number of generated self-explanations when learners are not prompted to actively process the instructional explanations beforehand](../claims/closed-book-prompts-reduce-self-explanations-without-active-processing.md) [~W]
- [Refutation texts produce greater conceptual change about multimedia-learning misconceptions than standard texts in student teachers](../claims/refutation-texts-greater-conceptual-change-than-standard.md) [+W]
- [Adding concessive statements to refutation texts yields no added benefit for conceptual change about multimedia-learning misconceptions](../claims/concessive-statements-no-added-benefit-conceptual-change.md) [~W]
- [Adding self-explanation prompts to heuristic worked examples brought no added benefit for fifth or seventh graders, and seventh graders given prompts had lower modeling competency at follow-up](../claims/self-explanation-prompts-no-added-benefit.md) [-W]
- [Misconceptions did not impair transfer in the strong control condition, but learners with more misconceptions in the think-sheet group transferred better](../claims/think-sheet-misconceptions-positive-transfer-effect.md) [~W]
- [Assisting self-explanation prompts particularly foster conceptual knowledge, an effect mediated by self-explanations on the rationale of a principle](../claims/assisting-prompts-foster-conceptual-knowledge.md) [+W]
- [Self-explanation support produced no significant difference in Answer-item post-test performance even though the explanation condition completed only half as many problems](../claims/answer-items-no-difference-self-explanation-tutor.md) [-W]
- [Readers with misconceptions spend more time reading law sentences than readers without misconceptions, but only in refutation texts](../claims/misconception-slower-reading-refutation-law-sentences.md) [~W]
- [Prompting self-explanation in a physics electricity unit led to accelerated future learning in a subsequent magnetism unit](../claims/self-explanation-accelerated-future-learning-physics.md) [+W]
- [Conceptual change interventions in biology produce large effects on conceptual understanding compared with traditional teaching, with refutational text the most effective single intervention type](../claims/biology-cc-interventions-large-effects-refutational-text-best.md) [~W]
- [Active-processing focus-support techniques such as testing, self-explaining, concept mapping, and drawing show positive effects on learning](../claims/focus-support-active-processing-techniques-positive-effects.md) [+W]
- [Monitoring activities and metacomprehension accuracy serially mediated the effect of in-between versus after-study explaining on conceptual learning (Experiment 1)](../claims/monitoring-metacomprehension-serial-mediation-explaining-timing.md) [~W]
- [In-between explaining enhanced university students' conceptual knowledge more than after-study explaining (Experiment 1)](../claims/in-between-explaining-beats-after-study-explaining-conceptual-knowledge.md) [~M]
- [Both truth sandwich and bottom-loaded refutation corrections reduced belief in cancer misinformation relative to no correction](../claims/corrections-reduce-belief-in-cancer-misinformation.md) [+W]
- [No belief difference between truth sandwich and bottom-loaded refutation immediately or after a two-week delay](../claims/no-format-difference-belief-after-delay.md) [~W]
- [Belief immediately after correction did not differ between truth sandwiches and bottom-loaded refutations, with Bayesian evidence supporting no difference](../claims/no-belief-difference-truth-sandwich-vs-refutation-immediate.md) [~W]
- [Reading refutation texts (standard, positive, or negative) yields significantly higher combined True/False-plus-explanation scores than non-refutation texts](../claims/refutation-texts-combined-score-advantage.md) [+W]
- [High prior knowledge students scored significantly higher on SE prompts overall and on conceptual SE prompts, but not on procedural SE prompts](../claims/hp-students-score-higher-se-prompts.md) [~W]
- [Topics treated explicitly produced large knowledge gains, while sketchily or indirectly treated topics were not learned by most reservists](../claims/explicit-treatment-large-gains-sketchy-not-learned.md) [+W]
- [One review reports, second-hand from a meta-analysis, that self-explanation prompts work best when placed before instruction](../claims/self-explanation-prompts-before-instruction-most-effective.md) [~W]
- [Some alternative conceptions about impulse, momentum and collisions became less frequent after explanation-assisted REACT instruction, while others appeared or grew](../claims/react-explanation-eliminates-some-conceptions.md) [~W]
- [Readers with misconceptions generate more incorrect and fewer correct knowledge-based inferences than readers without misconceptions, in both text structures](../claims/misconceptions-inference-content-during-reading.md) [+M]
- [Positive effects of refutation text persist over time, with no significant difference by outcome test timing](../claims/refutation-text-effects-persist-over-time.md) [+W]
- [Publication bias and sensitivity checks do not overturn the positive effect of refutation text, though trim-and-fill lowers the estimate](../claims/refutation-text-publication-bias-minimal.md) [+W]
- [Corrections reduced reliance on misinformation in inferential reasoning, with no difference between formats](../claims/corrections-reduce-misinformation-inference-reliance.md) [+W]

## Related Patterns
- [Gagne's 9 Events of Instruction](gagnes-9-events-of-instruction.md)
- [Merrill's First Principles of Instruction](4cid-four-component-instructional-design.md)
- [Direct Instruction](direct-instruction.md) — the sibling explicit-teaching policy for a structured target; this pattern adds explanation prompts, misconception repair and connection for a conceptual target
- [Concept Attainment](concept-attainment.md) — the inductive alternative, where learners find a concept's attributes from labelled examples and non-examples

## Examples

- A concept lesson that starts with a familiar example, introduces a new model, and checks understanding through short application tasks.
- A literacy lesson that connects prior experience to a new comprehension strategy and then practices it on a brief text.
- [Use myth-refutation sky-browser activities (e.g. the 2012 doomsday claim) for learners not doing calculations](../strategies/myth-refutation-sky-browser-use-case.md)
- [Open the lesson with a guided question-and-answer sequence connecting life, liquid water and stellar heat](../strategies/guided-qa-life-water-heat-discussion.md)
- [Generative learning model with its staged syntax (orientation, cognitive conflict, disclosure, construct, application, reflection-evaluation)](../designs/generative-learning-model-syntax-stages.md)
- [Cognitive Conflict-Based Generative Learning Model (GLBCC)](../designs/glbcc-cognitive-conflict-generative-model.md)
- [Scientific inquiry learning model based on conceptual change as a four-phase instructional framework](../designs/scientific-inquiry-conceptual-change-model-framework.md)
- [Five-part conceptual change text structure moving from misconception diagnosis to transfer problems](../designs/five-part-conceptual-change-text-structure.md)

## Key Sources
- Rosenshine, B. (2012). Principles of instruction: Research-based strategies that all teachers should know. *American Educator, 36*(1), 12-19, 39.
- Pearson, P. D., & Gallagher, M. C. (1983). The instruction of reading comprehension. *Contemporary Educational Psychology, 8*(3), 317-344. [https://doi.org/10.1016/0361-476X(83)90019-X](https://doi.org/10.1016/0361-476X(83)90019-X)

<!-- deprecated 2026-10-05: superseded by the conditional model above. The previous body, kept verbatim.
## Description
Develop Understanding is a lesson-scale pattern that moves learners from initial exposure to meaningful conceptual grasp by activating prior knowledge, introducing new ideas clearly, giving guided opportunities to use them, and then connecting them to broader contexts or prior learning. The pattern is intentionally transitional: it does not stop at presentation, but it also does not assume that understanding will emerge from exploration alone.

This is a useful default pattern when the goal is conceptual understanding rather than pure recall or open-ended inquiry. It works best when instructors want a structured path from introduction through clarification and application.

## Implications

### Context
#### Requirements
- **A concept or relationship worth understanding**: Best for ideas that need more than memorization.
- **Activation of prior knowledge**: Learners need a bridge from what they already know to what is new.
- **Guided use of the concept**: Learners should practice applying or explaining the idea before being asked to use it independently.
- **Connection-making**: The pattern should end by linking the new concept to other knowledge, contexts, or uses.
#### Constraints
- **Shallow presentation risk**: If the lesson stops at explanation, understanding remains fragile.
- **Weak activation**: New learning is harder to integrate when prior knowledge or misconceptions are never surfaced.
- **Limited transfer**: Learners may understand in one narrow form unless the pattern includes varied examples or contexts.
- **Not sufficient for highly complex skills alone**: More elaborate patterns are needed when coordinated performance is the real goal.
#### Grain Size
- Lesson

### Target Goals
- **Conceptual understanding**: Learners grasp relationships, reasons, and meaning.
- **Connection-making**: New ideas are tied to prior knowledge and relevant contexts.
- **Preparedness for later practice**: Learners build a foundation that supports more independent application.

### Target Learners
- **Learners new to a concept**: Good fit for first-pass understanding that still needs active processing.
- **Learners who benefit from explicit bridges**: Particularly useful when misconceptions or fragmented knowledge are likely.
- **Mixed-experience groups**: Activation and connection routines help different learners enter the lesson productively.

### Theory
#### Supporting

- Constructivist perspectives — understanding develops by connecting new ideas to prior knowledge.
- Generative learning perspectives — explanation, connection, and use strengthen conceptual processing.
- Guided instruction traditions — learners often need support before independent application.

#### Contradicting / Qualifying
- The pattern should not become lecture plus token practice; the central work is in sense-making and connection.
- Some topics require more iterative revisit than a single understanding-building lesson can provide.

### Claims
#### Supporting
- [Self-explanation improves conceptual understanding and problem-solving performance.](../claims/self-explanation-improves-conceptual-understanding.md) [+S]
- [In one small tutoring study contingent support taught long division better than other support, but other evidence on scaffolding that responds to the learner is mixed](../claims/contingent-scaffolding-improves-learning.md) [~M]
- [Chunking reduces working memory load by grouping information into fewer, more meaningful units.](../claims/chunking-reduces-working-memory-load.md) [~S]
#### Contradicting

- [Courses built around whole tasks with the 4C/ID model went with higher performance on average in one meta-analysis of mostly quasi-experiments, but no study recorded here isolates whole-task practice as the cause of better transfer](../claims/whole-task-performance-improves-transfer.md) [~M]

## Design

### Sequence
1. Activate prior knowledge, intuition, or relevant experience.
2. Introduce the new concept with a clear explanation or representation.
3. Guide learners through examples, questions, or short applications.
4. Check understanding and address misunderstandings.
5. Connect the concept to broader contexts, related ideas, or future use.

### Elements Used
- [Activation](../elements/activation.md)
- [Problem Presentation](../elements/problem-presentation.md)
- [Practice](../elements/practice.md)
- [Formative Assessment](../elements/formative-assessment.md)

### Affordances
- [Guided Practice](../principles/guided-practice.md)
- [Creating Visual Representations](../principles/dual-coding.md)
- [Immediate Feedback](../principles/immediate-feedback.md)
- [Explicit Instruction: Vocabulary](../principles/explicit-instruction-vocabulary.md)

### Personalization
- Prior-knowledge activation can be adapted to learner experience and background.
- Examples can vary in complexity and representation.
- Instructors can adjust the amount of modeling or guided practice based on learner response.

## Related Patterns
- [Gagne's 9 Events of Instruction](gagnes-9-events-of-instruction.md)
- [Merrill's First Principles of Instruction](4cid-four-component-instructional-design.md)

## Examples
- A concept lesson that starts with a familiar example, introduces a new model, and checks understanding through short application tasks.
- A literacy lesson that connects prior experience to a new comprehension strategy and then practices it on a brief text.

## Impact
- Provides a practical bridge between direct introduction and deeper later application.
- Works well as a reusable lesson structure when conceptual clarity is the immediate priority.

## Key Sources
- Rosenshine, B. (2012). Principles of instruction: Research-based strategies that all teachers should know. *American Educator, 36*(1), 12-19, 39.
- Pearson, P. D., & Gallagher, M. C. (1983). The instruction of reading comprehension. *Contemporary Educational Psychology, 8*(3), 317-344. [https://doi.org/10.1016/0361-476X(83)90019-X](https://doi.org/10.1016/0361-476X(83)90019-X)
-->
