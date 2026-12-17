---
type: pattern
id: human-gated-ai-collaboration
title: "Human-Gated AI Collaboration"
description: "Sequence any AI-supported task so that criteria and the AI's allowed role are set first, learners produce their own effort before seeing AI output, the AI then generates only within its constrained role, humans critically evaluate every AI output against the criteria, and a human makes the final decision."
canonical: true
status: review
generated:
  by: claude/unspecified
  at: 2026-12-15
grain_size: lesson
---

# Human-Gated AI Collaboration

> **Pattern** · [All patterns](index.md)
> **Evidence** · 31 claims (17 for, 14 mixed) · 22 studies (10 causal, 3 qualitative, 3 design, 2 review, 2 associational, 2 theoretical), `q1`–`q4` · 5 of 22 report an effect size · 30 claims rest on one study

## Description and scope

A reusable policy for sequencing any AI-supported task inside one lesson so that people, not the tool, set the standard, supply the first effort and make the final call: **set criteria and the AI's allowed role → unaided effort first → constrained AI output → critique of that output against the criteria → human finalizes**. It applies the [Technology Augments, Not Supplants, Learning Processes](../principles/technology-augments-not-supplants-processes.md) principle, the [Productive Usage Guaranteed by Design](../principles/productive-usage-guaranteed-by-design.md) principle (the sequence and the AI's role limit are built into the activity rather than only requested) and [Distributed Cognition](../principles/distributed-cognition.md) (the AI carries some of the work, and the design says which part). It is not specific to a subject. It has been used for writing feedback, grading, creative ideation, peer feedback and journaling, and the same ordering could be applied to a teacher's lesson design or a leader's decision.

**No claim in this wiki tests the five-phase sequence as a whole, and none tests setting criteria and the AI role first as a component.** The evidence below bears on parts: unaided effort before AI, a limited AI role, written justification when accepting suggestions, verification routines and human oversight. Treat the sequence as a design proposal built from those parts. Use it to make learner thinking and AI contribution separately observable, not to certify learning because the final product is good. Where the product looks better with AI than without, the observations below show that independent performance can differ from supported performance.

Two illustrations of settings: a calibrated hybrid feedback model for EAP writing instruction, in which instructor and ChatGPT-3.5 judgments of student essays were compared across three calibration stages, and a mixed-quality LLM suggestion set with four deliberate AI flaw types, used to see whether learners accepted flawed suggestions.

## Inputs: establish the design brief

| Field | Record or elicit |
|---|---|
| Learner and starting observation | What learners can produce on this task alone: a short unaided draft, decision or defence is the cheapest observation. Prior instruction on the topic and on the AI tool, and what they currently do with AI. Preserve unknowns rather than labelling learners `novice` or "over-reliant". |
| Context and activities | Setting (`classroom`, `online-instructor-led`, `online-self-paced`, `workplace`), which tool and version, how access is gated (the tool opens only after a draft is submitted, or by instruction), minutes per phase, what is logged, and who owns the product of record. |
| Learner-valued goal | Ask what learners want from using AI here and why. Record conflicts with the designer's aim; a learner may want a finished product while the designer wants practice at producing it. |
| Designer objective | What the task is for: a `concept` understood, a `skill` practised, a `procedure` carried out, a better product, or a human decision made faster. Better product and better independent performance are different targets with different instruments. |
| Outcome | The observation that will show it: a supported product, an independent no-AI task at a later point, a log of what was accepted and rejected, a rubric on the criteria, and the horizon (`immediate` or `delayed`). |

A request to "add AI to the lesson" does not specify these inputs. Ask for them before prescribing the AI's role, phase lengths or an expected gain. Check that the task has criteria that can be written down, since the critique phase has nothing to judge against otherwise.

## Sequence and conditional policy

1. **Set criteria and AI role (frame).** *Element: none in the wiki yet.* Write the quality criteria for the product or decision and state what the AI may produce (for example questions, error flags, a score on named criteria) and what it may not (for example the full draft, the final answer). Record who sets them. Learners can take part: in one course, groups wrote rules for the instructor's own AI use, and the instructor judged the resulting framework more usable than institutional guidance [student-authored rules](../claims/student-authored-instructor-ai-rules-accountability.md) [+W]. That was practitioner judgment with no learning-outcome claim. One conceptual paper lists human oversight authority, limitation to bounded verification, and transparency and attribution among five boundary conditions that must all hold at the intermediate feedback level [five boundary principles](../claims/five-boundary-principles-intermediate-ai-feedback.md) [+W]. That is a theoretical argument, not a tested design.
2. **Unaided effort first (prime).** *Element: none in the wiki yet.* Before any AI output appears, learners (or instructors) draft, decide or defend, and the result is saved. Where feasible keep it as a written artefact so it can be compared with the later product. Untested proposal for dose: a block of about 5–10 minutes in a lesson-grain task, long enough for a draft that can be improved, not a polished product.
3. **Constrained AI output (draft).** *Element: none in the wiki yet.* The AI works only inside its assigned role. Prompts or interface should steer learners toward improving their own ideas, not requesting solutions. Untested proposal: a single AI cycle per lesson at first, with every prompt and output logged.
4. **Critique the AI output (evaluate).** *Element: none in the wiki yet.* For each AI output the learner or instructor judges it against the criteria and records accept, revise, regenerate or reject, with a written reason for what is accepted. Untested proposal: allow at least as long for this phase as for the AI cycle.
5. **Human finalizes (decide).** *Element: [Model Revision](../elements/model-revision.md).* The human makes the final revision or decision, compares it with the unaided version from step 2, and owns the product of record. Where understanding is the aim, follow with a task done alone, with no AI, at the stated horizon.

**Early to late sessions.** Early on, the instructor fixes the criteria and the AI role, access opens only after the unaided artefact is submitted, and critique uses a checklist and written justification. Later, learners propose roles and criteria and justification is required only for contested items. This is a fading proposal in the spirit of [Scaffolding and Fading](../principles/scaffolding-and-fading.md) and is untested. Do not fade the AI constraint without an independent no-AI observation showing learners keep their own performance.

| Observation | Discriminating probe | Proposed action, with its uncertainty |
|---|---|---|
| Unaided drafts are blank or one line | Ask a few learners privately what they took the task to require; check whether the needed concept or format was taught. | If the task is unclear, revise it; if the content is missing, give an explanation or example first. Making the AI's role larger may remove the thinking the phase is meant to protect, so this is a proposal, not a tested branch. |
| Learners ask the AI to produce the answer | Read the prompt log and compare requests for solutions with requests to improve their own ideas. | Restate the allowed role and give prompt starters tied to it. In one study the general-AI group most often dictated that ChatGPT directly generate solutions, while the regulated-AI group more frequently collaborated to improve their own ideas [prompt-type differences](../claims/prompt-type-differences-general-vs-regulated.md) [+M]. |
| Learners accept most AI suggestions unchanged | Compare the final product with the step 2 artefact; ask for a one-line reason per accepted item. | Require written justification for acceptance; see the evidence below. Which items were flawed matters, so check whether the AI output contained flaws at all. |
| AI output sounds fluent but conflicts with the criteria or sources | Check claims and citations against course materials or sources; compare AI scores with an instructor's on a sample. | Reject or regenerate within the allowed role and add a verification step. AI scoring may be good on surface issues and weaker on structure and context; see the EAP comparison below. Calibrate on a sample before trusting it. |
| Supported product is strong, independent no-AI task is weak | Give a short task alone and compare it with the supported work. | Tighten the AI role or lengthen the unaided phase. Do not read the supported product as evidence of learning. |
| Learners finalize by pasting AI text with light edits | Look at what the model-revision step changed and who wrote the wording. | Require the human's own revision from the step 2 artefact, with AI text used as a comparison. This is an untested proposal. |

## Choosing configurations from evidence

- For **doing the thinking first**, [the regulated "think first, ChatGPT later" group](../claims/regulated-ai-outperforms-independent-originality.md) [+M] produced more original solutions than both other groups on an unassisted product invention task, though it showed no assisted-task advantage over the human-only group. The study randomly assigned university students. The regimen is described as think-first, and its other components are not listed in the claim text, so it does not isolate unaided effort before AI from other parts of the regulated condition. By contrast, [free ChatGPT use](../claims/chatgpt-free-use-originality-gains-vanish-unassisted.md) [~M] raised originality on the assisted task, but that group did not differ from the human-only group after the intervention. It shows what unregulated use gives up, not that the regulated sequence is better for every outcome.
- For **how the AI is used**, [collaborative prompt use](../claims/collaborative-prompts-mediate-independent-originality.md) [+M] is reported to have mediated the regulated group's later advantage in independent originality. This links how learners interacted with the AI to the later unassisted result, but no mediation effect size is printed in the available text. It supports defining the AI's role as improving the learner's ideas.
- For **bounding the AI's role**, in a class-clustered quasi-experiment, [open collaboration gave the highest supported writing quality while bounded support gave the highest independent no-AI Week 8 performance](../claims/genai-supported-performance-independent-divergence.md) [~M]. The report says [bounded support outperformed open collaboration on all four Week 8 independent outcomes](../claims/bounded-beats-open-week8-independent-outcomes.md) [~M], with student-level effect sizes of g = 0.83 to 1.21, but exact wild-cluster p values sat at the 0.050–0.063 boundary. In an exploratory associative analysis among AI-exposed students, [open collaboration predicted higher offloading, which was associated with lower independent higher-order thinking](../claims/offloading-mediation-lower-independent-hot.md) [~M]. Expect a tradeoff between supported polish and independent performance, and measure both.
- For **critique before acceptance**, [requiring written justification](../claims/written-justification-reduces-flawed-suggestion-acceptance.md) [+M] lowered acceptance of flawed AI writing suggestions (65% to 41%) without lowering acceptance of sound ones (81% vs. 86%). This was a randomized in-class activity in an upper-division data science course. It supports the evaluate phase in that setting; it was not studied in other populations.
- For **verification and authorship**, one study's [experimental-group reflections](../claims/verification-routines-ethical-self-regulation.md) [+W] describe students cross-checking AI claims with outside sources, keeping only what could be verified, and planning to draft independently before using AI. [A related thematic finding](../claims/ai-scaffold-authorship-retained-theme1.md) [+M] has these students framing AI as a scaffold for their own composing rather than a substitute for authorship. Both come from analysis of student reflections, so they describe reported practice, not measured behaviour.
- For **structured workflows in an EFL writing course**, [a structured AI-supported writing workflow](../claims/structured-ai-workflow-writing-gains-efl.md) [+M] gave a large posttest writing advantage (Hedges' g = 2.09) over traditional instruction in a quasi-experiment with 53 Saudi EFL undergraduates in intact classes. In the same study, [students rated their own digital critical thinking much higher](../claims/structured-ai-workflow-dcts-gains-efl.md) [+M] (self-rated, g = 3.41). The comparison is with traditional instruction rather than with unstructured AI use, so it does not isolate any one phase of this pattern.
- For **restricting the AI to questions**, in a field study of actors journaling, [AI-generated questions instead of draft text](../claims/generative-refusal-reduces-cognitive-burden-journaling.md) [+M] reduced cognitive burden in a randomized crossover comparison with unassisted freewriting. [Participants also reported](../claims/questioning-habits-internalized-after-ai-removal.md) [+M] recalling the AI's questioning style or generating similar questions after the tool was removed (mean 4.87 on a 7-point scale, descriptive). This is a journaling setting with actors, not shown for other tasks or learners.
- For **what the human must check**, a comparison of ChatGPT-3.5 and an instructor on 30 first-year EAP students' essays reported [close alignment with human scoring on surface-level issues and weaker handling of rhetorical structure and contextual nuance](../claims/chatgpt-feedback-aligns-with-human-scoring-but-weak-on-rhetorical-structure.md) [~M]. This supports a human check, especially on structure and context, but the study was associational.
- For **gates that check effort**, [a deterministic reflection gate](../claims/reflection-gate-distinguishes-low-effort-defenses.md) [+M] separated filler answers from substantive defences during functional validation, coaching the former rather than unlocking. No student-participant data were collected, so this shows the gate can be built, not that it changes learning.
- For **the order learners already use**, in one randomized study [all AI-group students used AI, and most drafted feedback with the provided prompt and then modified the output](../claims/ai-group-usage-prompt-then-modify-pattern.md) [~M]. This is AI-first, the reverse of step 2, and the claim reports no comparison of the two orders. Likewise [AI most often serves as an assistant or draft generator](../claims/ai-mostly-assistant-draft-generator-not-co-designer.md) [~M] in a review of teacher-AI design studies (33.3% against 13.3% co-designer or partner). Use it as context for common practice, not as support for either order.
- For **teachers treating output as provisional**, [teachers described AI as a starting point whose outputs they adapted rather than adopted](../claims/ai-provisional-thinking-partner-iterative-design.md) [+M] in qualitative lesson-design reflections. In an industry-reported evaluation, [human oversight in co-pilot mode](../claims/agent-laboratory-copilot-quality-gain.md) [+W] raised output quality ratings (3.8/10 to 4.38/10). Both are weak support for the human-final step. [A pretest–posttest study of a role design](../claims/role-design-enhances-collaborative-knowledge-construction-quality.md) [~W] reports higher collaboration quality after it among 58 graduate students, with no comparison group, so the change cannot be attributed to the roles.

Do not rank these by effect labels or carry an originality or writing effect to other outcomes. A precise abstention names the missing comparison: for example, no claim in this wiki compares the same task with and without the unaided-first step while holding the AI's role fixed.

## Fitting the design to a situation

Ask for three facts when the brief omits them: **what the task and its quality criteria are**, **what the AI is allowed to produce (and who enforces that)**, and **what independent observation will show learning without the AI**.

| If the brief says… | Then change… | Basis |
|---|---|---|
| `novice` learners with little to bring to the task | Give a short explanation or example before the unaided step, and keep the AI role narrow (questions or error flags, not drafts). | untested proposal |
| `advanced` learners who already use AI heavily | Keep the unaided step and let learners propose the AI role and criteria; require justification only on accepted suggestions. | [Written justification reduces flawed suggestion acceptance](../claims/written-justification-reduces-flawed-suggestion-acceptance.md) [+M] |
| The goal is a `skill` (writing, ideation) that must be performed without AI later | Use a bounded AI role, put unaided drafting first, and schedule an independent no-AI task. | [Bounded AI support outperformed open collaboration on Week 8 independent outcomes](../claims/bounded-beats-open-week8-independent-outcomes.md) [~M] |
| The goal is a better product now, and later independence does not matter | Open collaboration may serve; the unaided step still makes comparison possible. Say plainly that the aim is the supported product. | [Open collaboration gave the highest supported quality](../claims/genai-supported-performance-independent-divergence.md) [~M] |
| The `concept` or `procedure` is being learned for the first time | Keep the AI to explanations after the learner's own attempt; do not let it complete the procedure. | untested proposal |
| `online-self-paced` with no instructor present | Build the gate into the tool: the AI opens after a saved draft, and a reflection check coaches thin answers. | [Reflection gate distinguishes low-effort defenses](../claims/reflection-gate-distinguishes-low-effort-defenses.md) [+M] |
| `classroom` or `online-instructor-led`, with writing feedback | Use AI for surface issues; keep instructor judgment on structure and context. | [ChatGPT feedback aligns with human scoring but is weak on rhetorical structure](../claims/chatgpt-feedback-aligns-with-human-scoring-but-weak-on-rhetorical-structure.md) [~M] |
| The learners' task is reflective writing or journaling | Restrict the AI to asking questions, not drafting text. | [AI-generated questions reduce cognitive burden in journaling](../claims/generative-refusal-reduces-cognitive-burden-journaling.md) [+M] |
| `workplace` or teacher use where an instructor or manager signs off | Treat AI output as a provisional starting point, keep the named human as owner of the final decision, and log what was changed. | [Teachers treated AI as a provisional thinking partner](../claims/ai-provisional-thinking-partner-iterative-design.md) [+M] |
| High-stakes grading or decisions | Calibrate the AI against human judgments on a sample first, then let the human decide each case. | untested proposal |

## Elements and limits

Phase element: [Model Revision](../elements/model-revision.md). The other four phases have no element page in the wiki yet. Related tool pages in the wiki include [an MTSS plan generator whose recommendations educators can review and edit](../elements/ai-mtss-plan-generator-reviewable-recommendations.md) and [AI-generated, faculty-validated revision podcasts](../elements/ears-for-examinations-ai-podcast-intervention.md). Both involve a human review step on AI output; this page does not claim either one follows the full sequence. Principles the pattern draws on: [Technology Augments, Not Supplants, Learning Processes](../principles/technology-augments-not-supplants-processes.md), [Productive Usage Guaranteed by Design](../principles/productive-usage-guaranteed-by-design.md), [Scaffolding and Fading](../principles/scaffolding-and-fading.md), [Distributed Cognition](../principles/distributed-cognition.md) and [Assessment for Learning](../principles/assessment-for-learning.md).

This pattern is scoped to a single AI-supported task inside a lesson. It does not set course-wide AI policy, and it does not replace instruction in the content itself. Several of the strongest supports rest on one study each and on writing or creativity tasks. No claim in this wiki tests the order effect of unaided effort first, the dose of each phase or the fading schedule; the phase doses and the fading schedule above are untested proposals. No claim in this wiki tests the complete sequence against unstructured AI use.

## Phases and elements
<!-- One line per phase: the element it uses. learning-design-spec resolves an element to the packs and components that realise it; a phase whose element the wiki lacks says so. -->
1. **Set criteria and AI role** (frame): an element the wiki does not have yet (ai-role-contract). Define the quality criteria and specify exactly what the AI may and may not produce.
2. **Unaided effort first** (prime): an element the wiki does not have yet (pre-ai-effort). Learners (or instructors) draft, decide, or defend before any AI output appears.
3. **Constrained AI output** (draft): an element the wiki does not have yet (constrained-ai-generation). The AI produces suggestions, scores, or feedback only within its assigned role.
4. **Critique the AI output** (evaluate): an element the wiki does not have yet (ai-output-critique). Judge each AI output against the criteria, rejecting, regenerating, or revising it.
5. **Human finalizes** (decide): [Model Revision](../elements/model-revision.md). The human makes the final revision or decision and owns the product of record.

## Further evidence, not yet read against this model

Claims that bear on this pattern and that the model above does not yet use. Each marker's direction is the writer's reading and its strength is capped by the claim's recorded evidence.
- [Random assignment to AI access produces a strong first stage: about 70 percent of treated students use AI, most often to explain concepts](../claims/genai-first-stage-usage-patterns.md) [~M]
- [Within this LMS-integrated design, personalised GPT use fell into four recurring cognitive partnership roles: conceptual tutor, co-designer, reflective mirror, and cognitive challenger](../claims/gpt-cognitive-partner-typology-four-roles.md) [~M]
- [Cluster analysis of student-AI dialogue identifies three distinct collaboration profiles: Delegated Reasoning, Concerted Interpretation, and Delegated Elaboration](../claims/three-human-ai-cps-profiles-dr-ci-de.md) [~M]
- [Human–GenAI collaborative interactions show promise for supporting metacognition and sociometacognition, based on an exploratory expert case study](../claims/genai-collaboration-supports-metacognition-feasibility.md) [+W]
- [College students envisioned over 100 AI usages in project-based learning serving six purposes, from automating tedious tasks to guiding learning](../claims/envisioned-ai-usage-six-purposes-pbl.md) [~M]
- [Transitions among higher-order collaborative behaviors were observed from pre-test to post-test after role design in human-GAI collaboration, among 58 students in 16 teams with no comparison group](../claims/role-design-facilitates-higher-order-behavior-transitions.md) [~M]
- [University students who created digital stories with generative-AI help rated their own collaborative problem-solving skills higher than students who created digital stories with traditional digital tools](../claims/gai-assisted-dst-improves-cps-skills.md) [~M]
- [All AI-generated case drafts required expert correction, with a mean of 1.65 medical errors and 2.43 logical inconsistencies per case](../claims/genai-cbl-hallucination-audit.md) [+W] — attached 2026-12-17 from Waseem J et al. (2026), which proposed "Human-in-the-loop expert verification is required when GenAI generates clinical teaching cases".

## Related Patterns
- [AI Tutoring](../patterns/ai-tutoring.md): the AI is the main source of instruction in a dialogue; here the AI is a bounded contributor and the human holds criteria and the final decision.
- [Formative Assessment](../patterns/formative-assessment.md): a general policy for observing learner understanding and responding; this pattern can supply the unaided artefact it needs, but it also governs AI use for feedback or scoring.
- [Collaborative Learning](../patterns/collaborative-learning.md): the partner is another learner with their own reasoning; here the partner is a tool whose output must be critiqued against criteria.
- [Cognitive Apprenticeship](../patterns/cognitive-apprenticeship.md): an expert models, coaches and fades support; here the fading concerns the AI's role and the human gating, and the proposal for it is untested.

## Examples
- [AI-integrated educational platform for a university 3D modeling course](../designs/astana-ai-integrated-learning-platform.md)
- [Developmental-Critical Model for AI-Mediated SSH Pedagogy with Six Checkpoints](../designs/developmental-critical-model-ai-ssh.md)
- [The diagnostic-review mechanism: AI issue-level diagnosis passing through student interpretation, revision, teacher review, and reflection](../designs/diagnostic-review-mechanism-ai-formative-assessment.md)
- [Five-element GCI activity pattern: human reasoning first, strategic AI consultation, critical evaluation, artifact creation, metacognitive reflection](../designs/gci-five-element-activity-pattern.md)
- [Generative Collective Intelligence (GCI) framework: AI as a cognitive bridge within collective human reasoning](../designs/gci-framework-collective-pedagogy.md)
- [Human-AI collaborative grading workflow: metric co-design, benchmark-driven regrading, and instructor-centered feedback](../designs/human-ai-collaborative-grading-workflow.md)
- [Next Level Teaching Blueprint (NLTB): three-stage constraint-first design for Strategic Dialogue](../designs/nltb-three-stage-blueprint.md)
- [Report Assessment & Feedback (RAF) procedure with human-in-the-loop approval of all feedback reports](../designs/raf-procedure-human-in-the-loop.md)
- [Shard elevator ride smartphone acceleration dataset with AIRIS-structured student guide](../designs/shard-elevator-acceleration-ai-task.md)
- [Three-principle framework for ethical GenAI integration in writing assessment: transparency, human mediation, reflective practice](../designs/three-principle-framework-genai-writing-assessment.md)
- [Generative AI as a cognitive and instructional partner in teacher professional learning](../designs/ai-cognitive-partner-teacher-pd.md)
- [AI-EDL: a cyclical, theory-grounded framework modeling learning as an iterative feedback loop with Student, AI Agent, and Teacher roles](../designs/ai-edl-framework.md)
- [Calibrated hybrid feedback model for EAP writing instruction](../designs/calibrated-hybrid-feedback-model-eap.md)
- [Card-based design-time GenUI paradigm for educational content](../designs/card-based-design-time-genui-paradigm.md)
- [CoTAL: a three-phase framework unifying Evidence-Centered Design, human-in-the-loop prompt engineering, chain-of-thought prompting, and active learning for formative assessment scoring](../designs/cotal-framework.md)
- [CrewScaler: an end-to-end five-stage AI-accelerated upskilling pipeline](../designs/crewscaler-five-stage-ai-upskilling-pipeline.md)
- [Domain-grounded mediation framework for LLM-assisted VR instruction](../designs/domain-grounded-mediation-llm-vr-instruction.md)
- [Engage-to-Unlock: engagement-based access as a productive-friction mechanism for GenAI](../designs/engage-to-unlock-productive-friction-mechanism.md)
- [A five-step generative-AI-assisted procedure for creating isomorphic problem banks using GPT-3, Inkscape and Wolfram Alpha](../designs/gpt3-assisted-isomorphic-problem-bank-procedure.md)
- [Human-in-the-loop human–AI–human collaboration workflow for critical prompt engineering](../designs/human-in-the-loop-critical-collaboration-workflow.md)
- [LLM-backed Chrome extension surfacing AI feedback drafts within Gradescope](../designs/llm-chrome-extension-gradescope-feedback-drafts.md)
- [LLM-assisted partial-credit grading and feedback workflow with grading confidence index](../designs/llm-partial-credit-grading-confidence-workflow.md)
- [Two-stage planning-then-execution workflow with objective specifications and world-model constraints](../designs/planning-execution-separation-hitl-workflow.md)
- [PrairieLearn-integrated AI grading tool for handwritten mathematics with single-call transcription and rubric evaluation](../designs/prairielearn-vision-llm-handwritten-math-grader.md)
- [Two-stage data comic creation pattern separating human-led narrative design from human–AI co-creation of visual elements](../designs/two-stage-human-narrative-genai-comic-creation.md)

## Key Sources
- Sora Kang. (2026). Stop Writing for Me: Generative Refusal in AI Tools for Thought. In Proceedings of CHI 2026 Workshop on Tools for Thought. https://arxiv.org/abs/2607.24751 [doi:10.48550/arxiv.2607.24751](https://doi.org/10.48550/arxiv.2607.24751)
- Wong, S. S. H., & Qiu, S. X. (2026). Think First, ChatGPT Later: Guiding Human–AI Collaboration for Learning Gains in Independent Human Creativity. Educational Psychology Review. https://doi.org/10.1007/s10648-026-10118-7
- Yan Tao, Jennifer Meyer & René F. Kizilcec. (2026). Think Before You Accept: Can Written Justification Reduce Uncritical Uptake of AI Writing Suggestions? Preprint. Under review. [doi:10.48550/arXiv.2609.23936](https://doi.org/10.48550/arXiv.2609.23936)
- Zachary R. Noel, Heewoo Lee, Christina H. Sherrill, Ian B. Hollis and Jacqueline E. McLaughlin. (2025). AI-ding peer feedback: a randomized study of self-generated vs. ai-assisted peer feedback. BMC Medical Education. https://doi.org/10.1186/s12909-025-08225-0
- Chen X 2026
- Cheng, N., Liu, H., Xu, X., Zhao, W., Qiao, L., & Zhang, G. (2026). Enhancing Human-Generative Artificial Intelligence Online Collaboration Outcomes: The Pivotal Function of Symbiotic Role Design. The International Review of Research in Open and Distributed Learning, 27(2), 46–66. https://doi.org/10.19173/irrodl.v27i2.9189
- Halani, A. (2026). Designing for Reach: Seven Levers and the Student Alone with AI. Tang Institute at Phillips Academy. https://doi.org/10.35542/osf.io/t4cd2_v1
- Hochberg N and Waitzman R (2026). From information providers to learning designers: heutagogical teaching practices in AI-enhanced education. Front. Educ. 11:1905833. https://doi.org/10.3389/feduc.2026.1905833
- Ran Bi, Shiyao Wei, Yuanyiyi Zhou. (2026). Prober.ai: Gated Inquiry-Based Feedback via LLM-Constrained Personas for Argumentative Writing Development. https://arxiv.org/abs/2605.05598 [doi:10.48550/arxiv.2605.05598](https://doi.org/10.48550/arxiv.2605.05598)
- Reza Farzi. (2026). Human–AI Collaboration in Academic Writing Instruction: Calibrated Feedback Model for EAP. OLBI Journal. https://doi.org/10.18192/olbij.v15i1.7773
- Zongran Wang, Liu Mingzhuo & A.Y.M. Atiquil Islam. (2026). Reimagining teacher-AI co-design in learning task design: trends and perspectives. HUMANITIES AND SOCIAL SCIENCES COMMUNICATIONS. https://doi.org/10.1057/s41599-026-06981-y
- Alshehri OAO, Lamouchi A, Abdellatif MS, Al-Dosari MNA, Mekheimer M and Nemt-allah MA (2026). From tool to scaffold: structured human–AI collaboration and its effects on academic writing and digital critical thinking among Saudi EFL learners. Front. Psychol. 17:1830103. https://doi.org/10.3389/fpsyg.2026.1830103
- Simon Baradziej. (2026). A systematic review of the roles of agentic AI in higher education. Social Sciences & Humanities Open. https://doi.org/10.1016/j.ssaho.2026.103418
- Venetsanos, D. T. (2026). A Tripartite Feedback Framework for AI-Assisted Assessment of Complex Reports in Higher Education. AI Educ. 2026, 2, 26. https://doi.org/10.3390/aieduc2030026
- Yusuf Pisan. (2026). Teaching Intro AI When the Tools Can Do the Homework: A Course Redesign and a Student Bill of Rights. https://arxiv.org/abs/2608.05175
