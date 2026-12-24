---
type: pattern
id: predict-observe-explain-cycle
title: "Predict–Observe–Explain (POE) Cycle"
description: "Structure each task as a cycle in which learners first commit to a prediction, then observe the actual outcome, then explain the result and reconcile it with their prediction, repeating the cycle across tasks."
canonical: true
status: review
generated:
  by: claude/unspecified
  at: 2026-12-15
grain_size: lesson
---

# Predict–Observe–Explain (POE) Cycle

> **Pattern** · [All patterns](index.md)
> **Evidence** · 28 claims (20 for, 6 mixed, 2 against) · 28 studies (12 causal, 4 quant-synthesis, 4 design, 3 qualitative, 2 review, 2 associational, 1 theoretical), `q1`–`q4` · 8 of 28 report an effect size · 26 claims rest on one study

## Description and scope

A reusable lesson-level policy that structures a task as a cycle: **learners commit to a prediction → observe the actual outcome → explain the result and reconcile it with the prediction**. The cycle is repeated across tasks. It draws on the [Prompted Self-Explanation](../principles/prompted-self-explanation.md) and [Cognitive Activation](../principles/cognitive-activation.md) principles. The reveal is a demonstration, video, simulation or experiment, and the explanation is where a mismatch between expectation and outcome is turned into a revised idea. Wiki designs that use it include the modified predict-observe-explain cycle for scenario-based tutor lessons and the Interactive Simulations Instructional Approach (ISIA), a five-step inquiry sequence for conceptual change. Other designs add phases to it, such as a diagnostic phase or an extension phase.

**No claim in this wiki tests the plain three-phase cycle, as a whole, against a lesson with the same content and no cycle.** Nor does any claim test repeating the cycle across tasks or fading its support across sessions. The nearest evidence concerns parts (prediction, observation, explanation) and variants (a diagnostic phase added, a project-based version). The dose and fading policy below is an **untested design proposal**. Use it to gather better observations of what learners expected and how they revised it, not to certify understanding because the reveal was vivid.

## Inputs: establish the design brief

| Field | Record or elicit |
|---|---|
| Learner and starting observation | What learners predict before any reveal is the cheapest observation: a written prediction with a reason. Prior instruction on the topic, familiarity with the scenario or apparatus, and which misconceptions are already suspected. Preserve unknowns rather than labelling learners `novice` or `advanced`. |
| Context and activities | Setting (`classroom`, `online-instructor-led`, `online-self-paced`, `workplace`), the reveal mode (live demonstration, video, simulation, hands-on experiment), class size, how predictions are recorded, minutes per phase, and number of cycles in the lesson. |
| Learner-valued goal | Ask what learners want from the task and why: curiosity about the phenomenon, a grade, a skill for work. Record disagreement with the designer's objective. |
| Designer objective | A `concept` to be revised, a `skill` such as designing a test, a diagnostic of misconceptions, or attitudes and behaviour. These need different instruments. |
| Outcome | The observation that will show it: a new question answered alone, an explanation scored with a rubric, a delayed test, and the horizon (`immediate` or `delayed`). |

A request to "add a demonstration" or "make it inquiry-based" does not specify these inputs. Ask for them before prescribing the number of cycles. Check that the scenario has an outcome learners can plausibly disagree about, since a prediction no one could get wrong gives the explain phase nothing to reconcile.

## Sequence and conditional policy

1. **Predict.** Each learner commits to a [prediction](../elements/prediction.md) in writing, with a reason, before the outcome is shown. Say what is being predicted (a value, a direction, a trajectory) and give individual time first. Record what was asked. Have each learner generate their own prediction rather than receive one to evaluate.
2. **Observe.** Show or run the outcome through a [demonstration](../elements/demonstration.md), video, simulation or [experiment](../elements/experimentation.md), so all learners can see it. Ask learners to write what happened, separately from why, before explaining. Make the feature that distinguishes the competing predictions the visible one.
3. **Explain.** Learners write a [self-explanation](../elements/self-explanation.md) of the observed result and contrast it with their prediction: what they expected, what happened, and what in their reasoning must change. Do this whether or not the prediction was right. Then follow with [model revision](../elements/model-revision.md), instructor explanation where needed, and a new prediction or question answered alone.

**Dose and fading (untested proposal).** In a lesson of about an hour, plan one to three cycles, with the explain phase getting at least as much time as the reveal. In early cycles, supply a prediction form with a reasons box and a contrast frame ("I predicted… I saw… so my idea needs to change in…"), and choose scenarios where the outcome is clearly visible. In later cycles, let learners choose what to vary and what to predict, and cut the frame to an open "what changes in your reasoning?". Where a prediction was confirmed, still ask for the explanation.

| Observation | Discriminating probe | Proposed action, with its uncertainty |
|---|---|---|
| Predictions are blank, one word, or copied from a neighbour | Ask a few learners privately what they took the question to ask and why they chose their answer | Reword the scenario and require a reason; if the needed concept is missing, give a short example first. Whether more prediction time helps is an untested proposal. |
| Predictions are mostly confirmed and explanations are thin | Ask for the reasoning behind the prediction, or pose a new variant answered alone | Add a variant likely to break the prediction. One claim attributes to prior literature that written predictions reduce [uncritical acceptance of confirming outcomes](../claims/prediction-before-observation-improves-engagement.md) [+W]; the source reports no new measurement of this. |
| Learners report the outcome differently from what was shown | Compare their written observation with the recording or data | Have learners write the observation before they explain. A review of predict-observe-explain demonstrations reports that [students who predicted reported outcomes more accurately](../claims/poe-prediction-associated-better-reporting-retention.md) [+M], but causality was not isolated. |
| The outcome is seen but the misconception persists | Ask a new question that turns on the neglected factor | In one chemistry lesson with active experimentation, [a counter-intuitive aspect was not learned](../claims/active-engagement-insufficient-cycle1-volume-item.md) [-W], and the authors attribute this to the pattern of variation enacted. Adding a run that varies the neglected factor is an untested proposal. |
| Learners cannot propose a cause for a discrepancy | Ask what they would measure next | Allow another run or measurement before you supply the cause. Some students in one think-aloud study [reached a cause post hoc by iterating measurements and revisions](../claims/iterative-measure-revise-post-hoc-cause-pathway.md) [~M]; the students were ten upper-division students troubleshooting a circuit, not learners in a short cycle. |
| Written explanations are fluent but later performance does not move | Compare explanation scores with performance on a new item answered alone | Treat explanation quality as an observation, not a guarantee. In one study, [self-explanation scores did not predict change in professional vision](../claims/self-explanations-no-predictive-effect-pvcm.md) [~M], with two isolated exceptions; the task there was faded double-content video examples for student teachers. |

## Choosing configurations from evidence

- For the cycle as a design family, [the Learning Concepts cluster](../claims/learning-concepts-cluster-prediction-observation.md) [+M] records, in a k-means analysis of activity features, a cluster characterised by prediction and observation, including all six analyzed activities from the RTP, WP, TTU and UI sources. Designers describe a prediction-observation-comparison cycle. This is descriptive of designs, not an outcome measure.
- For prediction before the reveal, [prediction activities in a genetics course](../claims/prediction-activities-largest-learning-gains-genetics.md) [+W] showed pretest-to-posttest gains of 24.5 percentage points for prediction-aligned questions, against 21.5 for tell-then-practice and 18.3 for worked examples (445 students, with a small interaction, partial η² = 0.017). It is one course, and the gain is on course test items.
- For the prediction being the learner's own, [children who generated predictions](../claims/diy-prediction-better-conceptual-learning-than-yoked-observation.md) [+M] did better than children who observed a matched peer's predictions in a preregistered experiment on water displacement (N = 95, ages 5–7; d = 0.45 on the posttest and d = 0.36 on transfer). The sample was ages 5–7; the claim does not carry to other ages.
- For observation without prediction, [passive observation of demonstrations](../claims/passive-observation-demonstrations-no-learning-gain.md) [+W] is reported second-hand: students passively observing a demonstration learned no more than those who had not seen it. No effect size is printed and the original design is not described in the source.
- For why to record predictions, [two articles attribute to prior literature](../claims/prediction-before-observation-engagement.md) [+W] that recording predictions before observation improves conceptual engagement and reduces uncritical acceptance of confirming outcomes; [the second statement](../claims/prediction-before-observation-improves-engagement.md) [+W] makes the same attribution. Neither reports new data.
- For prediction and later recall, [the review of 22 demonstrations](../claims/poe-prediction-associated-better-reporting-retention.md) [+M] covers mechanics and electricity-and-magnetism demonstrations at two universities, with reports one day later and at semester end. Prediction was associated with more accurate reporting whether or not the prediction was correct. Causality was not isolated.
- For observation and explanation in a video-based cycle, [a distractor analysis of 21 students](../claims/distractor-analysis-hidden-conceptual-learning.md) [+M] reports error reductions from Predict to Observe (d = 0.64) and from Observe to Explain (d = 1.18) after instruction with a textbook introduction, two augmented photographs and six videos. After instruction, 62% reported the trajectories correctly. The topic was rotating frames of reference.
- For explaining both right and wrong answers, [learning-phase accuracy](../claims/learning-phase-accuracy-gains.md) [+M] rose from 48% to 73% when children explained both correct and incorrect answers. It rose from 44% to 66% when they explained only correct answers, and from 44% to 48% with feedback only. This is a water-displacement experiment with children, and accuracy was measured during learning.
- For an added diagnostic phase, [the POED-based VR approach](../claims/poed-vr-better-chemistry-achievement-than-poee.md) [+M] outperformed the POEE-based VR approach for 55 eighth graders learning chemical reaction rate (F = 7.19, η² = 0.12). The log analysis found that [after incorrect answers, POED students read supplementary materials and then answered correctly](../claims/poed-diagnostic-feedback-drives-supplementary-material-use.md) [+M], while POEE students repeated errors.
- For simulation-based inquiry sequences, [ISIA students](../claims/isia-greater-inquiry-process-skills.md) [+W] rated their own inquiry process skills higher than conventional-instruction peers did on a 13-item survey (η² = 0.38) in a quasi-experimental trial. The outcome is a self-rating, not a tested skill.
- For a longer project-based variant, [POESPBEE students reported more pro-environmental behaviour](../claims/poespbee-large-effect-environmental-behavior.md) [+W] and [more positive environmental attitudes](../claims/poespbee-large-effect-environmental-attitudes.md) [+W] than a teacher-centred comparison group, at post-test and follow-up (n = 34 and n = 28, ten weeks). The groups were not randomised and both outcomes are self-reports. The comparison is to a different teaching style, so it does not isolate the cycle.
- For response format, in six advocacy lessons for tutors, [the learning-by-doing condition](../claims/no-condition-main-effect-mcq-vs-open-response-posttest.md) [~M] (multiple choice only, open response only, or both) showed no significant main effect on posttest (F(2, 717) = 0.27, p = .765). Whether this transfers to prediction format is an untested proposal.
- For informal practice reports, [the video-modeling report](../claims/video-modeling-suits-active-deep-learning.md) [+W] records the authors' initial impression, with no systematic data, that video modeling with Tracker suits active, deep learning through predicting, observing and explaining.

Do not turn a d or an η² from different studies into a ranking of configurations, and do not predict delayed retention from in-class gains.

## Fitting the design to a situation

Ask for three facts when the brief omits them: **what the scenario's outcome is and whether learners could plausibly disagree about it**, **what the cycle is for** (revising a concept, diagnosing misconceptions, practising test design), and **how predictions and explanations will be collected and read in a group of this size**.

| If the brief says… | Then change… | Basis |
|---|---|---|
| The goal is a `concept` with a known misconception and a clear outcome to show | Use the full cycle with written predictions and a reasoned contrast in the explanation | [Prediction activities showed the largest gains in a genetics course](../claims/prediction-activities-largest-learning-gains-genetics.md) [+W] |
| Learners are `novice` and have no prior idea about the scenario | Give a short example or familiar case before the first prediction so there is something to reason from | untested proposal |
| Learners are young children | Keep the scenario to one visible variable and have each child make their own prediction rather than watch another's | [Generated predictions beat yoked observation in ages 5–7](../claims/diy-prediction-better-conceptual-learning-than-yoked-observation.md) [+M] |
| A `classroom` teacher plans to run a demonstration | Ask for written predictions before it starts; do not rely on watching alone | [Passive observation of demonstrations went with no gain over not seeing them](../claims/passive-observation-demonstrations-no-learning-gain.md) [+W] |
| The class is `online-self-paced` and the reveal is a video or simulation | Put the prediction entry before the play control, make the written observation a required step, and open the explanation only after both | [Video-based predict-observe-explain with error reductions](../claims/distractor-analysis-hidden-conceptual-learning.md) [+M]; for simulations, untested proposal |
| Learners are `advanced` and the aim is a `skill` such as designing a test | Have them predict what data a proposed experiment would produce, then interpret the data against the question | [One instructor aimed for students to predict data and interpret it](../claims/experimental-design-goal-alignment-test-question.md) [+M] |
| The brief wants to diagnose which misconceptions remain, in a digital environment | Add a diagnostic phase after the explanation, with feedback that sends learners to supplementary material | [POED outperformed POEE in VR chemistry](../claims/poed-vr-better-chemistry-achievement-than-poee.md) [+M] |
| The aim is attitudes or behaviour over several weeks | Embed the cycle in a project; do not expect a single-lesson cycle to carry this | [POESPBEE students reported more positive environmental attitudes after ten weeks](../claims/poespbee-large-effect-environmental-attitudes.md) [+W] |
| Only one short lesson is available (`classroom` or `online-instructor-led`) | Run one cycle on the most diagnostic prediction and leave time for the individual follow-up question | untested proposal |
| The class is large, or predictions will be graded (stakes) | Collect predictions by poll or slip, grade completion and reasoning rather than correctness, and discuss in pairs only after individual commitment | untested proposal |

## The evidence by question

Each question links a general claim whose page gathers the studies behind it in one table, a row per distinct study, with those that count against it. No effect is averaged.

- *Does having learners predict an answer before they see it improve what they learn?* [Generating predictions is effective from lower elementary grades onward, with children benefiting more from predicting than from generating examples](../claims/predicting-effective-young-children.md) [+W]
- *Does watching a demonstration teach much unless learners predict, discuss or explain it?* [Students who passively observe a demonstration learn no more than students who have not seen it, so demonstrations need to engage students actively, for instance by having them predict the outcome](../claims/passive-observation-demonstrations-no-learning-gain.md) [+W]
- *Does conflict-based instruction improve conceptual learning more than standard exposition?* [Conflict-based instruction improves science conceptual learning, though staged contradictions helped only learners who reported being confused, and no study isolates disequilibrium as the mechanism](../claims/cognitive-disequilibrium-motivates-conceptual-change.md) [+M]
- *Does prompting learners to explain what they study or solve improve their understanding, and on which outcomes?* [Prompting learners to self-explain improves understanding and problem solving on immediate tests by a moderate average amount, with little evidence yet on delayed or classroom gains.](../claims/self-explanation-improves-conceptual-understanding.md) [+M]
- *Do learners who explain better, or more, learn more?* [Learning gains from worked-out examples are substantially predicted by qualitative differences in self-explanation characteristics even when time-on-task is controlled](../claims/self-explanation-quality-predicts-learning-gains.md) [~M]

## Elements and limits

[Prediction](../elements/prediction.md), [observation](../elements/observation.md), [self-explanation](../elements/self-explanation.md), [demonstration](../elements/demonstration.md), [experimentation](../elements/experimentation.md), [hypothesis testing](../elements/hypothesis-testing.md), [model revision](../elements/model-revision.md), [misconception probes](../elements/misconception-probes.md) and [structured questioning](../elements/structured-questioning.md). Principles the cycle draws on: [Prompted Self-Explanation](../principles/prompted-self-explanation.md), [Cognitive Activation](../principles/cognitive-activation.md), [Formative Assessment](../principles/formative-assessment.md) and, where a simulation is the reveal, [Use computer tools that let students explore hypotheses and solutions faster](../principles/exploration-tools-fast-hypothesis-testing.md).

This pattern is scoped to a lesson built around observable outcomes that can be predicted. It does not fit content with no observable outcome to reveal, or procedural fluency and recall that need other configurations. The policy supports observation and design reasoning. No claim in this wiki tests the plain cycle as a whole, repeating it across tasks, the proposed dose or the fading schedule, and each needs testing with learners.

## Phases and elements
<!-- One line per phase: the element it uses. learning-design-spec resolves an element to the packs and components that realise it; a phase whose element the wiki lacks says so. -->
1. **Predict** (elicit): [Prediction](../elements/prediction.md). Learners commit to an explicit prediction about the outcome of a scenario, demonstration or measurement before seeing it.
2. **Observe** (reveal): [Observation](../elements/observation.md). Learners watch, run or measure the actual outcome via demonstration, video, simulation or experiment.
3. **Explain** (reconcile): [Self-Explanation](../elements/self-explanation.md). Learners explain the observed result and contrast it with their prediction to surface and revise their reasoning.

## Further evidence, not yet read against this model
Claims that bear on this pattern and that the model above does not yet use. Each marker's direction is the writer's reading and its strength is capped by the claim's recorded evidence.
- [Analyzing contrasting cases before a lecture leads students to predict outcomes using the concepts exemplified in the cases they analyzed, in a crossover interaction](../claims/contrasting-cases-before-lecture-crossover-predictions.md) [~M]

## Claims

- [Asking children to explain correct answers, alone or together with incorrect ones, promoted acquisition of the Correct Rule more than feedback alone; adding incorrect answers showed only a non-significant trend toward further gain](../claims/explain-correct-and-incorrect-answers-learning.md) [+W]
- [DIY prediction advantage on transfer is limited to receptive transfer and does not extend significantly to productive or explicit conceptual transfer](../claims/diy-transfer-advantage-limited-to-receptive-task.md) [-W]
- [Students rate prediction and tell-then-practice activities as more helpful for mastery than for exam performance, while worked examples are rated similarly for both](../claims/prediction-tell-then-practice-rated-more-mastery-than-performance.md) [~W]

## Related Patterns
- [Peer Instruction](../patterns/peer-instruction.md): the commitment is an individual vote on a conceptual question, followed by peer discussion and a revote. The predict-observe-explain cycle instead reveals an observed outcome and asks learners to reconcile it with what they predicted.
- [Experiential Learning Cycle](../patterns/experiential-learning-cycle.md): a general cycle through experience and reflection. This pattern fixes the order as commit, reveal, reconcile, and requires a prediction before the experience.
- [Direct Instruction](../patterns/direct-instruction.md): the content is explained first and then practised. Here learners commit to a prediction first, and explanation follows the reveal.

## Examples

- [Classroom footprinting activity sequence: guided discussion, preliminary thermodynamic calculation, hands-on boiling measurement, and scope reflection](../designs/classroom-footprinting-activity-sequence.md)
- [Dyad composition pairing low-scoring with higher-scoring students to maximize peer conflicts, combined with POE simulation tasks](../designs/dyad-pairing-maximize-peer-conflicts-poe.md)
- [Experimenting and Discussion (ED) learning package](../designs/ed-learning-package.md)
- [Five-step simulation-based learning model for teaching probability (problem, prediction, model, test, evaluation)](../designs/five-step-simulation-learning-model-probability.md)
- [Five-activity predict-observe-explain sequence from Hamiltonian structure to finite measurement statistics](../designs/hamiltonian-to-sampling-activity-sequence.md)
- [Interactive Simulations Instructional Approach (ISIA): a five-step inquiry sequence for conceptual change](../designs/isia-five-step-instructional-sequence.md)
- [Modified predict-observe-explain cycle for scenario-based tutor lessons with pretest/posttest transfer scenarios](../designs/modified-poe-scenario-tutor-lesson.md)
- [Modified predict-observe-explain (POE) instructional design for scenario-based tutor lessons](../designs/modified-poe-scenario-tutor-lessons.md)
- [Predict-observe-explain worksheet-guided video analysis lesson](../designs/poe-video-analysis-lab-lesson-pattern.md)
- [POED-based VR learning system built on UPTALENT SVVR with two-tier diagnostic testing](../designs/poed-based-vr-learning-system.md)
- [POED strategy: extending POEE with a two-tier diagnostic test phase that diagnoses misconceptions and guides knowledge reconstruction](../designs/poed-strategy-framework.md)
- [POEEd (Predict-Observe-Explain-Extend) strategy embedding socio-scientific issues in inquiry learning](../designs/poeed-ssi-inquiry-strategy.md)
- [POESPBEE: POE technique integrated with project-based learning at the beginning, during and after the PBL process](../designs/poespbee-approach-model.md)
- [Ten-week POESPBEE lesson structure: two-part lessons with POE and project stages in weeks 1-5, then one-part project sharing and discussion in weeks 6-10](../designs/poespbee-ten-week-lesson-structure.md)
- [Five-activity predict–observe–explain sequence moving from aligned-basis measurement to finite-sample statistics](../designs/predict-observe-explain-quantum-superposition-sequence.md)
- [Predict–test–measure–revise–explain learning cycle for simulation-based investigation](../designs/predict-test-measure-revise-explain-cycle.md)
- [Prediction–scaffolding/observation–reconciliation cycles with reflection prompts and self-monitoring checkpoints in tutorial design](../designs/prediction-reconciliation-cycle-quilt-design.md)
- [Inquiry-based friction learning path: qualitative exploration with prediction-test cycles followed by quantitative verification experiments](../designs/qualitative-then-quantitative-friction-inquiry-path.md)
- [Laboratory session structure: introductory expectation-probing game, experiments, closing recap](../designs/quizziz-intro-game-lab-structure.md)
- [Tufts minimal-instruction pendulum lab (Galileo challenge and meaning-making session)](../designs/tufts-minimal-instruction-pendulum-lab.md)
- [Detective scaffolding framework: a three-phase instructional sequence grounded in ICAP, productive failure, anchored instruction, and Evidence-Centred Design](../designs/detective-scaffolding-three-phase-framework.md)
- [Student-designed jerry-can emptying experiments as atypical experiments verifying theoretical emptying-time results](../designs/jerry-can-emptying-atypical-experiment.md)
- [Implement POE inquiry cycles through cardboard VR exploration tasks, worksheets, and group discussion](../strategies/poe-cardboard-vr-inquiry-strategy.md)

## Key Sources
- Brod, G., Holstein, E., Weindorf, L., Colantonio, J., Bonawitz, E. & Theobald, M. (2025). Do it yourself: discerning the effects of self-directed activity on conceptual learning. npj Science of Learning. https://doi.org/10.1038/s41539-025-00364-9
- Calis, D. & Yildirim, H.I. (2020). The Effect of Prediction, Observation, Explanation Supported Project-Based Environmental Education on the Levels of Attitude and Behavior Toward the Environment. Educational Policy Analysis and Strategic Research, 15(1), 22-43. https://doi.org/10.29329/epasr.2020.236.2
- Danielle R. Thomas 2025
- Jasmin Lilian Bauersfeld, Bernadette Gold. (2025). Complete or faded double-content examples of video-based analyses: How do they impact student teachers' professional vision of classroom management? Instructional Science. https://doi.org/10.1007/s11251-025-09738-3
- Robert S. Siegler and Zhe Chen. (2008). Differentiation and integration: guiding principles for analyzing cognitive change. Developmental Science 11:4, pp 433–453. https://doi.org/10.1111/j.1467-7687.2008.00689.x
- Walck-Shannon, E. M., Barton, H. D., Rowell, S. F., Chalker, D. L., & Fink, A. (2025). Students Don't Learn the Way They Think They Do in a Large, Active-Learning Genetics Course. CBE—Life Sciences Education. https://doi.org/10.1187/cbe.24-10-0251
- Xinxin Fan, David Geelan and Robyn Gillies. (2018). Evaluating a Novel Instructional Sequence for Conceptual Change in Physics Using Interactive Simulations. Education Sciences. https://doi.org/10.3390/educsci8010029
- Amin Bayat Barooni, Joshua Von Korff, Brian D. Thoms, Zeynep Topdemir, Jacquelyn J. Chini. (2018). Three research-based approaches to the design of physics activities. [doi:10.1119/perc.2017.pr.098](https://doi.org/10.1119/perc.2017.pr.098)
- Cooper A. C., Southard K. M., Osness J. B., Bolger M. S. (2022). The Instructor's Role in a Model-Based Inquiry Laboratory: Characterizing Instructor Supports and Intentions in Teaching Authentic Scientific Practices. CBE—Life Sciences Education. https://doi.org/10.1187/cbe.21-07-0177
- Kuan‑Fu Chen, Gwo‑Jen Hwang, Mei‑Rong Alice Chen. (2025). Precision diagnosis in virtual learning contexts: a predict‑observe‑explain‑diagnose‑based approach to scientific inquiry. Education Tech Research Dev. https://doi.org/10.1007/s11423-025-10527-5
- Laura Ríos, Benjamin Pollard, Dimitri R. Dounas-Frazer, and H. J. Lewandowski. (2019). Pathways to proposing causes for unexpected experimental results. Originally published 2018. [doi:10.1119/perc.2018.pr.rios](https://doi.org/10.1119/perc.2018.pr.rios)
- Ming Fai Pang, Lo Mun Ling. (2011). Learning study: helping teachers to use theory, develop professionally, and produce new knowledge to be shared. Instructional Science. https://doi.org/10.1007/s11251-011-9191-4
- Nathaniel Lasry and Pierre-Osias Christin. (2006). Physics Magic. [doi:10.48550/arXiv.physics/0606151](https://doi.org/10.48550/arXiv.physics/0606151)
- S. Küchemann, P. Klein, H. Fouckhardt, S. Gröber, and J. Kuhn. (2020). Improving students' understanding of rotating frames of reference using videos from different perspectives. arXiv preprint. Originally published 2019. [doi:10.1103/physrevphyseducres.16.010112](https://doi.org/10.1103/physrevphyseducres.16.010112)
- Shayan Majidy. (2024). Addressing misconceptions in university physics: A review and experiences from quantum physics educators. arXiv. [doi:10.48550/arXiv.2405.20923](https://doi.org/10.48550/arXiv.2405.20923)
