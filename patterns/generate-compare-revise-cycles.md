---
type: pattern
id: generate-compare-revise-cycles
title: "Generate-Compare-Revise Cycles"
description: "Run repeatable cycles in which learners first commit to their own answer, prediction, or artifact, then juxtapose it with an external candidate (an AI output, dataset, expert model, or flawed case), argue which is better and why, and revise or re-run their attempt before cycling again."
canonical: true
status: review
generated:
  by: claude/unspecified
  at: 2026-12-15
grain_size: lesson
---

# Generate-Compare-Revise Cycles

> **Pattern** · [All patterns](index.md)
> **Evidence** · 29 claims (11 for, 14 mixed, 4 against) · 25 studies (12 causal, 8 design, 2 qualitative, 2 theoretical, 1 review), `q1`–`q4` · 6 of 25 report an effect size · 28 claims rest on one study

## Description and scope

A reusable policy for a repeatable lesson-scale cycle: **commit to your own answer, prediction or artifact → set it beside an external candidate → argue which is better and why → revise or re-run → name what changed and what triggered it, then cycle on a new prompt, dataset or case**. The external candidate can be an AI output, a new dataset, an expert model or a deliberately flawed case. The order matters to the design: the learner's own attempt exists and is recorded before the external source is seen, so the comparison is between two things rather than a replacement of one by the other. The wiki's designs that use this shape include a comparison-cycle framework for quantitative critical thinking, built around data, and the P-A.I.R. framework (identify, explain, replicate, reflect) for AI use in introductory physics.

**No claim in this wiki tests the Generate-Compare-Revise sequence as a whole, and none tests committing before seeing the external candidate as a component.** The evidence below bears on parts. It covers repeated comparison cycles in lab courses, learners' evaluation of AI output across cycles, and revision with and without AI help. Many of the cited claims involve AI outputs, and the comparison-cycle claims come from lab courses. The phase-by-phase policy and its dose are **untested design proposals**. Use them to gather observations of what learners think before and after the comparison, not to conclude that learners reason well because the cycle was run.

## Inputs: establish the design brief

| Field | Record or elicit |
|---|---|
| Learner and starting observation | What learners can produce before seeing the external candidate. The commit step is the cheapest observation of this. Prior knowledge of the topic and experience with the kind of artifact (essay, model, experiment). Experience judging AI or expert output. Preserve unknowns rather than labelling learners `novice` or `advanced`. |
| Context and activities | Setting (`classroom`, `online-instructor-led`, `online-self-paced`, `workplace`). What the external candidate is, who or what produced it, and whether it has known flaws the designer planted. The medium of the commit (written, drawn, a data prediction). Minutes per phase. How many cycles fit. What revising means here (editing a text, changing a model, re-running a measurement). |
| Learner-valued goal | Ask what learners want from the cycle. Some want the correct answer fast, and an external candidate is an easy source of it. Record disagreement with the designer's objective. |
| Designer objective | What the cycle is for: a `concept` revised, a `skill` of evaluating outputs, a `procedure` improved, or the habit of iterating. These need different instruments. |
| Outcome | The observation that will show it: the revised artifact, the stated reasons for preferring one attempt, an individual re-attempt made without the external source, a reflection note, and the horizon (`immediate` in the lesson or `delayed`). |

A request to "use AI so students think critically" does not specify these inputs. Ask for them before choosing the candidate, the criteria or the number of cycles. Check that learners can attempt the prompt unaided at all. If they cannot, the commit step produces nothing to compare.

## Sequence and conditional policy

1. **Commit.** Learners produce their own answer, prediction or artifact before seeing the external candidate ([Argument Construction](../elements/argument-construction.md)). Make it short, written and saved, with a stated reason for the answer where the prompt allows. Withhold the candidate until the commit is submitted. Record what was asked and the time given. This is the only observation of the learner's thinking that the external source has not yet shaped.
2. **Compare.** Learners place their attempt and the candidate side by side and list differences before judging either ([Comparing Cases](../elements/comparing-cases.md)). Early on, give a short comparison template (what agrees, what differs, what each assumes). Later, learners build their own.
3. **Critique.** Learners argue which attempt is better and why, citing evidence, and must name at least one error or limit on **both** sides ([Justification & Argumentation](../elements/justification-argumentation.md)). As an untested proposal, treat a verdict that keeps some of the candidate and drops some of it as an acceptable outcome, not a failure, provided the reasons are stated.
4. **Revise.** Learners revise the answer, model or artifact, or re-run the experiment, and record what they changed and the reason for each change ([Model Revision](../elements/model-revision.md)). Ask for the revision before any further consultation of the external source.
5. **Reflect.** Learners name what changed in their thinking and what triggered it ([Metacognitive Strategies](../elements/metacognitive-strategies.md)). Then start the next cycle on a new prompt, dataset or case, so the cycle is not repeated on the same item.

**Dose and fading (untested proposal).** In a lesson-length session, run one full cycle with a commit of a few minutes, and two to three short cycles if the artifact is small. Plan several cycles across a course so the habit is practised. In early cycles, give the criteria, the comparison template and a candidate with planted flaws, and require the written reasons. In later cycles, ask learners to propose the criteria, give candidates whose flaws are not flagged, and drop the template. Ask learners to produce or source the candidate themselves only once they can critique one reliably. Move to the next stage on the observed critiques (are both sides' limits named?), not on the number of cycles completed.

| Observation | Discriminating probe | Proposed action, with its uncertainty |
|---|---|---|
| Commits are blank, one line, or look copied from the candidate | Compare saved commit times with the time the candidate was shown. Ask a few learners what they took the prompt to ask. | Lock the candidate until the commit is submitted and shorten the commit. If learners lack the concept, teach or show an example first. This is an untested proposal, and a thin commit may mean unclear prompts rather than reluctance. |
| Learners adopt the candidate without naming limits | Ask each learner for one error or limit of the candidate and one of their own. | Add the both-sides requirement and a planted flaw. [Critical examination of AI output rose across cycles, unevenly](../claims/critical-evaluation-of-ai-outputs-increased-unevenly.md) [~M], with some learners still seeking AI confirmation in later cycles, so expect to repeat the prompt rather than assume it takes. |
| Revision is mostly consulting the tool again | Ask learners to explain each change without the tool open. Compare the revision log with the critique. | Require a written revision and its reason before further consultation. A process-mining comparison of revision-stage trace data [reports a revision loop centred on consulting ChatGPT in the ChatGPT group](../claims/chatgpt-process-map-loop-metacognitive-disengagement.md) [~M], while the human-expert group strengthened connections between revising and reading, orientation and evaluation. That comparison involved no commit-first step. No claim in this wiki tests whether committing first changes the pattern, so the order is a proposal, not a safeguard. |
| Revised artifact improves but individual re-attempts are weak | Give a new, similar prompt to answer alone, with no candidate. | Treat the improved artifact as a product observation only, and add explanation and another individual attempt. [Score improvement in the ChatGPT group](../claims/chatgpt-greater-essay-score-improvement.md) [~M] is a measure of revised essays and does not settle what learners can do alone. |
| Critique says only "mine is worse" or "the AI is wrong" | Ask for the specific evidence, data point or criterion. | Provide criteria or sentence starters and model one critique. Untested proposal. |
| Learners cannot find flaws in the candidate | Check the commit for missing prior knowledge. Ask what a correct answer would look like. | Add worked explanation or an example before the next cycle, and use an obvious planted flaw first. [Active engagement with AI outputs was reported to depend on prior knowledge](../claims/active-ai-engagement-depends-on-prior-knowledge.md) [~M], and the entries are second-hand. |
| Reflection notes are generic ("I learned a lot") | Ask for the one difference between the first and revised versions that mattered most. | Ask for a named trigger (a specific difference, a data point, an argument) in each note. Untested proposal. |

## Choosing configurations from evidence

- For repeated cycles with a graded emphasis on iterating, [repeatedly instructed and graded comparison cycles in an introductory physics lab](../claims/comparison-cycles-sustained-method-changes.md) [+M] were followed, in a cohort comparison with a prior-year control, by over half of the experimental students continuing to make or propose changes to their methods after instructions were removed. No effect size is printed. It supports repeating cycles and giving credit for the iteration, not the effect of a particular candidate, an AI source or commit-first ordering.
- For reasoning quality, [comparison-cycle instruction raised the sophistication of written reasoning](../claims/comparison-cycles-reflection-sophistication.md) [~M] in the first-year lab cohorts, with the gap most dramatic when the model was inadequate. The sophomore-lab difference was not statistically significant. Expect effects to vary with the setting.
- For learners' growing skepticism of AI, [critical examination of AI outputs increased across learning cycles, unevenly](../claims/critical-evaluation-of-ai-outputs-increased-unevenly.md) [~M] is an observational field note from later cycles of an eight-week intervention, where some participants kept seeking confirmation from AI before contributing their own interpretations. It supports planning for several cycles and checking who still defers.
- For the critique step, [coded student responses to LLM feedback showed reflection, rebuttal and acceptance](../claims/deep-engagement-llm-feedback-reflection-rebuttal-acceptance.md) [+M]. Two blind coders found evidence of reflection in 92.7%, rebuttal in 87.8% and acceptance in 93.6% of responses on average, which the authors read as students making active decisions about what feedback to accept and what to rebut. This is consistent with asking learners to judge a candidate rather than simply take it. It is a coding of what students wrote. It does not test a requirement to state what is accepted and what is rebutted, and no claim in this wiki tests that requirement.
- For the evaluative loop, [student-agent interaction showed a significant Query-Evaluation-Query verification loop](../claims/query-evaluation-verification-loop.md) [+M], which the authors read as students critically evaluating agent output. [A review of AI-mediated design learning](../claims/ai-iteration-generation-selection-evaluation-revision.md) [+M] describes AI-supported iteration as generation, selection, evaluation and revision rather than one-off generation. Both fit the shape of the cycle.
- For the form of the support, [reflective and hybrid GenAI feedback designs outperformed direct GenAI feedback](../claims/genai-feedback-design-argument-quality-gain.md) [+M] on an immediate argument-quality gain (d = 0.29 and 0.40 against direct GenAI), and direct GenAI feedback improved on peer feedback (d = 0.25), in a multisite cluster-randomized experiment. It supports building reflection around AI input. It does not test the commit-first order.
- For what the supports change in revision, [supported groups (AI, human expert, checklist) engaged more in elaboration, organisation and orientation during revision](../claims/agent-support-srl-frequency-differences-revision.md) [~M], while the AI and human-expert groups read less than the control group. A more active revision stage can come with less reading of the source material.
- For self-regulation limits, [reaching a qualitative SOLO phase in GenAI interaction required repeated meta-level learner interventions](../claims/genai-qualitative-shift-requires-meta-level-interventions.md) [-W]. It is a reflective demonstration, and the authors say the learner needed fairly advanced self-regulatory skills to tune the tool. Do not assume novices critique and steer well without support.
- For how learners distribute across engagement, [observed AI-mediated interpretive episodes fell into dependent, enhanced and critical trajectories](../claims/three-developmental-trajectories-episode-distribution.md) [~M], with fully critical engagement least frequent in a 42-episode observational corpus. Plan for mixed engagement within a class.
- For learner-reported benefits, [qualitative themes credited P-A.I.R.](../claims/pair-qualitative-benefit-themes.md) [+M] with, among others, metacognitive prompt-crafting. Students described needing to understand the problem structure themselves first. [Students' reported GenAI feedback as enabling iterative learning and low-stakes practice](../claims/iterative-feedback-low-stakes-practice-themes.md) [+W] is qualitative self-report from one case study.
- For repetition across sessions, [prompt revisions per session rose from 1.8 in Week 2 to 4.6 in Week 11](../claims/prompt-revision-engagement-increase.md) [+M] in a single cohort, which the author reads as deeper engagement with iterative thinking. No inferential test is printed, and it shows revising behaviour, not learning.
- For repeated measurement across cycles, [group-by-cycle interactions](../claims/group-cycle-interactions-formative-outcomes.md) [~M] were significant for revision quality and self-assessment accuracy, widening across cycles, but not for feedback actionability. This was AI-supported formative assessment in English writing, so carry it to other settings only as a reason to measure each cycle.

Do not convert these into a combined effect size, rank the configurations by marker, or predict delayed retention from in-lesson critique quality. A precise abstention names the missing comparison. No claim here compares cycles that begin with a learner commit against cycles that begin with the external candidate.

## Fitting the design to a situation

Ask for three facts when the brief omits them: **what the external candidate is and how reliable it is** (AI output, data, expert model, planted flawed case), **what the learners can produce unaided before seeing it**, and **what the cycle is for** (a concept revised, evaluating sources, improving a procedure, or the habit of iterating).

| If the brief says… | Then change… | Basis |
|---|---|---|
| Learners are `novice` on the topic and the goal is a `concept` | Explain or show an example first, use a candidate with an obvious planted flaw, supply criteria and a template, and run one short cycle | [Active AI engagement depends on prior knowledge](../claims/active-ai-engagement-depends-on-prior-knowledge.md) [~M] |
| Learners are `advanced` in the artifact type | Let learners set the criteria, use candidates whose flaws are not flagged, and ask for a written verdict that states what they keep, what they reject and why | untested proposal |
| The goal is a `procedure` or `skill` practised with data or an experiment (`classroom` lab) | Make the revise step a re-run of the measurement or method, and give credit for iterating, not only the final value | [Graded comparison cycles in a physics lab](../claims/comparison-cycles-sustained-method-changes.md) [+M] |
| The setting is `online-self-paced` with an AI candidate | Require the written commit before the tool opens, a revision written before further consultation, and a reflection note naming the trigger | [Revision loop centred on consulting ChatGPT](../claims/chatgpt-process-map-loop-metacognitive-disengagement.md) [~M] |
| Learners are new to steering AI and have little self-regulation | Add scaffolds that demand the meta-level moves (state your criteria, ask for a simplification, say what is unclear) rather than relying on learners to do so | [Qualitative shift needed repeated learner interventions](../claims/genai-qualitative-shift-requires-meta-level-interventions.md) [-W] |
| The course runs many sessions and some learners keep deferring to the candidate | Repeat cycles on new cases, rotate which side is flawed, and check who still seeks confirmation before contributing | [Critical examination rose across cycles, unevenly](../claims/critical-evaluation-of-ai-outputs-increased-unevenly.md) [~M] |
| Only one lesson slot (`classroom`) | Run one cycle, compare on two or three criteria, and push the reflection to a written exit note | untested proposal |
| The class is `online-instructor-led` | Use breakout pairs with a shared document, where the commit is saved before the candidate is posted and the critique is written | untested proposal |
| The work is graded | Give credit for the iteration itself (the changes made and the reasons for them), not only for the final artifact | [Graded comparison cycles in a physics lab](../claims/comparison-cycles-sustained-method-changes.md) [+M], which graded iterating to improve measurements; grading a revision log is an extension of it, not what was studied |
| A group product is shared, or the aim is to know what each learner can do alone | Add an individual re-attempt on a new prompt with no candidate available, and grade it separately from the group product | untested proposal |

## Elements and limits

Phase elements: [Argument Construction](../elements/argument-construction.md), [Comparing Cases](../elements/comparing-cases.md), [Justification & Argumentation](../elements/justification-argumentation.md), [Model Revision](../elements/model-revision.md) and [Metacognitive Strategies](../elements/metacognitive-strategies.md). Related elements: [Iterative Learning](../elements/iterative-learning.md), [Revision](../elements/revision.md), [Reassessment](../elements/reassessment.md) and [Generative Processing](../elements/generative-processing.md). Principles the pattern draws on: [Feedback Loops](../principles/feedback-loops.md), [Assessment for Learning](../principles/assessment-for-learning.md), [Active Learning](../principles/active-learning.md), [Scaffolding](../principles/scaffolding.md) and [Technology should augment, not supplant, learning processes](../principles/technology-augments-not-supplants-processes.md).

This pattern is scoped to a lesson-level routine. It is not a full course design, an extended project or a tutoring system, and recall or fluency goals need other configurations. No claim in this wiki tests the whole cycle, commit-before-compare as a component, or any phase length or number of cycles. The fading schedule, the both-sides requirement, the planted-flaw candidates, the keep-and-reject verdict, the individual re-attempt and the online variants are untested proposals. The supporting claims come from specific settings (lab courses, AI-feedback and writing studies, one eight-week intervention). Check each against the learners and domain you have before relying on it.

## Phases and elements
<!-- One line per phase: the element it uses. learning-design-spec resolves an element to the packs and components that realise it; a phase whose element the wiki lacks says so. -->
1. **Commit** (elicit own thinking): [Argument Construction](../elements/argument-construction.md). Learners produce their own initial answer, prediction, or artifact before seeing any external source.
2. **Compare** (juxtapose with external): [Comparing Cases](../elements/comparing-cases.md). Learners set their own attempt side-by-side with the external candidate (AI output, new data, expert model, or problematic case).
3. **Critique** (adjudicate): [Justification & Argumentation](../elements/justification-argumentation.md). Learners argue which attempt is better and why, citing evidence and naming errors or limits on both sides.
4. **Revise** (update own work): [Model Revision](../elements/model-revision.md). Learners revise their answer, model, or artifact, or re-run the experiment, in light of the critique.
5. **Reflect** (consolidate): [Metacognitive Strategies](../elements/metacognitive-strategies.md). Learners name what changed in their thinking and what triggered it, then the cycle repeats on a new prompt, dataset, or case.

## Further evidence, not yet read against this model
Claims that bear on this pattern and that the model above does not yet use. Each marker's direction is the writer's reading and its strength is capped by the claim's recorded evidence.
- [A multi-step three-prompt model with human control between steps generated more acceptable MCQ prototypes than a single direct prompt](../claims/multi-step-prompt-model-mcq-prototypes.md) [~M]
- [One round of self-critique improves GPT-4's GMSL reframings, and nearly doubles students' hypothetical challenge-seeking relative to original utterances](../claims/self-critique-improves-gmsl-reframings.md) [~M]
- [Iterative generate-then-refine with multi-axis critiques raises the share of usable generated simulations from 3.5% after first generation to 69.3% after 10 improvement rounds](../claims/generate-then-refine-raises-usable-simulations-3-5-to-69-3.md) [~M]
- [A single learner→teacher→evaluator iteration yields sufficiently accurate output; additional refinement iterations did not improve results](../claims/facet-single-iteration-sufficient.md) [-M]
- [CS novices' pedagogical prompt writing improved significantly on all six prompt components from pre-test to post-test after a scenario-based pedagogical prompting intervention (single group, no control)](../claims/pedagogical-prompting-intervention-improves-prompt-writing.md) [+M]
- [Learning-oriented prompting gains scaled monotonically with the designed ICAP engagement level of the instruction](../claims/prompting-gains-scale-icap-engagement.md) [+M]
- [In an immediate post-test design, participants with an unrestricted chatbot achieved significantly higher learning deltas than participants with a Socratic chatbot (d = 0.80) or an EEG-adaptive exercise system (d = 0.85)](../claims/unrestricted-chatbot-higher-learning-delta-than-socratic-and-adaptive.md) [-M]
- [Perceived conceptual clarity was strongly associated with perceived helpfulness of AI-replicated practice problems](../claims/pair-clarity-replication-helpfulness-correlation.md) [+M]
- [Live feedback tags provided only modest adaptability gains under a five-tag turn-end schema](../claims/live-feedback-tags-modest-gains.md) [-M]
- [Feedback type shifts engagement by question type: educator feedback yields more MCQ submissions while AI feedback trends toward more open-ended revisions, with no overall difference](../claims/feedback-type-shifts-engagement-by-question-type.md) [~M]
- [Self-regulated learners who discussed lecture material with the Feynman Bot achieved higher mean learning gains than passive learners studying the same material for the same time](../claims/feynman-bot-higher-learning-gain.md) [~M]
- [The example-based one-step model produced about half acceptable MCQs in series, with minor correction raising example-based acceptance by 15%](../claims/mcq-series-example-based-acceptance.md) [~M]

## Related Patterns
- [Experiential Learning Cycle](experiential-learning-cycle.md): a general cycle through experience and reflection. This pattern is narrower: each cycle turns on a recorded commit and a comparison with an external candidate.
- [AI Tutoring](ai-tutoring.md): the AI leads the interaction. Here the AI output is one candidate the learner must evaluate, and the learner's own attempt comes first.
- [Structured Peer Review](structured-peer-review.md): peers' work is the object of review. Here the external candidate may be a dataset, an expert model or AI output, and the reviewer revises their own work in the same cycle.
- [Worked Examples](worked-examples.md): an expert solution is studied. Here an expert model is compared against the learner's own attempt and argued over, and it may be flawed.

## Examples
- [Three-phase ideal model for blog-assisted life education instruction (preparation, implementation, finish)](../designs/blog-assisted-life-education-three-phase-model.md)
- [While-noticing stage pairs contrastive-critical framing with transformed practice as interrelated tasks](../designs/cft-while-noticing-tasks-pattern.md)
- [Digital fraction-bar learning environment with six experimental groups](../designs/digital-fraction-bar-learning-environment-six-groups.md)
- [E-Writing instructional design program on Google Sites for Thai EFL essay writing](../designs/ewriting-instructional-design-program-google-sites.md)
- [FRAC Feedback Literacy Script (Filter–Reason–Act–Check)](../designs/frac-feedback-literacy-script.md)
- [Generalisation Assessment Game (GAG)](../designs/generalisation-assessment-game.md)
- [Generate–compare–revise process for data-driven inquiry into algorithm efficiency](../designs/generate-compare-revise-algorithm-inquiry-process.md)
- [Dedicated Google Sites platform for methodical ECG interpretation](../designs/google-sites-ecg-interpretation-platform.md)
- [The 'Make an Oscillator' making project in the Tufts computational physics course](../designs/make-an-oscillator-making-project.md)
- [The six-cards task for eliciting argumentation about decimal fraction magnitude](../designs/six-cards-decimal-construction-task.md)
- [Six-step classroom C/I process: ideas, questions, positive comments, negative comments, metric, new ideas — cycled to refine the solution](../designs/six-step-ci-classroom-process.md)
- [Student-Authored Texts for Conceptual Change](../designs/student-authored-texts-for-conceptual-change.md)
- [Three-activity framework for interventions that use grades to improve calibration accuracy](../designs/three-activities-grades-calibration-framework.md)
- [Three-phase instructional workflow with iFlytek Spark in property law sessions](../designs/three-phase-genai-workflow-property-law.md)
- [Two-hour classroom AI literacy workshop combining LLM concepts with agency-preserving regulation practice](../designs/two-hour-ai-literacy-regulation-workshop.md)
- [Writing Lab six-lesson lesson-series pattern alternating divergent and convergent thinking with a fixed compare-contrast, generate, select, apply, evaluate activity cycle](../designs/writing-lab-alternating-divergent-convergent-lesson-pattern.md)
- [Custom-built web application integrating an AI chatbot into a three-part diagnostic reasoning case](../designs/ai-integrated-diagnostic-reasoning-web-application.md)
- [Concept-mapping lesson sequence with individual maps, display, and reference-map comparison](../designs/cm-lesson-sequence-display-and-reference-maps.md)
- [Compound Line Graph lesson (Jiangsu Education Edition, Grade 5) integrating AI prediction comparison into mathematics instruction](../designs/compound-line-graph-ai-integration-lesson.md)
- [Guided group reflection using the Mamede and Schmidt deliberate reflection framework](../designs/ggr-deliberate-reflection-framework.md)
- [Klamen et al.'s online video-based critical clinical competency curriculum for deliberate clinical reasoning practice](../designs/klamen-online-clinical-reasoning-ccc-curriculum.md)
- [AI-integrated analogy-generation survey activity on the Morse potential curve](../designs/morse-potential-ai-analogy-survey-activity.md)
- [Classroom-oriented multi-metric HOM instructional module for upper-division quantum optics](../designs/multi-metric-hom-instructional-module.md)
- [Pair-based, discovery-oriented LLM analysis activity following an eight-week disciplinary module](../designs/pair-based-discovery-llm-analysis-activity.md)
- [The P-A.I.R. framework: a four-step structured AI-use cycle of identify, explain, replicate, and reflect](../designs/pair-framework-identify-explain-replicate-reflect.md)
- [Reasoning-Centered Product Loop: Orient, Visualize, Repair, Retrieve, Verify](../designs/reasoning-centered-product-loop.md)
- [Five-function personalized example feedback pattern: on-demand analysis, similar better example, colored highlighting, dismissible suggestions, reflection space](../designs/relex-five-design-functionalities.md)
- [Three instructional supports for scaffolding preservice teachers' revision of mathematical explanations](../designs/three-instructional-supports-pst-explanation-revision.md)
- [Three-week module structure distributing simulation, experiment, and comparison work across days](../designs/three-week-simulation-experiment-module-structure.md)
- [Strategic friction via required written justification as a cognitive forcing function for critical AI uptake](../designs/written-justification-cognitive-forcing-function.md)

## Key Sources
- Ates, H. (2026). Human-centered GenAI feedback design in higher education: a multisite experiment on direct, reflective, and hybrid approaches to scientific argumentation. International Journal of Educational Technology in Higher Education. https://doi.org/10.1186/s41239-026-00614-9
- Fan, Y., Tang, L., Le, H., Shen, K., Tan, S., Zhao, Y., Shen, Y., Li, X., & Gasevic, D. (2025). Beware of Metacognitive Laziness: Effects of Generative Artificial Intelligence on Learning Motivation, Processes, and Performance. British Journal of Educational Technology. https://doi.org/10.1111/bjet.13544
- N.G. Holmes, Carl E. Wieman, D.A. Bonn. (2015). Teaching critical thinking. Proceedings of the National Academy of Sciences. https://doi.org/10.1073/pnas.1505329112
- Daniel M. Oppenheimer, Trent N. Cash, Allison E. Connell Pensky. (2025). You've Got AI Friend in Me: LLMs as Collaborative Learning Partners. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-025-00521-6
- Jason Zagami. (2026). Generative AI as a cognitive partner: personalised GPTs and differentiated learning in undergraduate teacher education. Education Tech Research Dev. https://doi.org/10.1007/s11423-026-10746-4
- Kenzhebayeva Z 2026
- Kenzhebayeva Z 2026 (2)
- Li, X., Liu, Z., Jiang, S., Chen, J., & Chen, W. (2026). The impact of an LLM-based educational agent on learning achievement, cognitive dynamics, and student perceptions in computer science education. International Journal of STEM Education. https://doi.org/10.1186/s40594-026-00641-y
- Paul, B. (2026). P-A.I.R.: A Structured AI-Replication Framework for Active Learning in Introductory Physics. arXiv. [doi:10.48550/arXiv.2607.18587](https://doi.org/10.48550/arXiv.2607.18587)
- Rummel, N., Nachtigall, V., & Panadero, E. (2026). “With a Thermomix You Lose the Ability to Cook”: A Kitchen Machine Analogy for Applications of Generative AI in Education. https://arxiv.org/abs/2609.09856 [doi:10.48550/arxiv.2609.09856](https://doi.org/10.48550/arxiv.2609.09856)
- Voicu, C.-G. (2026). AI-Mediated Learning and the Restructuring of Interpretive Cognition: A Developmental-Critical Model for Social Sciences and Humanities Education. Journal of Digital Pedagogy, 5(1), 37–51. https://doi.org/10.61071/jdp.2665
- Yao X-C and Fan L 2026
- Yu J, Liu L and Zhu Q (2026). Is hands-on learning still necessary in the age of AI? A thematic review. Front. Psychol. 17:1897168. https://doi.org/10.3389/fpsyg.2026.1897168
- Haifang Liu. (2026). AI-enhanced legal pedagogy: a case study of generative AI integration in property law courses. Education Tech Research Dev. https://doi.org/10.1007/s11423-026-10698-9
- Linus Brunnström & Lisa Palmqvist. (2026). AI-interaction literacy: reflections on how generative AI might be used to support self-regulated learning in higher education. Assessment & Evaluation in Higher Education. https://doi.org/10.1080/02602938.2026.2731261
