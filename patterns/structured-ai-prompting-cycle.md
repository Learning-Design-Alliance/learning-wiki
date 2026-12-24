---
type: pattern
id: structured-ai-prompting-cycle
title: "Structured AI Prompting Cycle"
description: "Structure learner work with a generative AI as a repeating cycle in which learners craft a structured prompt, probe and evaluate the AI's output against explicit criteria, and refine their prompt or product before iterating again."
canonical: true
status: review
generated:
  by: claude/unspecified
  at: 2026-12-15
grain_size: lesson
---

# Structured AI Prompting Cycle

> **Pattern** · [All patterns](index.md)
> **Evidence** · 34 claims (16 for, 14 mixed, 4 against) · 27 studies (8 causal, 6 design, 5 associational, 3 review, 3 theoretical, 2 qualitative), `q1`–`q3` · 1 of 27 report an effect size · 32 claims rest on one study

## Description and scope

A reusable policy for structuring learner work with a generative AI as a repeating cycle: **craft a structured prompt → interrogate the response → evaluate it against explicit criteria → refine the prompt or product → consolidate what the exchange taught**. It draws on the [Scaffolding](../principles/scaffolding.md) principle, since the structure and criteria carry part of the load the learner cannot yet carry. It also draws on [Technology should augment, not supplant, learning processes](../principles/technology-augments-not-supplants-processes.md), because the learner, not the tool, does the judging and revising. The grain is a lesson: one or more passes through the cycle inside a session, with later sessions repeating it. Two designs in the wiki illustrate it. A five-step prompting framework (Clarify, Organize, Integrate, Differentiate, Correct) was used for AI-supported review in construction engineering education. The P-A.I.R. framework (identify, explain, replicate, reflect) was used in introductory physics.

**No claim in this wiki tests the five-phase cycle as a whole, or the consolidate phase as a component.** The evidence below bears on parts: theory-guided prompting against unprompted AI access, teaching prompt writing, iteration as a sequence of activities, and uneven growth in critical evaluation. Several claims are qualitative, single-cohort or reflective demonstrations. The dose and fading policy is an **untested design proposal**. Use it to gather observations of what learners do with the AI's output, not to certify understanding because the learner's prompts looked well formed.

## Inputs: establish the design brief

| Field | Record or elicit |
|---|---|
| Learner and starting observation | What learners can do before the cycle: a prompt they write cold, an explanation of the topic in their own words, how they judge an AI answer shown to them. Prior knowledge of the content (evaluating output needs it) and prior experience with the tool. Keep unknowns as unknowns rather than labelling learners `novice` or `advanced`. |
| Context and activities | Setting (`classroom`, `online-instructor-led`, `online-self-paced`, `workplace`), which AI tool, whether it sits behind a structured interface or a blank chat, number and length of cycles, whether logs of prompts and responses are kept, solo or paired work, and what the instructor does between cycles. |
| Learner-valued goal | Ask what learners want from the AI (a quick answer, feedback, practice problems, an explanation) and why. Record where it differs from the designer's objective; getting a fluent answer is not the same as understanding it. |
| Designer objective | What the cycle is for: understanding a `concept`, producing a product (an essay, a design, a set of items), learning to prompt as a `skill`, or practising `procedure`s with generated problems. These need different criteria and different outcome instruments. |
| Outcome | The observation that will show it: a prompt scored against a rubric, an explanation or product written without the AI, a new question answered alone, a record of what the learner changed after evaluating, and the horizon (`immediate` or `delayed`). |

A request to "have students use AI well" does not specify these inputs. Ask for them before prescribing the number of cycles, the criteria or an expected gain. Check that the task has something to evaluate against; a request for a plain fact gives the interrogate, evaluate and refine phases nothing to work on.

## Sequence and conditional policy

1. **Craft the prompt** ([Prompts](../elements/prompts.md)). The learner writes a prompt that states a role for the AI, the task and the constraints (length, sources, level, what to avoid). For early sessions, supply a template and an example prompt with its parts labelled. Ask the learner to write the prompt before opening the tool and to say what they expect back; that expectation is the first individual observation.
2. **Interrogate** ([Structured Questioning](../elements/structured-questioning.md)). The learner asks follow-up questions of the response: to clarify a term, extend an idea, or test a claim by asking for a justification, an alternative or a counter-case. Give a short list of question types (why, what if, what is the evidence, what would a critic say) and ask for at least two before judging.
3. **Evaluate** ([Self-Assessment](../elements/self-assessment.md)). The learner judges the output against criteria written before the cycle: accuracy against course materials, whether the reasoning is explained rather than listed, fit to the constraints in the prompt. Record the judgement and the evidence for it before any revision. Where the learner cannot judge, record that as an observation about their knowledge, not as a failure of the step.
4. **Refine** ([Revision](../elements/revision.md)). The learner rewrites the prompt, the product or both, citing the evaluation note that motivates each change, and re-engages the AI. A change with no stated reason is a sign that the learner is tuning wording rather than responding to a judgement.
5. **Consolidate** ([Reflection Activities](../elements/reflection-activities.md)). Without the AI open, the learner writes what the exchange taught about the content and what it taught about prompting (which parts of the prompt changed the output, which questions exposed a weakness), and keeps it as a reusable note, prompt or checklist for the next cycle.

**Dose (untested proposal).** In one lesson, plan two passes through steps 1–4 and one consolidation, so there is a first output to evaluate and a second to compare it with. Across a course, repeat the cycle on a regular schedule, changing the task each time. One design-based study of undergraduate teacher education reported [prompt revisions per session rising from 1.8 to 4.6](../claims/prompt-revision-engagement-increase.md) [+M] across a semester, with no inferential test printed; it describes engagement, not a dose that works.

**Support from early to late sessions (untested proposal).** Early: teacher-supplied prompt template, written criteria and a modelled evaluation of one output. Middle: the learner uses the template but writes or edits the criteria. Late: the learner chooses the prompt structure and criteria, and the instructor samples the evaluation notes. Fade only after an observation shows the learner supplying the part unaided. One study reports that a [structured interface raised self-written prompt text only while it was in use](../claims/self-generated-prompt-input-marginal-learning-association.md) [~M]: there was no difference in a later session when everyone used the normal interface. Check for the same drop when the scaffold comes off.

| Observation | Discriminating probe | Proposed action, with its uncertainty |
|---|---|---|
| Prompts are one line, with no role or constraints | Score the prompt against the template parts; ask the learner what each part is for. | Teach the components with a short scenario-based practice. In one corpus of student prompts, [role-based prompting and delimiters were almost entirely absent](../claims/student-prompts-subset-foundational-techniques.md) [~W], so state them explicitly rather than assuming learners supply them. |
| Learner accepts the first output and moves on | Ask for the criterion the output was judged against and one thing in it that is wrong or thin. | Require the evaluation note before the refine step. [Critical examination of AI output increased across cycles, but unevenly](../claims/critical-evaluation-of-ai-outputs-increased-unevenly.md) [~M], with some learners still seeking confirmation from the AI; expect variation and do not read silence as agreement. |
| Learner cannot say whether the output is correct | Ask them to explain the topic without the AI, then compare with the output. | Teach or recall the content first and model an evaluation. [Active engagement with AI outputs is reported to depend on prior knowledge](../claims/active-ai-engagement-depends-on-prior-knowledge.md) [~M]; the revision-depth finding there is second-hand. |
| Output is polished but lists ideas without explaining them | Ask the learner to explain two of the listed points in their own words. | Add a criterion that points must be explained, not named. A reflective demonstration found [default output stayed at a list-like, pedagogically thin level](../claims/genai-default-output-multistructural-pedagogically-thin.md) [-W] on one exam question; one case, so a caution, not a rate. |
| Revisions change only wording and the output does not improve | Compare successive prompts: is the content of the request different or only the phrasing? | Ask for the evaluation finding that justifies each change, and add an interrogate question before the next rewrite. A perspective piece says [students without guidance rarely move beyond prompt tuning](../claims/prompt-response-interface-limits-learning-value.md) [-W]; theoretical, not a measured rate. |
| Learner gets stuck and the AI does not adapt | Check whether the learner asked for a simpler or shorter response. | Teach the explicit requests (simplify, condense, give one step). In a reflective demonstration, [improvements came only after explicit learner requests](../claims/genai-qualitative-shift-requires-meta-level-interventions.md) [-W], and the authors say this demanded advanced self-regulation. One case, so treat it as a risk to watch. |
| Many iterations, but the learner's own understanding is unchanged | Give a new question to answer alone after the cycle. | Judge the cycle by prompt quality and understanding, not by count of iterations. One study found [prompting patterns unrelated to task performance, with greater gains only for understanding-driven prompters with high-quality prompts](../claims/understanding-driven-prompting-predicts-learning.md) [~M]. Whether this holds in other settings is not shown. |
| The revision loop is mostly "ask the AI again" | Check from logs or a screen record whether the learner reread the source or the criteria between rounds. | Add a no-AI step in refine (reread the source, compare with the criteria). In one process-mining study the [ChatGPT group's revision loop centred on consulting ChatGPT](../claims/chatgpt-process-map-loop-metacognitive-disengagement.md) [~M], while the human-expert group strengthened links between revising and reading. |

## Choosing configurations from evidence

- For **structured prompting against unprompted access**, [theory-guided five-step prompting](../claims/structured-prompting-improves-open-ended-ai-learning.md) [+M] was tested in a randomized experiment with 95 construction-engineering undergraduates. The prompted group had a higher mean on rubric-scored open-ended responses (12.41), and the omnibus ANOVA across slide-based, prompted and unprompted groups was significant. The [overall post-test score](../claims/prompted-ai-raises-overall-post-test-score.md) [+M] was also higher for the prompted group (18.86) than for the unprompted (15.73) and slide-based (15.35) groups. This supports structure around AI use, not unprompted access alone; it is one study in one field.
- For **how the interaction feels**, [structured prompting raised perceived clarity and dependability but not novelty](../claims/prompting-raises-perspicuity-dependability-lowers-novelty.md) [~M]. In the same experiment Perspicuity was 1.59 against 0.77 and Dependability 1.23 against 0.78, while Novelty fell from 0.12 in the control condition to −0.51 (prompted) and −0.71 (unprompted). Where surprise or originality matters, treat this as a cost to check.
- For **iteration itself**, a thematic review reports that [AI-supported design iteration consists of generation, selection, evaluation and revision](../claims/ai-iteration-generation-selection-evaluation-revision.md) [+M] rather than one-off generation. This matches phases 1, 3 and 4 of the cycle. In a case study, [four of eleven pre-service EFL teachers described refining their ChatGPT prompts over time](../claims/chatgpt-inquiry-based-learning-pattern.md) [~W], but most logged questions were single prompts with no follow-up, so iteration may need to be asked for. Neither shows that cycles cause learning.
- For **teaching the prompting skill**, [novices' pedagogical prompt writing improved after a scenario-based intervention](../claims/pedagogical-prompting-intervention-improves-prompt-writing.md) [+W] on all six prompt components from pre-test to post-test in one group of 22 undergraduate CS novices with no comparison group (for example, Tutoring Protocols 0.44 to 0.83). The outcome is prompt quality, not content learning. In a trial of brief instruction, [gains were selective](../claims/component-level-selective-gains.md) [~M]: components students already supplied gained least. Teach what learners do not already do. [Learning-oriented prompting gains scaled with the designed ICAP engagement level](../claims/prompting-gains-scale-icap-engagement.md) [+M] in a randomized trial (n=431), including a six-week delayed post-test. This favours active practice in the instruction over a reminder. The higher-engagement conditions did not clearly differ from one another at the immediate test. Prompt engineering is [widely framed in a review of the higher education literature as a teachable skill](../claims/prompt-engineering-learnable-skill-review.md) [+M], which is a framing, not a test.
- For **what a structured prompt buys in output**, a review cites one case study in which [CRISPE-framework prompts could elicit more complete and in-depth ChatGPT answers than free-style prompts](../claims/crispe-prompts-beat-freestyle.md) [+W]. This concerns the AI's answer, not the learner's learning. Students in one physics study [ranked feedback from an engineered structured prompt as most useful and feedback from their own prompts as least useful](../claims/students-prefer-structured-prompt-feedback.md) [+W]. That is a ranking of perceived usefulness, not a learning outcome.
- For **consolidation and metacognition**, P-A.I.R. survey themes included [conceptual clarification and metacognitive prompt-crafting](../claims/pair-qualitative-benefit-themes.md) [+M]; students described needing to understand the problem structure before crafting an effective prompt. In reflective journals, students moved from describing their AI use toward [predicting and challenging the GPT](../claims/gpt-metacognitive-regulation-growth.md) [+M]; one student is quoted, and no comparison group is described. These support asking for a written reflection. No claim in this wiki isolates the effect of the reflection step.

Do not convert survey means or preferences into learning effects, rank these claims by marker, or predict delayed retention from the number of iterations. A precise abstention names the missing comparison: for example, no claim here compares the full cycle with the same time spent on the same AI without evaluation and consolidation steps.

## Fitting the design to a situation

Ask for three facts when the brief omits them: **what the learner already knows about the content and about prompting**, **what the cycle is for** (understanding a concept, producing a product, learning to prompt), and **how much time and instructor presence there is across sessions**.

| If the brief says… | Then change… | Basis |
|---|---|---|
| Learners are `novice` in the content and cannot yet judge the output | Teach or review the content first; supply criteria and a modelled evaluation; keep early cycles short | [Active AI engagement depends on prior knowledge](../claims/active-ai-engagement-depends-on-prior-knowledge.md) [~M] |
| Learners are new to prompting (`skill`) | Spend the first session on prompt components, with scenario practice and explicit role and delimiter use, before the content task | [Prompt writing improved after a pedagogical prompting intervention, one group](../claims/pedagogical-prompting-intervention-improves-prompt-writing.md) [+W] |
| The goal is an open-ended explanation of a `concept` | Use a theory-guided multi-step prompt rather than open access to the tool | [Structured prompting improves open-ended AI learning](../claims/structured-prompting-improves-open-ended-ai-learning.md) [+M] |
| The goal is creative ideation or novelty | Allow an unstructured exploratory pass before the structured prompt, and judge novelty separately; the exploratory pass is an untested proposal | [Structured prompting raises clarity, lowers perceived novelty](../claims/prompting-raises-perspicuity-dependability-lowers-novelty.md) [~M] |
| The setting is `online-self-paced` with no instructor | Build the criteria, the question types and the reflection into the worksheet, and expect more variation in who tunes the AI well | [Qualitative shift required repeated learner interventions](../claims/genai-qualitative-shift-requires-meta-level-interventions.md) [-W] |
| The task is revising a product, such as an essay (`skill`) | Add a no-AI reread of the source or criteria between rounds, so revision is not only consulting the AI | [Revision loop centred on consulting ChatGPT](../claims/chatgpt-process-map-loop-metacognitive-disengagement.md) [~M] |
| The course runs many sessions and learners are expected to become independent | Fade the template and teacher criteria across sessions, checking self-written input when the scaffold comes off | [Structured interface raised self-written input only while in use](../claims/self-generated-prompt-input-marginal-learning-association.md) [~M] |
| One `classroom` lesson of about an hour, one tool | Run two passes through steps 1–4 and a written consolidation; skip the second pass rather than the evaluation | untested proposal |
| Learners work in pairs | One writes the prompt, the other leads the evaluation against the criteria, then swap; each writes their own consolidation note | untested proposal |
| The work is graded or high stakes | Grade the evaluation notes and an AI-free follow-up answer, not the final AI-assisted product alone | untested proposal |

## The evidence by question

Each question links a general claim whose page gathers the studies behind it in one table, a row per distinct study, with those that count against it. No effect is averaged.

- *Do learners do better when their AI use is structured (guided prompts, hints instead of answers, own ideas first) than when it is open?* [Across the reviewed corpus, explanation-first and solution-withholding designs, graduated hints, and test- and rubric-grounded assessment are consistently associated with more positive reported outcomes than unconstrained chat interfaces](../claims/genai-design-patterns-outcome-valence.md) [+M]
- *Does teaching people to prompt improve the prompts they write, and does active practice beat a reminder?* [Learning-oriented prompting gains scaled monotonically with the designed ICAP engagement level of the instruction](../claims/prompting-gains-scale-icap-engagement.md) [+M]
- *Does a better structured or more detailed prompt get a better answer from the AI?* [Higher-quality prompt engineering skills predict the quality of LLM output in goal-directed use of generative AI tools](../claims/prompt-engineering-skill-predicts-llm-output-quality.md) [+W]
- *Left to themselves, do students mostly paste in questions and take the first answer rather than refine and check?* [Student chatbot queries were overwhelmingly task-oriented initial inquiries, dominated by definition requests and pasted assignment questions rather than iterative critique](../claims/initial-inquiry-dominates-chatbot-question-types.md) [-W]
- *Do learners who prompt to understand, and question what comes back, learn more than those who prompt for answers?* [Prompting patterns were unrelated to task performance but understanding-driven prompters with high-quality prompts showed significantly greater learning gains](../claims/understanding-driven-prompting-predicts-learning.md) [~M]

## Elements and limits

[Prompts](../elements/prompts.md), [Structured Questioning](../elements/structured-questioning.md), [Self-Assessment](../elements/self-assessment.md), [Revision](../elements/revision.md) and [Reflection Activities](../elements/reflection-activities.md) are the phase elements. Related elements: [Iterative Learning](../elements/iterative-learning.md), [Socratic Questioning](../elements/socratic-questioning.md), [Question Formulation](../elements/question-formulation.md), [Writing Prompts](../elements/writing-prompts.md), [Generative Processing](../elements/generative-processing.md) and [Reflection](../elements/reflection.md). Principles the cycle draws on: [Scaffolding](../principles/scaffolding.md), [Technology should augment, not supplant, learning processes](../principles/technology-augments-not-supplants-processes.md), [Formative Assessment](../principles/formative-assessment.md), [Reflection](../principles/reflection.md) and [Prompted Self-Explanation](../principles/prompted-self-explanation.md).

This pattern is scoped to learner work with a generative AI inside a lesson or a short series. It is not a substitute for direct teaching of content the learner must be able to evaluate, and it does not cover AI tutors that lead the exchange. The policy supports observation and design reasoning. No claim in this wiki tests the whole cycle, the consolidate phase, any number of cycles per lesson, or the fading schedule. Each claim above comes from a specific setting (for example construction engineering, introductory physics, introductory programming, teacher education). Carrying it to another subject, age or tool is an untested proposal.

## Phases and elements
<!-- One line per phase: the element it uses. learning-design-spec resolves an element to the packs and components that realise it; a phase whose element the wiki lacks says so. -->
1. **Craft prompt** (elicit): [Prompts](../elements/prompts.md). Learner formulates a structured prompt specifying role, task, and constraints for the AI.
2. **Interrogate** (probe): [Structured Questioning](../elements/structured-questioning.md). Learner questions the AI's response to clarify, extend, or test it.
3. **Evaluate** (critique): [Self-Assessment](../elements/self-assessment.md). Learner judges the AI output against explicit criteria or frameworks.
4. **Refine** (revise): [Revision](../elements/revision.md). Learner rewrites the prompt or product in light of the evaluation and re-engages the AI.
5. **Consolidate** (generalize): [Reflection Activities](../elements/reflection-activities.md). Learner distills what the exchange taught about the content and about prompting into reusable knowledge for the next cycle.

## Further evidence, not yet read against this model

Claims that bear on this pattern and that the model above does not yet use. Each marker's direction is the writer's reading and its strength is capped by the claim's recorded evidence.
- [Iterative prompt refinement shifted a generative-AI tutor from tutorial-style explanation delivery toward dialogic Socratic support for K-12 beginners](../claims/prompt-refinement-shifts-genai-toward-socratic-support.md) [+M]
- [Coded prompt logs show different prompting strategies foreground different pedagogical themes, with technical prompts the largest strategy total (398 instances)](../claims/prompt-strategies-foreground-different-pedagogical-themes.md) [~M]
- [A multi-step three-prompt model with human control between steps generated more acceptable MCQ prototypes than a single direct prompt](../claims/multi-step-prompt-model-mcq-prototypes.md) [+M]
- [Students' written descriptions of their AI use mentioned guided step-by-step workflows, deliberate prompt constraints and skepticism about AI output more often at the end of the semester than at the start](../claims/ai-workflows-shifted-toward-guided-use.md) [+M]
- [Within this LMS-integrated design, personalised GPT use fell into four recurring cognitive partnership roles: conceptual tutor, co-designer, reflective mirror, and cognitive challenger](../claims/gpt-cognitive-partner-typology-four-roles.md) [~M]
- [Reflection data tentatively indicate chain groups described more deliberate human-AI collaboration strategies, but reflection prompts differed by condition](../claims/question-chain-reflection-collaboration-themes.md) [~W] — attached 2026-12-23 from Xiuyu Lin et al. (2026), which proposed "Implement question chains as an instructional package of specific, sequenced, and required questions to guide learners' GenAI interaction"; tests this page's relationship.

## Claims

- [In a survey of 72 mostly AI-active higher education practitioners, more reported always experimenting with prompts (71%) than always collecting feedback and iterating on AI outputs (50%)](../claims/uneven-design-practices-feedback-gap.md) [~W]
- [Most intervention students preferred exclusive ChatGPT use over the structured interface, citing habit and perceived lack of added value](../claims/students-preferred-chatgpt-over-structured-interface.md) [~W]

## Related Patterns
- [AI Tutoring](../patterns/ai-tutoring.md): the AI leads the exchange and adapts to the learner. Here the learner writes the prompts and judges the AI's output against criteria.
- [Self-Regulated Learning](../patterns/self-regulated-learning.md): a broader cycle of planning, monitoring and reflecting on any learning. This cycle is a narrower, tool-specific routine whose evaluate and consolidate steps rely on those skills.
- [Experiential Learning Cycle](../patterns/experiential-learning-cycle.md): a general act, reflect, generalize, apply loop. This pattern fixes the activity as prompting a generative AI and adds explicit evaluation criteria.
- [Structured Peer Review](../patterns/structured-peer-review.md): learners judge a peer's work against criteria. Here the work judged is an AI's output, and the learner also revises the request that produced it.

## Examples
- [5P reflection model: an iterative five-stage GenAI-aware reflection model](../designs/5p-reflection-model-genai-era.md)
- [AI-integrated module design combining lesson plans, videos, AI exercises, and curated readings](../designs/ai-integrated-module-design-four-components.md)
- [AI-as-learning-companion: leveraging LLM fallibility through a critique-refinement cycle to develop higher-order thinking](../designs/ai-learning-companion-critique-refinement-framework.md)
- [Demystify, use, and reflect: a structured LLM-intervention course design positioning LLMs as tools for supported learning](../designs/demystify-use-reflect-llm-intervention.md)
- [5-Stage Pedagogical Script for one-on-one AI co-creation sessions](../designs/five-stage-pedagogical-script-ai-co-creation.md)
- [Four-phase iterative cGPT co-creation process with SPAR reflective logging](../designs/four-phase-cgpt-co-creation-spar-pattern.md)
- [Four-week GAI-assisted instructional design training sequence progressing from optimizing plans to simulated classroom practice](../designs/gai-four-week-instructional-design-training.md)
- [Human-in-the-loop human–AI–human collaboration workflow for critical prompt engineering](../designs/human-in-the-loop-critical-collaboration-workflow.md)
- [Learning-by-teaching generative AI: students prompt, validate, and refine an AI-built simulation to learn physics](../designs/learning-by-teaching-generative-ai-simulation-building.md)
- [LLMPirate unit: LLM-driven IP piracy and obfuscation from an attacker's perspective](../designs/llmpirate-ip-piracy-teaching-unit.md)
- [Multi-agent generate–validate–revise framework with four specialized validator agents for math problem personalization](../designs/multi-agent-generate-validate-revise-personalization-framework.md)
- [Prompt Literacy Cycle: a five-stage recursive structure for daily prompting practice](../designs/prompt-literacy-cycle.md)
- [Prompt–Reflect–Refine cycle as a model for AI-mediated dialogic learning](../designs/prompt-reflect-refine-cycle.md)
- [Purpose-built no-code vibe-coding research platform for controlled experimentation](../designs/no-code-vibe-coding-research-platform.md)

## Key Sources
- Brender, J., El-Hamamsy, L., Uittenhove, K., Mondada, F., Bumbacher, E. (2025). Structured Prompts, Better Outcomes? Exploring the Effects of a Structured Interface with ChatGPT in a Graduate Robotics Course. [doi:10.1007/978-3-032-03870-8_7](https://doi.org/10.1007/978-3-032-03870-8_7)
- Jérôme Brender, Laila El-Hamamsy, Kim Uittenhove, Aitor Perez, Patrick Jermann, Francesco Mondada, and Engin Bumbacher. (2026). Reflective Dialogue or Prompt Refinement? Effects of Tutor Scaffolding on Students' Independent LLM Use for Programming. arXiv preprint. [doi:10.1007/978-3-032-29763-1_37](https://doi.org/10.1007/978-3-032-29763-1_37)
- Xiao, R., Ye, R., Hou, X., Wen, J., Kumar, H., Liut, M., & Stamper, J. (2026). Bridging GenAI policy and practice: Brief instruction improves learning-oriented prompting in an introductory programming course. [doi:10.48550/arXiv.2602.16033](https://doi.org/10.48550/arXiv.2602.16033)
- Xiaoyu Hou, Bo Xiao, Hexu Liu and Shane Mueller. (2026). The Role of Instructional Guidance in Generative AI-Assisted Learning: Empirical Evidence from Construction Engineering Education. https://arxiv.org/abs/2606.05509
- Xiaoyu Hou, Bo Xiao, Hexu Liu and Shane Mueller. (2026). The Role of Instructional Guidance in Generative AI-Assisted Learning: Empirical Evidence from Construction Engineering Education. https://arxiv.org/abs/2606.05509 [doi:10.48550/arxiv.2606.05509](https://doi.org/10.48550/arxiv.2606.05509)
- Amogh Sirnoorkar and N. Sanjay Rebello. (2026). Feedback That Clicks: Introductory Physics Students’ Valued Features in AI Feedback Generated From Self-Crafted and Engineered Prompts. Originally published 2025. [doi:10.1103/v3pj-8491](https://doi.org/10.1103/v3pj-8491)
- Daniel Lee and Edward Palmer. (2025). Prompt engineering in higher education: a systematic review to help inform curricula. International Journal of Educational Technology in Higher Education. https://doi.org/10.1186/s41239-025-00503-7
- Fan, Y., Tang, L., Le, H., Shen, K., Tan, S., Zhao, Y., Shen, Y., Li, X., & Gasevic, D. (2025). Beware of Metacognitive Laziness: Effects of Generative Artificial Intelligence on Learning Motivation, Processes, and Performance. British Journal of Educational Technology. https://doi.org/10.1111/bjet.13544
- Jason Zagami. (2026). Generative AI as a cognitive partner: personalised GPTs and differentiated learning in undergraduate teacher education. Education Tech Research Dev. https://doi.org/10.1007/s11423-026-10746-4
- Kenzhebayeva Z 2026
- Kenzhebayeva Z 2026 (2)
- Paul, B. (2026). P-A.I.R.: A Structured AI-Replication Framework for Active Learning in Introductory Physics. arXiv. [doi:10.48550/arXiv.2607.18587](https://doi.org/10.48550/arXiv.2607.18587)
- Ruiwei Xiao, Xinying Hou, Runlong Ye, Majeed Kazemitabaar, Nicholas Diana, Michael Liut and John Stamper. (2025). Improving Student-AI Interaction Through Pedagogical Prompting: An Example in Computer Science Education. arXiv preprint. [doi:10.48550/arXiv.2506.19107](https://doi.org/10.48550/arXiv.2506.19107)
- Rummel, N., Nachtigall, V., & Panadero, E. (2026). “With a Thermomix You Lose the Ability to Cook”: A Kitchen Machine Analogy for Applications of Generative AI in Education. https://arxiv.org/abs/2609.09856 [doi:10.48550/arxiv.2609.09856](https://doi.org/10.48550/arxiv.2609.09856)
- Saadet Korucu-Kış, Arif Bakla. (2026). Exploring pre-service EFL teachers’ perceptions, use cases and questioning practices of ChatGPT during practicum: a critical digital pedagogy perspective. Instructional Science. https://doi.org/10.1007/s11251-026-09783-6
