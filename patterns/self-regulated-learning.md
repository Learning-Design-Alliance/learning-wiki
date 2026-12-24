---
type: pattern
id: self-regulated-learning
aliases: [explicit-versus-inferred-compliance-prompt-taxonomy]
title: Self-Regulated Learning
description: "A reusable plan–monitor–act policy that makes regulation explicit with task-specific prompts, modelled self-assessment and a usable next action, then reads the response before handing regulation to the learner."
canonical: true
status: review
generated:
  by: claude/unspecified
  at: 2026-10-19
sources:
  - id: zimmerman-2002
    resource: "https://doi.org/10.1207/s15430421tip4102_2"
    title: "Zimmerman, B. J. (2002). Becoming a self-regulated learner: An overview. *Theory Into Practice, 41*(2), 64-70"
    author: Zimmerman, B. J
  - id: lallé-2017
    resource: "https://educationaldatamining.org/EDM2017/"
    title: "Lallé, S., Mudrick, N., Conati, C., Taub, M., Azevedo, R. (2017). On the Influence on Learning of Student Compliance with Prompts Fostering Self-Regulated Learning. Proceedings of the 10th International Conference on Educational Data Mining. https://educationaldatamining.org/EDM2017/"
    author: Lallé, S., Mudrick, N., Conati, C., Taub, M., Azevedo, R
author: self-regulated learning tradition
grain_size: unit
---

# Self-Regulated Learning

> **Pattern** · [All patterns](index.md)
> **Evidence** · 96 claims (40 for, 52 mixed, 4 against) · 89 studies (38 causal, 15 review, 12 quant-synthesis, 11 associational, 8 theoretical, 4 design, 1 qualitative), `q1`–`q4` · 28 of 89 report an effect size · 84 claims rest on one study

## Description and scope

A reusable policy for making planning, monitoring against a criterion and choosing a next action explicit within subject-matter work, then reading each response before reducing support. It instantiates the [conditional principle](../principles/self-regulated-learning.md). The study configurations below (prompts in computer-based environments, school training programmes, web-based training with a diary and peer feedback, modelled self-assessment) are evidence; the response-dependent policy is an **untested design proposal**. Use it to gather better evidence about a learner's regulation, not to certify a trait called "self-regulated".

## Inputs: establish the design brief

| Field | Record or elicit |
|---|---|
| Learner and starting observation | Task-specific prior knowledge (a short content probe); a prediction or self-rating set beside a scored result; whether the learner already plans or reviews unprompted; age band and setting. Preserve unknowns. |
| Context and activities | Subject task the regulation is attached to; `classroom`, `online-self-paced` or other setting; time available across the unit; who delivers any training; prompts, diary, rubric, peer groups and feedback actually available; what the learner can choose (chapters, order, pace, help). |
| Learner-valued goal | Ask what the learner wants from this unit and why. Record disagreement with the designer objective; negotiate rather than assume agreement. |
| Designer objective | Which capability matters: subject performance, accurate self-assessment, a planning habit, or independent regulation without prompts. Say which supports are permitted at the target. |
| Outcome | Instrument for each objective (subject test aligned with what was regulated; calibration of self-ratings against scores; behaviour traces such as logged time or revisions; questionnaire, labelled as self-report), the local criterion, and the horizon (`immediate`, end of unit, `delayed`). |

A request to "make learners more independent" does not specify these inputs. Ask for them before prescribing a prompt schedule, a diary or a fading point. Check that the criterion learners monitor against is itself correct and understandable; monitoring against an unclear rubric produces confident error.

## Sequence and conditional policy

1. **Elicit briefly.** Before support, ask for a short plan for the coming task and a prediction of performance; then score the task. Record the gap between prediction and score, and whether a plan was written at all. These probes are also learning events; record them.
2. **Model the regulation on this task.** Show a worked example of someone setting a goal, checking work against the criterion, rating it and choosing a next action, in the subject the learner is studying rather than as a separate study-skills session. Name the strategy and say when and why it helps; classroom observation finds this said in only a quarter of strategy promotions (see the teacher row below), and whether adding it improves uptake is untested in the wiki. Model all three phases (plan, monitor, review) rather than one: in a motor-skill experiment, more phases trained gave better scores.
3. **Prompt at natural pauses.** Use short, task-specific planning, monitoring and evaluation prompts before, between and after task segments, paired with feedback on the task where possible. Offer a named set of next actions (review, try a different method, ask for help, move on) so that monitoring has something to act on.
4. **Choose the next activity provisionally.** Use the table below. Repeat matched observations where feasible; prior knowledge, task difficulty and the prompts themselves confound a single reading.
5. **Reobserve, then reduce support.** Score a new representative task with fewer prompts at the agreed horizon, and compare self-ratings with the score again. Reduce prompts only after the learner's choices and calibration hold without them; keep unresolved explanations on the record.

| Observation | Discriminating probe | Proposed action, with its uncertainty |
|---|---|---|
| Large overestimate of own score | Ask for a prediction after a retrieval attempt rather than after rereading; have the learner score a worked exemplar with the rubric; run a short content probe. | If calibration improves after retrieval or exemplar scoring, keep that step before every self-rating. If the content probe is weak, treat it as a knowledge gap first and do not rely on self-assessment yet. Neither branch is a validated diagnosis. |
| Accurate rating, next choice does not change | Present a fixed menu of next actions and ask why the learner chose one; ask what they are aiming for. | If no option seems usable, teach one control strategy explicitly. If the goal is not valued, negotiate the task before adding prompts. More monitoring prompts alone are unlikely to help: in one university trial [a monitoring exercise alone did not raise exam scores, and monitoring with a regulation strategy did](../claims/mrs-strategy-increased-exam-scores.md) [+W]. |
| Prompts and diary completed, subject scores flat | Compare entries with traces (time, revisions, chapters chosen); score the chapters the learner chose to focus on separately from the overall test. | If focus-area scores rise and the overall score does not, the outcome may be misaligned, not the regulation. If traces do not change either, replace generic prompts with task-specific ones or add feedback on the plan. |
| Uses supports only when present | Remove one prompt type on a matched task and observe whether planning or checking still occurs. | Fade one prompt at a time and reobserve. Keep the prompt if removal costs performance at the target and permanent prompting is acceptable to the objective. |
| Little participation or abandons plans | Ask about purpose, time and barriers; supply the plan and see whether execution follows. | If execution follows a supplied plan, provide plans and teach planning later. If not, the barrier may be content, load or motivation rather than planning skill. |

## Choosing configurations from evidence

- For learning in a computer-based environment, [task-specific metacognitive prompts](../claims/metacognitive-prompts-improve-learning.md) [+M] are a candidate configuration: a meta-analysis against no-prompt controls reported g = 0.40 on learning outcomes, varying with feedback pairing, task specificity and adaptivity. It does not set a schedule, and it does not show effects outlast the prompts; one reviewed study found lower-prior-knowledge learners needed training before prompts helped. A separate meta-analysis of [SRL scaffolds in computer-based environments](../claims/srl-scaffolds-positive-effect-academic-performance.md) [+W] (29 controlled studies, 2,648 learners) pooled 0.438 on academic performance, with large heterogeneity. Prompts may not work through the route assumed: in one experiment [prompts raised self-efficacy within the prompted group but left no between-group difference](../claims/prompts-increase-self-efficacy-during-learning.md) [~W], and [did not change strategy use or note quality](../claims/strategy-mediation-of-prompt-self-efficacy-not-confirmed.md) [-W]. Check the product a prompt asks for rather than assuming it was acted on.
- For school learners, [SRL training programmes](../claims/self-regulated-learning-improves-achievement.md) [+M] have a pooled average of 0.69 across 84 studies, but over performance, strategy use and motivation together, and larger when researchers delivered them. Do not forecast a teacher-delivered unit's achievement gain from it; in online settings support helped only when it was used. In higher education, a meta-analysis found [SRL interventions improved both SRL activity and achievement](../claims/srl-interventions-improve-activity-achievement.md) [+W], with SRL activity partly mediating the achievement effect and most study and intervention moderators explaining little; its authors' suggestion that [task motivation and time on task moderate effectiveness](../claims/task-motivation-time-on-task-moderators-hypothesis.md) [~W] was not tested there. In programming courses, [regulation interventions averaged 0.59](../claims/regulation-interventions-programming-average-effect.md) [+W] (844 students, CI 0.28–0.89, effect-size metric not labelled).
- Pair monitoring with a way to act on it. In a 2×2 university trial of an online tool, [a monitoring-and-regulation strategy raised exam scores while a monitoring exercise alone did not](../claims/mrs-strategy-increased-exam-scores.md) [+W] (means 6.78 against 6.35, controlling for GPA; no standardised effect printed). This is the basis for step 3's menu of next actions. In an expert-novice line of work on Zimmerman's cyclical model, [training more phases of the cycle gave better free-throw scores](../claims/empirical-support-zimmerman-srl-models.md) [+W] (50 college students, linear trend, no effect size), which favours modelling planning, monitoring and review together.
- Before relying on self-ratings, [modelling self-assessment](../claims/self-assessment-accuracy-is-low-without-training.md) [~M] is a candidate step: in a randomized experiment with 80 pre-university students on genetics problems, modelling examples improved self-assessment accuracy (ηp² = .10). It shows calibration can be trained; it does not show the trained learners then learned more.
- A [diary alone](../claims/learning-diary-alone-no-significant-srl-gains-online-math-prep-course.md) [~M] showed no detected pre–post gain on any measured outcome in a randomized four-group online mathematics preparation trial; equivalence was not tested, so this is no detected gain, not no effect. Not yet checked against its sources.
- In the same trial, [training plus a diary](../claims/web-based-srl-training-with-diary-raises-srl-knowledge-and-self-efficacy-not-math.md) [~M] raised SRL knowledge, self-reported planning and metacognition, and self-efficacy, but not mathematics scores (checked by the judge: all 2 entries pass, full text); across groups the [overall mathematics score missed significance while a score on self-chosen chapters did not](../claims/srl-interventions-math-overall-score-marginal-focus-score-significant-online-prep-course.md) [~M] (checked by the judge: all 2 entries pass, full text). Choose the outcome instrument before choosing the configuration: a broad test may not register what learners chose to regulate.

Do not rank these configurations by their effect labels: the comparators, learners, outcomes and horizons differ, and the 0.69 and 0.40 figures are not on one outcome. A meta-analysis reporting [d = 0.859 for SRL strategies across 21 Turkish studies](../claims/srl-strategies-large-effect-academic-achievement.md) [+W] pools nine intervention studies with twelve correlational ones, so it is not an intervention effect; its moderator tests found [no significant difference by school level](../claims/srl-effect-no-school-level-difference.md) [~W] or [by subject](../claims/srl-effect-no-course-type-difference.md) [~W] on 3–8 studies per subgroup, which is no detected difference, not evidence that age or subject does not matter.

## Fitting the design to a situation

Ask for three facts when the brief omits them: **the setting** (taught classroom, or `online-self-paced` with no instructor), **the learners' prior knowledge of this content**, and **the outcome and horizon that count**. Each row changes one step of the sequence above.

| If the brief says… | Then change… | Basis |
|---|---|---|
| `online-self-paced`, no instructor to model the steps | Deliver step 2 as a short web-based training on the regulation steps, and pair it with a daily diary; do not run the diary alone | [Training plus a diary raised SRL knowledge and self-efficacy](../claims/web-based-srl-training-with-diary-raises-srl-knowledge-and-self-efficacy-not-math.md) [~M]; [A diary alone gave no significant gains](../claims/learning-diary-alone-no-significant-srl-gains-online-math-prep-course.md) [~M] |
| A cohort that can work in small groups | Add peer-feedback groups to step 3, where learners comment on each other's plans and diaries | [Peer feedback groups added self-motivation, volition and reflection gains](../claims/peer-feedback-groups-add-self-motivation-volition-reflection-gains-to-web-based-srl-training.md) [+M] |
| A computer-based environment that can check what learners do with a prompt | In step 3, prefer prompts that ask for a product (revise your summary, review your notes, set a subgoal) and check the product; prompts that only move learners through pages showed no link to learning, and after an add-subgoal prompt, learners who kept attending to the content gained more than those who complied. In a personalised-scaffold study, carrying out suggested review actions (review annotations, review the rubric) went with higher essay scores and note-taking after the last scaffold with lower. All are correlations of compliance with gains in small samples (7–28 learners), not experiments | [Review-notes prompt compliance predicts gains](../claims/review-notes-compliance-predicts-learning-gains.md) [+W]; [Revise-summary compliance predicts gains](../claims/revise-summary-compliance-predicts-learning-gains.md) [+W]; [Suggest-subgoal compliance predicts gains](../claims/suggest-subgoal-compliance-predicts-learning-gains.md) [+W]; [Four explicit SRL prompts showed no learning effect](../claims/no-learning-effect-for-four-explicit-srl-prompts.md) [~W]; [No learning effect for page-navigation monitoring prompts](../claims/no-learning-effect-for-metacognitive-monitoring-prompts.md) [~M]; [Add-subgoal compliance may not help](../claims/add-subgoal-prompt-compliance-may-not-help-learning.md) [~M]; [Compliance with suggested actions and essay scores, mixed](../claims/compliance-suggested-actions-essay-scores-mixed.md) [~W] |
| Learners have low prior knowledge of the content | In step 1, run the content probe first and keep the plan short or supplied; in step 2, model self-assessment on a worked example before asking learners to rate themselves; in step 3, prefer prompts after a segment (what went well, what to change) to prompts before it. In one experiment with apprentices, before-task prompts lowered self-efficacy growth for those with less prior knowledge and after-task prompts raised it; self-efficacy, not learning, was the outcome | [Self-assessment accuracy is low without training](../claims/self-assessment-accuracy-is-low-without-training.md) [~M]; [Prior knowledge is needed for accurate self-assessment](../claims/prior-knowledge-needed-for-accurate-self-assessment.md) [~M]; [Prior knowledge moderates prompt direction](../claims/prior-knowledge-moderates-prompt-direction-self-efficacy.md) [~W]; [Low-prior-knowledge students struggle to self-regulate](../claims/low-prior-knowledge-students-struggle-self-regulation.md) [~W] (second-hand) |
| Learners judge how well they understood a text or solved a problem, children included | Before the judgement, have them score their own answer against a key; generating keywords or a summary first did not sharpen sixth-graders' judgements. Expect less gain for the lowest and highest performers and on harder tasks | [Self-scoring improves regulation accuracy, not on division for low and high performers](../claims/self-scoring-regulation-accuracy-limited-division.md) [~W]; [Sixth-graders' monitoring accuracy low, no cue-prompt effect](../claims/student-monitoring-accuracy-low-no-cue-prompt-effect-exp1.md) [~W] |
| The materials give little guidance (minimal worked examples, discovery or inquiry) | In step 1, record whether the learner plans and checks unprompted, and add steps 2–3 for those who do not; outcomes under minimal guidance tracked learners' own regulation skill, and the instructional approach alone did not change how much learners monitored or reflected | [Self-regulation predicted outcomes only with minimal worked examples](../claims/self-regulation-predicts-domain-specific-mas-minimal-worked-examples.md) [~W]; [No approach differences in monitoring or reflecting](../claims/no-approach-differences-monitoring-reflecting.md) [~W] |
| Classroom teachers deliver the regulation teaching | In step 2, have the teacher name the strategy, model it and say when and why it helps; observe some lessons to see whether that happened. Unprompted, teachers rarely make strategies explicit or mention their benefit, and see SRL as desirable but hard to fit in; professional development raised observed modelling in one programme, raised explicitness in a simulation-based one, and left explicit instruction rare in another. Expect smaller effects than researcher-delivered trials | [Teachers provide little explicit SRL support](../claims/teachers-provide-little-explicit-srl-support.md) [+W]; [Benefit of strategy use rarely mentioned](../claims/cognitive-capability-dominance-benefit-rarely-mentioned.md) [~W]; [Teachers see SRL as desirable but not feasible](../claims/teachers-srl-desirable-but-not-feasible.md) [~W]; [SRI teachers modelled and evaluated strategies more](../claims/sri-implementation-observations-modeling-evaluation.md) [+W]; [SRL-AIDE raised explicitness, not duration](../claims/three-way-interaction-explicitness-not-duration.md) [~W]; [Explicit SRL instruction rare in both conditions](../claims/explicit-srl-instruction-rare-primary-teachers-both-conditions.md) [~W]; [Low time and fidelity for predicting and purpose setting](../claims/low-time-and-fidelity-engaged-reader-processes.md) [~W] |
| Learners regulate as a group on a long project, online or face to face | Expect explicit group regulation mainly when the group meets a challenge; put planning and monitoring prompts at those points (a stuck problem, a disagreement), and prefer a collaboration script the group can adapt | [Explicit group regulation infrequent and challenge-driven](../claims/explicit-regulation-infrequent-challenge-responsive.md) [~W]; [Challenging situations drive plan–perform switching](../claims/challenging-situations-drive-plan-perform-switching.md) [~W]; [Only the adaptable script improved monitoring](../claims/adaptable-script-monitoring-self-regulation-effects.md) [~W] |
| Learners are acquiring a new procedure | In step 1, have learners plan around process goals (the strategy steps), and move to outcome goals once the steps are secure | [Process goals outperform outcome goals for novices](../claims/process-goals-outperform-outcome-goals-for-novices.md) [+M] |
| Learners rate their work after rereading or after a fluent explanation | Ask for the self-rating after a retrieval attempt or after scoring an exemplar, not straight after study; fluent presentation raises confidence without raising learning | [Fluent illusions mislead self-assessment](../claims/fluent-illusions-mislead-self-assessment.md) [~M] |
| The outcome is a broad end-of-course test over a few weeks | In step 5, score the learner's chosen focus areas and the broad test separately, and keep a behaviour trace beside any questionnaire | [Overall mathematics score marginal, focus score significant](../claims/srl-interventions-math-overall-score-marginal-focus-score-significant-online-prep-course.md) [~M] |
| Learners use a generative AI assistant during the task | Add a step-3 prompt before learners accept AI output (confidence, how would you check it), and feedback on their own AI use | [Reflection reduces acceptance of incorrect AI advice](../claims/reflection-reduces-incorrect-ai-advice-acceptance.md) [+M]; [Metacognitive feedback reduces answer offloading](../claims/metacognitive-feedback-reduces-llm-answer-offloading-improves-unaided-performance.md) [+M]; [Advice feedback reduced reminder bias, ranking feedback changed beliefs only](../claims/feedback-effects-on-offloading-mixed.md) [~W] (review); [As reliance on AI rises, error detection falls and confidence does not](../claims/verification-bottleneck-confidence-dissociation.md) [~W] (second-hand) |
| The AI tool shows its reasoning traces to learners | Do not treat reading the traces as self-evaluation; keep a scored check against which learners compare their own rating, and do not hand that check back to the AI: the learner still has to accept or reject what it returns | [No trace format supported calibrated self-evaluation](../claims/no-trace-format-supported-calibrated-self-evaluation.md) [~W]; [Delegating the terminal evaluation is self-defeating](../claims/delegating-evaluation-self-defeating.md) [+W] (argument, no data) |
| The unit is long and prompts would run throughout | In step 5, remove one prompt type at a time and reobserve; repeated prompts may become routine rather than build a habit | [Repeated reflective prompts may habituate](../claims/reflective-scaffolding-habituation-deskilling.md) [~W]; untested proposal for the order of removal |
| A single session, not a unit | Keep steps 1 and 3 only (a plan, a prediction, feedback on the gap); skip fading, which needs repeated observation, and do not read a change in regulation within the session as learning | untested proposal; [Within-session SRL change not associated with post-test](../claims/srl-change-no-posttest-association.md) [~W] |

## The evidence by question

- *Does teaching and prompting self-regulation improve achievement over ordinary instruction?* [Self-regulated learning improves achievement](../claims/self-regulated-learning-improves-achievement.md) [+M]
- *Do planning, monitoring and evaluation prompts help, and which ones?* [In computer-based and online learning, metacognitive prompts raise self-regulated learning activity and learning outcomes moderately on average, with results varying between studies](../claims/metacognitive-prompts-improve-learning.md) [+M]
- *Can learners' own monitoring be trusted, and can it be trained?* [Students' self-assessments vary widely in accuracy, and studying modeled examples of self-assessment makes them more accurate](../claims/self-assessment-accuracy-is-low-without-training.md) [~M]; [Self-scoring improves regulation accuracy](../claims/self-scoring-regulation-accuracy-limited-division.md) [~W]
- *Why make monitoring explicit at all?* The theoretical account: [self-monitoring is the process through which learners notice gaps and adjust strategy](../claims/self-monitoring-improves-self-regulation.md) [+M] (a review and a theoretical synthesis, no effect size); and, second-hand, [learners often fail to regulate in computer-based environments](../claims/learners-fail-self-regulation-in-cbles.md) [~W].
- *Does monitoring help without a way to act on it?* [Monitoring with a regulation strategy raised exam scores; monitoring alone did not](../claims/mrs-strategy-increased-exam-scores.md) [+W]
- *Does it survive delivery by ordinary classroom teachers?* Not tested directly in the wiki; [teachers provide little explicit SRL support](../claims/teachers-provide-little-explicit-srl-support.md) [+W], so fidelity has to be observed.
- *Does building self-regulation support (planning, if-then plans, self-checks) into an online course improve learning and completion?* [In a meta-analysis of 15 intervention and association studies, self-regulated learning had a moderate pooled effect size (0.65) on learning outcomes in online and blended environments](../claims/srl-interventions-moderate-effect-online-blended.md) [+M]
- *Do self-regulation programmes and prompts change how learners actually regulate their studying?* [Self-regulated learning (SRL) interventions have medium-sized positive effects on both SRL activity and achievement in higher education](../claims/srl-interventions-improve-activity-achievement.md) [+W]
- *Does training teachers lead them to teach learning strategies more explicitly?* [Primary teachers who participated in the iSELF professional development program showed significantly higher explicit SRL strategy instruction at post-test than control teachers](../claims/iself-pdp-increases-explicit-srl-instruction.md) [+W]
- *Do teachers already teach self-regulation strategies explicitly in ordinary lessons?* [Explicit instruction of SRL strategies is rare among primary teachers in both an iSELF-trained group and an untrained control group](../claims/explicit-srl-instruction-rare-primary-teachers-both-conditions.md) [~W]
- *Do learners who know little about the topic need more help to regulate their learning?* [Students with lower cognitive abilities and prior knowledge are less capable of self-regulating their learning and require more instructional support, known as the expertise-reversal effect](../claims/expertise-reversal-effect-self-regulation-support.md) [~W]
- *For whom, at which school level and in which subjects?* [One meta-analysis reports that the effect of self-regulated learning does not differ by course type, strategy type, school level or learning context, but its printed statistics contradict this for all but strategy type](../claims/srl-effect-no-significant-moderator-differences.md) [~W]

## Phases and elements
<!-- One line per phase: the element it uses. learning-design-spec resolves an element to the packs and components that realise it. Written by sequence_designs.py --patterns where two models agreed on the element; each phase is quoted from this page's sequence. -->
1. **Elicit briefly** (elicit baseline): no wiki element named. Ask for a short plan and a performance prediction before support, then score the task and record the gap.
2. **Model the regulation** (model): no wiki element named. Show a worked example of goal-setting, criterion-checking, rating and next-action choice within the subject being studied.
3. **Prompt at natural pauses** (scaffold): no wiki element named. Insert short task-specific planning, monitoring and evaluation prompts at task boundaries, with a named menu of next actions.
4. **Choose the next activity provisionally** (decide): no wiki element named. Read each observation against the table and pick a provisional next action, repeating matched observations where feasible.
5. **Reobserve, then reduce support** (fade support): [Fading](../elements/fading.md). Score a fresh representative task with fewer prompts and cut prompts only once choices and calibration hold without them.

## Further evidence, not yet read against this model
<!-- Restored 2026-10-01 (maintainer's decision): claims this page cited before the 2026-10-01 rewrite, which kept only claims whose sources it had re-read. Each marker keeps its old direction, capped by the claim's recorded evidence (strength_cap); each label says how far the claim's own entries have been checked against their sources by check_load_bearing.py. None has been re-read for the conditional model above, so treat them as candidates for it, not as part of it. -->
Re-read against the model on 2026-10-19 (wave 2): the nine claims listed here and the 41 the overnight linker had added under a `## Claims` heading were read from their Evidence entries (50 distinct claims; four were already in the model). Thirty-eight moved into the model (the prompt and programme configurations, step 2, the observation table, the computer-based, low-prior-knowledge, AI and single-session rows, four new rows on self-judgement, low-guidance materials, teacher delivery and group regulation, and the evidence by question). The eight below were left here because they do not change a step, a row or a condition.

- [A survey of agentic AI in education reports an unidentified randomized trial (86 K-12 students) finding a significant SRL-strategy gain from agentic coaching](../claims/agentic-srl-coaching-rct-86-significant-strategy-gain.md) [+W]. Read 2026-10-19: a review's one-line report (p < .05, no effect size, no description of the coaching); strategy use, not achievement, was the outcome. Too thin to shape the AI rows.
- [University students scored higher on a domain knowledge test (large effect) and concept maps (medium effect) after a 45-minute reading and essay-writing task, with no comparison group](../claims/srl-task-learning-gains-domain-concept-maps.md) [+W]. Read 2026-10-19: a pre–post gain in 44 university students with no comparison group, so it shows learning happened, not that regulation caused it.
- [Absolute monitoring accuracy showed a mixed, inconsistent group-by-time interaction rather than a stable competitiveness difference](../claims/inconsistent-absolute-accuracy-competitiveness.md) [~W]. Read 2026-10-19: monitoring accuracy across eight classroom quizzes by competitive preference; no stable difference and no regulation support tested.
- [No intervention effect on directly observed on-task self-regulation in the musical play study](../claims/musical-play-intervention-no-on-task-self-regulation-effect.md) [-W]. Read 2026-10-19 (not about this page): a musical-play programme for young children, outside this pattern's scope of regulation attached to subject tasks.
- [No effects of reported planner or reviser scores were found on evaluating own text](../claims/no-effects-evaluating-own-text.md) [-W]. Read 2026-10-19: 20 writers' think-aloud protocols; a self-reported writing style did not predict how often they evaluated their own text. A null on a questionnaire's predictive value, not on any support.
- [Students use strategies to regulate their own motivation and affect](../claims/students-regulate-motivation-affect-strategies.md) [+W]. Read 2026-10-19: a handbook chapter's description of college students' motivational self-talk and goal-evoking; motivational regulation is a distinct configuration this page scopes out.
- [Student-reported SRL promotion is not significantly associated with students' perceived cost of using strategies at class level, and only negligibly (r = −.04) at student level](../claims/srl-promotion-not-linked-to-student-cost.md) [~W]. Read 2026-10-19: a correlational null (167 teachers, 2,785 students), equivalence not tested; it does not change the teacher row.
- [Two science teachers' online modules scored slightly higher for supporting self-regulated learning after a year of mentoring (Adam from three to five or six points out of ten, Ben from five to six)](../claims/srlt-module-scores-improvement-adam-ben.md) [~W]. Read 2026-10-19: a two-teacher case study of teaching modules; consistent with the teacher row but too local to add a condition.
- [Fifth-grade students using metacognitive strategy with books of literary quality scored significantly higher in post-test reading comprehension than a control group reading the 100 Basic Works conventionally](../claims/metacognitive-strategy-literary-books-posttest-reading-comprehension.md) [+W] — attached 2026-11-01 from Erkan Çer (2016), which proposed "Three-phase metacognitive reading instruction: planning before, self-monitoring during, and self-evaluation after reading"; tests this page's relationship.
- [Self-regulation based reading education significantly increases 5th graders' self-reported awareness and use of reading strategies relative to the current program](../claims/srl-reading-education-improves-reading-strategies.md) [+W] — attached 2026-11-02 from Tuncay Türkben (2019), which proposed "Self-regulation based reading lesson plans structured in forethought, performance, and self-reflection phases with gradual responsibility transfer"; tests this page's relationship.
- [Self-regulation based reading education significantly raises 5th graders' reading motivation relative to the current program](../claims/srl-reading-education-improves-reading-motivation.md) [+W] — attached 2026-11-02 from Tuncay Türkben (2019), which proposed "Self-regulation based reading lesson plans structured in forethought, performance, and self-reflection phases with gradual responsibility transfer".
- [Fifth-graders learning science in IVR with embedded SRL support outperformed the non-SRL group on posttest water-concept knowledge](../claims/srl-ivr-posttest-outperformed-nsrl.md) [+W] — attached 2026-12-01 from Ying-Tai Hsu (2025), which proposed "IVR science unit with SRL strategies embedded across forethought, performance, and self-reflection phases"; tests this page's relationship.
- [Before-reading metamotivational scaffolding produced the highest general science literacy on the total score and the same ordering emerged for all five literacy components](../claims/bef-scaffolding-best-science-literacy.md) [+W] — attached 2026-12-10 from Michalsky T (2021), which proposed "Embed metamotivational scaffolding before science text engagement, and also at reflection-on-action, rather than only during reading".
- [Among Ethiopian grade 12 students, SLI-SRL laboratory instruction produced significantly higher post-test conceptual understanding of acid–base and solution chemistry than regular instruction.](../claims/sli-srl-higher-posttest-conceptual-understanding.md) [+W] — attached 2026-12-11 from Mirtachew T. Ali et al. (2023), which proposed "SLI-SRL laboratory lesson pattern of pre-laboratory preparation, teacher scaffolding, and reflective group discussion"; tests this page's relationship.

## Illustrative design instance and observation record

*Illustration, invented, not a tested design.* An adult learner in a four-week self-paced statistics refresher says she wants to stop "freezing" on hypothesis-test questions; the designer's objective is a pass on the end-of-course test and a weekly planning habit. Agree that both count and record them separately. Week 1: a short plan and a prediction before a mixed problem set; she predicts 80% and scores 45%, with errors concentrated in test selection. A content probe shows she cannot yet say which test fits which design, so self-rating is not yet relied on; a modelled self-check of a worked solution against a three-point rubric is added before each later self-rating, with planning prompts at the start of each session and a menu of next actions. Week 3: prediction and score are within ten points on test-selection items; one prompt type is removed on a matched set. The end-of-course test and a score on the chapters she chose are reported separately.

Record: **task and criterion → supports present (prompts, model, rubric, feedback) → plan and prediction → scored result → candidate interpretations and their basis → discriminating probe → chosen next activity and why → next observation at the stated horizon**. Preserve the learner's stated purpose and any change in it. An agent may summarize this record, but must not fabricate missing inputs or assign numerical state probabilities without a calibrated model.

## Elements and limits

[Goal setting](../elements/goal-setting.md), [self-monitoring](../elements/self-monitoring.md), [prompts](../elements/prompts.md), [metacognitive strategies](../elements/metacognitive-strategies.md), [self-assessment](../elements/self-assessment.md), [rubric](../elements/rubrics.md), [feedback](../elements/feedback.md), [peer feedback](../elements/peer-feedback.md), [reflection](../elements/reflection.md), [daily before-and-after SRL learning diary](../elements/daily-before-and-after-srl-learning-diary.md) and [fading scaffolding](../elements/fading-scaffolding.md).

This pattern is scoped to regulation attached to subject-matter tasks over a unit. Standalone study-skills courses, motivational interventions, behavioural self-monitoring for on-task conduct and adaptive systems that take regulation decisions for the learner are distinct configurations with their own evidence. The present policy supports observation and design reasoning; its branches, fading rule and the role of the learner's valued goal remain to be tested with actual learners.

## Claims

- [AI takeover of metacognitive monitoring may foster illusion of competence (untested conjecture)](../claims/metacognitive-displacement-illusion-of-competence.md) [~W]
- [Reflection prompts combined with tutor feedback had positive effects on the development of students' self-regulated learning competence](../claims/reflection-prompts-tutor-feedback-self-regulation.md) [+W]
- [SRL interventions produce large average effects on academic and motivational outcomes, per meta-analytic syntheses](../claims/srl-interventions-large-average-effects.md) [~W]
- [SRL intervention effects are moderated by delivery agent, duration, domain, and student age, with inconsistent duration findings](../claims/srl-intervention-moderators-agent-domain-age.md) [~W]
- [Adding metacognitive prompts to video modeling examples yields no added benefit for inquiry products](../claims/metacognitive-prompts-no-added-benefit-video-modeling.md) [-W]
- [Among 53 quantitative SRL interventions for pre-service teachers, effect sizes were distributed evenly across highly effective (n = 17), moderately effective (n = 16) and less effective (n = 20) categories](../claims/srl-pst-interventions-balanced-effectiveness-distribution.md) [~W]
- [Process mining shows VM conditions exhibit unique reasoning–self-regulation sequences and self-loops absent in the control condition](../claims/process-mining-vm-sequences-selfloops.md) [~W]
- [General pre-warnings mostly show null effects, but monitoring with susceptibility feedback reduces susceptibility](../claims/pre-warnings-null-effects-susceptibility-feedback-effective.md) [+W]
- [Teachers' direct instructional support is associated with students' use of self-regulation strategies, while autonomy as indirect activation was negatively associated with reading performance](../claims/direct-support-strategy-use-autonomy-negative-reading.md) [+W]
- [Contemporary SRL models largely omit the broader social context and implicitly assume all learners are available to learn](../claims/srl-models-assume-availability-omit-context.md) [~W]
- [In-between explaining triggered more monitoring of knowledge gaps than after-study explaining (Experiment 1)](../claims/in-between-explaining-increases-monitoring-activities.md) [~W]
- [AI tools for self-regulated learning in higher education most often support the performance phase, particularly monitoring and control, and few support all three phases](../claims/ai-tools-predominantly-influence-performance-phase.md) [~W]
- [Metacognitive scaffolding outperforms conceptual scaffolding alone in online learning environments](../claims/metacognitive-scaffolding-outperforms-conceptual.md) [+W]
- [University students in a class using self-regulated learning with chatbot-guided feedback scored higher on multimedia knowledge than a class using conventional self-regulated learning](../claims/srl-cgf-improves-multimedia-knowledge-performance.md) [+W]
- [University students in a class using self-regulated learning with chatbot-guided feedback rated their meta-cognition tendency and self-regulated learning higher than a class using conventional self-regulated learning](../claims/srl-cgf-improves-metacognition-and-srl.md) [~W]
- [University students in a class using self-regulated learning with chatbot-guided feedback reported higher learning motivation than a class using conventional self-regulated learning](../claims/srl-cgf-improves-learning-motivation.md) [~W]
- [University students given meta-learning tasks increased their use of self-regulatory strategies when studying (review-reported)](../claims/meta-learning-tasks-increased-self-regulatory-strategies.md) [+W]
- [Self-regulation training programs have a positive effect on university students' academic performance, strongest when underpinned by metacognitive theory (review-reported)](../claims/self-regulation-training-positive-effect-university.md) [+W]
- [Adding goal-monitoring prompts to a scripted conversational agent's weekly goal-setting raised undergraduates' self-reported goal attainment over reflection-only and goal-setting-only conditions](../claims/scripted-agent-delivers-srl-support.md) [+W]
- [Residents in mentor-guided SRL approaches became progressively more independent in goal setting and improved in the tasks they practised, in two studies (review-reported)](../claims/mentor-guided-srl-positive-resident-practice.md) [+W]
- [Identified SRL interventions all focused on goal setting and monitoring and none on supporting self-evaluation](../claims/srl-interventions-neglect-self-evaluation.md) [~W]
- [EFL learners using help-seeking or self-monitoring strategies in an intelligent tutoring system scored higher on speaking than at pre-test, both right after teaching and a month later](../claims/srl-strategies-short-long-run-speaking-gains.md) [+W]
- [Two nursing students who did not use a reflection app already had their own structured approach to learning, suggesting that self-regulating students may need such an app less](../claims/self-regulating-students-less-need-reflection-app.md) [~W]
- [Provision of learning protocols predicts larger SRL training effects for resource management strategies](../claims/learning-protocols-moderate-resource-management-effects.md) [~W]

## Examples

- [Embed explicit metacognitive scaffolds (Reflective Prompting, Explain-Back training, SRL portfolios) around AI-mediated learning](../strategies/reflective-prompting-explain-back-srl-portfolios.md)
- [Learner-controlled homework with structured progress reports (planning, monitoring, adjusting) replacing collected problem solutions](../designs/learner-controlled-homework-progress-reports.md)
- [Early-elementary implementation of the Self-Determined Learning Model of Instruction](../designs/sdlmi-early-elementary-implementation.md)
- [Self-regulation-phase-based session structure for computer-tailored behavior-change education](../designs/self-regulation-phase-session-structure-ct.md)
- [Integrated flipped classroom design framework combining FL cycles, SRL cycles, and metacognitive FC orientation](../designs/shen-2025-integrated-fc-design-framework.md)
- [Six-week classroom SRL intervention for middle school math (planning, monitoring and evaluation checklists)](../designs/six-session-srl-math-intervention-element.md)
- [SRL-LMS: a learning management system with a separate SRL training section (goal map tree, spider chart, strategy practices)](../designs/srl-lms-system-du-2025.md)
- [Staged technology of self-regulation formation moving students from external regulation to autonomous self-regulation](../designs/staged-self-regulation-formation-technology.md)
- [Three-session module structure with two-week intervals mapped to self-regulation phases](../designs/three-session-two-week-self-regulation-structure.md)
- [Embed SRL scaffolds inside the XR environment rather than as external questionnaires only](../strategies/in-environment-srl-scaffolds-xr-strategy.md)

## Key Sources
- Zimmerman, B. J. (2002). Becoming a self-regulated learner: An overview. *Theory Into Practice, 41*(2), 64-70. [https://doi.org/10.1207/s15430421tip4102_2](https://doi.org/10.1207/s15430421tip4102_2)
- Lallé, S., Mudrick, N., Conati, C., Taub, M., Azevedo, R. (2017). On the Influence on Learning of Student Compliance with Prompts Fostering Self-Regulated Learning. Proceedings of the 10th International Conference on Educational Data Mining. https://educationaldatamining.org/EDM2017/
- de Bruin, A. B. H., Kok, E. M., Lobbestael, J., & de Grip, A. (2017). The impact of an online tool for monitoring and regulating learning at university: overconfidence, learning strategy, and personality. *Metacognition and Learning, 12*, 21–43. [https://doi.org/10.1007/s11409-016-9159-5](https://doi.org/10.1007/s11409-016-9159-5)
- Jansen, R. S., van Leeuwen, A., Janssen, J., Jak, S., & Kester, L. (2019). Self-regulated learning partially mediates the effect of self-regulated learning interventions on achievement in higher education: A meta-analysis. *Educational Research Review, 28*, 100292. [https://doi.org/10.1016/j.edurev.2019.100292](https://doi.org/10.1016/j.edurev.2019.100292)
- Zheng, L. (2016). The effectiveness of self-regulated learning scaffolds on academic performance in computer-based learning environments: a meta-analysis. *Asia Pacific Education Review*. [https://doi.org/10.1007/s12564-016-9426-9](https://doi.org/10.1007/s12564-016-9426-9)
- Vosniadou, S., Bodner, E., Stephenson, H., Jeffries, D., Lawson, M. J., Darmawan, I. G. N., Kang, S., Graham, L., & Dignath, C. (2024). The promotion of self-regulated learning in the classroom: a theoretical framework and an observation study. *Metacognition and Learning*. [https://doi.org/10.1007/s11409-024-09374-1](https://doi.org/10.1007/s11409-024-09374-1)

<!-- deprecated 2026-10-01: superseded by the conditional model above. The original body follows verbatim.

## Description
Self-Regulated Learning is the pattern-level target for designs that explicitly cycle planning, monitoring, feedback, and revision so learners can manage their own learning more effectively.

## Implications

### Context
#### Requirements
- **Clear goals**
- **Feedback or evidence**
- **Routines for monitoring and adjustment**
#### Constraints
- **Learners may need modeling and scaffolds to regulate effectively**
#### Grain Size
- Lesson
- Unit

### Target Goals
- Strengthen planning, monitoring, and adaptive revision.

### Target Learners
- Learners developing independence and strategic control over learning.

### Theory
#### Supporting

- [Self-Regulated Learning](../principles/self-regulated-learning.md)

### Claims

- [Self-monitoring improves self-regulation and supports better learning decisions.](../claims/self-monitoring-improves-self-regulation.md) [+M]

## Design

### Elements Used
- [Metacognitive Strategies](../elements/metacognitive-strategies.md)
- [Self-Assessment](../elements/self-assessment.md)
- [Reflection](../elements/reflection.md)
-->

<!-- merged 2026-10-15 from patterns/explicit-versus-inferred-compliance-prompt-taxonomy ("Two-category taxonomy of SRL prompts by how compliance can be evaluated: explicit vs inferred compliance prompts"), a fragment of this page: a non-canonical page folded into its canonical parent, chosen by two models agreeing or a third settling (2026-10-15): its body as it stood. Its bullets this page lacked were added above.

# Two-category taxonomy of SRL prompts by how compliance can be evaluated: explicit vs inferred compliance prompts

> **Pattern** · [All patterns](index.md)
> **Evidence** · 6 claims (3 for, 3 mixed) · 1 study (1 associational), `q3` · 1 of 1 report an effect size · 6 claims rest on one study

## Description
The article classifies MetaTutor's SRL prompts into two categories based on how compliance can be evaluated. "Explicit compliance prompts" are those for which compliance "can be explicitly assessed from students subsequent responses", e.g. prompts requiring a yes/no answer or a specific action within a time frame. "Inferred compliance prompts" are those for which "compliance needs to be inferred by mining a variety of behaviors", such as staying on or moving from a page. The article mines window length, number of fixations, and number of SRL strategies to evaluate the latter.

## Design Implications

### Context
#### Requirements
- For inferred prompts, the system must log interaction and eye-tracking behaviors in data windows following each prompt delivery
#### Constraints
- Explicit compliance prompts require additional interactions that "might not always be possible, or might even be intrusive for some students"; for inferred prompts "there is no clear definition of what compliance means"

### Target Learners
- college students learning with an intelligent tutoring system

### Target Goals
- self-regulated learning strategy use

### Claims

- [No Learning Effect For Metacognitive Monitoring Prompts](../claims/no-learning-effect-for-metacognitive-monitoring-prompts.md) [~M]
- [More fixations on the learning content after an add-subgoal prompt are associated with higher learning gains, suggesting complying with that prompt may not be effective](../claims/add-subgoal-prompt-compliance-may-not-help-learning.md) [~M]
- [Compliance with MetaTutor's summarize, stay-on-subgoal, move-to-next-subgoal, and open-diagram prompts shows no significant effect on learning gains](../claims/no-learning-effect-for-four-explicit-srl-prompts.md) [~W]
- [Higher compliance with MetaTutor's review-notes prompt is associated with larger proportional learning gains](../claims/review-notes-compliance-predicts-learning-gains.md) [+W]
- [Higher compliance with MetaTutor's revise-summary prompt is associated with larger proportional learning gains](../claims/revise-summary-compliance-predicts-learning-gains.md) [+W]
- [Higher compliance with MetaTutor's suggest-subgoal prompt is associated with larger proportional learning gains](../claims/suggest-subgoal-compliance-predicts-learning-gains.md) [+W]

## Related Patterns
- 

## Examples
-

## Key Sources
- Lallé, S., Mudrick, N., Conati, C., Taub, M., Azevedo, R. (2017). On the Influence on Learning of Student Compliance with Prompts Fostering Self-Regulated Learning. Proceedings of the 10th International Conference on Educational Data Mining. https://educationaldatamining.org/EDM2017/
-->
