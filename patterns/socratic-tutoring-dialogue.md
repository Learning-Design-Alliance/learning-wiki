---
type: pattern
id: socratic-tutoring-dialogue
title: "Socratic Tutoring Dialogue"
description: "Run tutoring as a question-only dialogue: the tutor presents a problem, elicits the learner's own reasoning, responds to every error with probing questions and counterexamples rather than answers, fades hints as competence grows, and has the learner state and justify the final solution."
canonical: true
status: review
generated:
  by: claude/unspecified
  at: 2026-12-15
grain_size: lesson
---

# Socratic Tutoring Dialogue

> **Pattern** · [All patterns](index.md)
> **Evidence** · 37 claims (17 for, 19 mixed, 1 against) · 29 studies (16 causal, 6 design, 3 review, 2 associational, 2 qualitative), `q1`–`q3` · 4 of 29 report an effect size · 34 claims rest on one study

## Description and scope

A reusable policy for one tutoring session, human or AI, run as a question-only dialogue: **pose a problem and withhold the solution → elicit the learner's own reasoning → answer errors with probing questions and counterexamples → thin hints as competence shows → have the learner state and defend the final solution while the tutor verifies**. It applies the [Scaffolding and Fading](../principles/scaffolding-and-fading.md) principle to a conversational format. It is the opposite default to [Direct Instruction](../patterns/direct-instruction.md), where the tutor explains first, and it is a one-to-one cousin of [Socratic Seminar](../elements/socratic-seminar.md). The designs in the wiki that use it are mostly AI tutors. Two examples are a custom Socratic physics tutor built as a Gemini Gem and a NotebookLM-based tutor for conceptual physics problems. Human tutors can follow the same sequence.

**No claim in this wiki tests the whole Socratic Tutoring Dialogue as a package, or withholding the answer as a component, against a comparison condition on learning.** The claims below bear on parts of it:
- whether a tutor can be configured to behave this way;
- what dialogues look like;
- how tutors and learners perceive it;
- which tutor moves go with better-rated dialogues.

The one reported learning comparison near this pattern, vicarious against interactive tutoring, is a caution (see Choosing configurations). Phase doses and the fading schedule below are **untested proposals**. Use the page to design observations of what learners reason, not to certify that a question-only dialogue taught them.

## Inputs: establish the design brief

| Field | Record or elicit |
|---|---|
| Learner and starting observation | What the learner can do with the problem before any hint: a first attempt or stated plan is the cheapest observation. Prior instruction, the vocabulary they use, and whether they have used a withholding tutor before. Preserve unknowns rather than labelling learners `novice` or `advanced`. |
| Context and activities | Who tutors (human, AI chatbot, human supervising an AI), `online-self-paced` or `classroom`, one-to-one or a small group, time available, the problem set, and any teacher-curated sources or notation rules the tutor must follow. For an AI tutor, record the model, the role instructions and the source material. |
| Learner-valued goal | Ask what learners want from the session and why. Some want the answer; record that conflict with the designer's objective instead of treating it as resistance. |
| Designer objective | What the dialogue is for: a `concept` to be reconstructed, a `procedure` to be practised, a misconception to be surfaced, or a reasoning habit. These need different problems and different checks. |
| Outcome | The observation that will show it: the learner's own stated and justified solution, a new problem solved alone without the tutor, a rubric for reasoning quality, and the horizon (`immediate` or `delayed`). |

A request to "make the tutor Socratic" does not specify these inputs. Ask for them before prescribing hint counts or a fading schedule. Check that the problem has a defensible solution the tutor can verify, and that the tutor, human or model, can state the correct answer reliably. A tutor that withholds answers it does not hold correctly teaches the wrong thing.

## Sequence and conditional policy

1. **Pose the problem** ([Problem Scenario](../elements/problem-scenario.md)). Present a problem the learner can start without new instruction, and say explicitly that the tutor will ask questions and not give the solution. Stating the rule up front may reduce frustration at withheld answers; this is an untested proposal. Record the problem and what the learner knew at the start.
2. **Elicit reasoning** ([Socratic Questioning](../elements/socratic-questioning.md)). Before any instruction, ask the learner what they think and why: what they would try first, what they notice, what quantity or idea they would use. Ask one question per turn and wait for a reply. Where the learner offers only an answer, ask for the reason behind it. Record the learner's own words, because later probes depend on them.
3. **Probe errors** ([Misconception Probes](../elements/misconception-probes.md)). Answer a mistake with a targeted question or a counterexample built from the learner's own statement, not a correction. Ask them to test their claim against a case where it should fail. Keep a bottom-out rule for stuck learners: as an anchor, one transcript analysis informed a tactic of giving the full answer after three unsuccessful elicitation attempts. The number is a starting point to adapt, not a tested dose here.
4. **Fade support** ([Fading](../elements/fading.md)). Early in a session, or with a new topic, use narrower, more specific hints. As the learner's replies show the idea in use, make hints less frequent and more general, moving from a pointed question to an open one and then to silence or "what next?". Across sessions, start later problems with the first question open, where the previous session ended with open questions. Each step is an untested proposal; use the learner's last responses, not elapsed turns, as the trigger. The tutor should still guide and not execute steps on the learner's behalf.
5. **Learner articulates the solution** ([Justification & Argumentation](../elements/justification-argumentation.md)). The learner states the final answer and the reasons for each step in their own words. The tutor verifies and asks "how do you know?" or offers a case that would break the argument, and does not restate the solution. Follow with a new problem answered alone where understanding is the aim.

| Observation | Discriminating probe | Proposed action, with its uncertainty |
|---|---|---|
| Learner repeatedly asks "what do I do next?" | Ask what they have tried and what they think the problem is asking; check whether the first question was too open for their starting point. | Reflect the question back with a narrower prompt, then a bottom-out hint after several attempts. [Next-step requests](../claims/meta-procedural-requests-socratic-ai-tutor.md) [~M] were the second-largest discourse category in one tutor's logs despite its not-directing design, so expect them; their cause (stuck, impatient, testing the tutor) is not established. |
| Replies are one word or a bare answer | Ask for the reason, or for a prediction before a calculation. | Add a standing "why?" turn. Short replies may mean unclear questions, missing prior knowledge or reluctance to type; check which before lengthening the dialogue. |
| Same error survives several probes | Count the probes; ask the learner to restate the probe in their own words. | Change the kind of probe (counterexample, a simpler case) before repeating it, then give the answer after a set number of failed attempts. The three-attempt rule is one observed tactic, not a tested threshold. |
| Learner is frustrated or disengages when answers are withheld | Ask privately what they expected and whether the questions feel useful. | Say what the tutor will and will not do, make hints more adaptive and give a bottom-out option. Frustration in one group does not show that withholding fails, or that adaptive hinting fixes it; the cause is not established. |
| Tutor gives the full solution or adds more help than asked | Read the transcript for the turn where the solution appeared. | Tighten the role instructions and check for drift; for an AI tutor, supply the scope of what the learner asked. This is a design check, not a guarantee. |
| Learner reaches the answer but cannot justify it | Ask for the reason for a step with the answer hidden; give a variant problem alone. | Treat the dialogue as showing the tutor's guidance, not the learner's understanding. Add justification turns and an individual check. |
| Tutor states something wrong | Check tutor statements against the source or answer key. | Ground the tutor in verified material and review transcripts. Wrong statements from an ungrounded model were reported in one setting; the rate elsewhere is unknown. |
| Hints never thin out | Compare hint count and specificity across the last problems. | Make the fading rule explicit in the instructions; a tutor left to its own optimisation or defaults may not fade. |

## Choosing configurations from evidence

- For making a tutor withhold, [role engineering of a Gemini Gem](../claims/role-engineered-gem-socratic-vs-standard-gemini.md) [+W] is the authors' qualitative comparison of dialogues on the same physics problems. The standard Gemini model "provides the complete solution directly" while the customised Gem engaged in dialogue. The dialogues were author-generated illustrations repeated for consistency. A [NotebookLM tutor](../claims/notebooklm-socratic-tutor-facilitates-dialogue.md) [+M] configured with a Training Manual and teacher-curated sources is reported to facilitate Socratic dialogue on conceptual physics problems, in test dialogues in which the author played the student; it is not a formal student study. A [confidentiality protocol](../claims/training-manual-confidentiality-protocol-adherence.md) [+M] in the manual kept the tutor from revealing its instructions when prompted in testing. A [fine-tuned model](../claims/fine-tuned-llm-socratic-responses-vs-gpt35.md) [+M] responded Socratically where GPT-3.5 stated solutions, in an initial evaluation of fifty real student questions. These show that the behaviour can be configured; none measures learning.
- For which moves go with better dialogues, [successful dialogs](../claims/successful-dialogs-fewer-stepwise-more-exploratory.md) [+M] used fewer step-by-step instructions and more exploratory questions than weaker dialogs within a high-performing group of prompt methods. [Sustained scaffolding](../claims/sustained-scaffolding-differentiates-method-performance.md) [+M], meaning continuing to guide rather than execute on the student's behalf, differentiated high- from low-performing methods across dialog turns. These are comparisons of tutoring dialogs from one prompt-optimisation study; they support asking and guiding over telling, not a particular hint count.
- For human tutors, [Tutor CoPilot](../claims/tutor-copilot-shifts-tutors-toward-understanding-fostering-strategies.md) [+S] reports that tutors with access prompted students to explain about 10% more, and used generic encouragement less, than control tutors, as classified from chat messages. Less answer-giving appeared only in secondary analyses. The outcome is tutor strategy use, not learner results. Interviewed tutors found the tool helpful but sometimes [too advanced for the grade level](../claims/tutors-perceive-tutor-copilot-helpful-but-grade-level-issues.md) [~W], which is a reason to check that probes fit the learner.
- For reception, one study interviewed five [supervising tutors](../claims/tutors-praise-learnlm-socratic-dialogue.md) [+W], all of whom raised LearnLM's consistent Socratic dialogue as the most prominent theme; three reported professional growth. [Students](../claims/socratic-tutor-perceived-critical-reflective-thinking.md) [+W] using a Socratic AI tutor perceived significantly greater support for critical and reflective thinking than those using an uninstructed chatbot; this is a perception item. Reception is mixed: [withholding answers](../claims/socratic-tutor-motivation-frustration-reception.md) [~M] frustrated some pre-service teachers, while an updated tutor with adaptive scaffolding was received overwhelmingly positively by about 95 in-service teachers in a brief webinar.
- For what learners do, [question specificity](../claims/question-specificity-rises-over-socratic-ai-dialogue.md) [~W] rose from about 10–15% of students asking a specific question on the first turn to about 58% by the fourth (for the final turn the article gives both 100% and 75%), an association in transcripts from one session; it does not show the tutor caused the shift. [Student discourse](../claims/ai-tutor-discourse-concentrates-top-categories.md) [+M] with a Socratic AI physics tutor was concentrated: the top 25 of 357 consolidated categories covered roughly half of student turns. That makes it practical to prepare probes for common moves.
- For support and cost, a [contingent tutor](../claims/contingent-tutor-delegation-held-delivery-rose.md) [~M] held delegation at the level of an answer-on-request assistant while delivering artifacts in 48.1% of sessions against 23.7% for the assistant and 9.2% for the question-only tutor. This is a programming-tutor study; it shows that adaptive escalation and fading was not simply a question-only tutor, and it does not show better learning. [Without context](../claims/ai-ta-query-volume-and-message-length.md) [~M], Socratic guidance produced the highest query volume, and the article suggests more back-and-forth was needed to make progress. A chatbot gave [more scaffolds than asked](../claims/chatbot-over-helping-scaffold-precision.md) [~M] (precision .310), and supplying the classified question scope raised precision to .607.
- For error probing and grounding, [expert ratings of KITE](../claims/kite-feedback-high-expert-rubric-ratings.md) [~W] were positive on scaffolding, guidance, coherence and tone in 93.18% of judgments, but mistake remediation got 63.63% yes, with 29.55% not applicable because the simulated student's answer was already correct. In a social-robot setting, [a grounded robot](../claims/kbd-manipulation-check-behavioral-differences-transcripts.md) [~M] linked 81.5% of its claims to slides, while the control robot made ten factually wrong statements. [Iterative prompt refinement](../claims/prompt-refinement-shifts-genai-toward-socratic-support.md) [+M] shifted a K-12 programming tutor from explanation delivery toward dialogic Socratic support over four weeks with two interns, so expect to revise the instructions after reading transcripts.
- For fading and justification, [RL-trained tutors](../claims/rl-discovery-push-for-justification-doubles-support-fading-trained-out.md) [~W] more than doubled prompting for justification while support fading was trained out. That is a reason to specify fading explicitly and not to assume an optimised tutor will thin hints.
- For learner answering, a review reports that [vicarious learners hearing deep-level questions](../claims/full-questions-vicarious-outperforms-interactive-autotutor.md) [~S] before every content sentence outperformed interactive AutoTutor learners on 12 computer-literacy topics (mean change 7, against 5 interactive and 3 yoked vicarious). It does not show that live answering is unnecessary in general, but it means the questions may matter more than the learner's turn, and a withholding dialogue should be compared with simpler alternatives. [AutoTutor](../claims/autotutor-learning-gains-0-8-sigma.md) [~M] gains of about 0.8 standard deviations over static-textbook controls, from a narrative review, come from a conversational tutor; the claim text does not describe it as question-only, so it does not test the withholding rule.

Do not convert transcript patterns, ratings or perceptions into a learning gain, or rank these by marker. A precise abstention names the missing comparison, here a withholding dialogue against an explaining tutor on a delayed problem solved alone, and the next way to resolve it.

## Fitting the design to a situation

Ask for three facts when the brief omits them: **what kind of goal it is** (a `concept` to reconstruct or a `procedure` to practise), **who the tutor is and what it can verify** (a person, or a model with what source material), and **what the learner can do on the problem before any hint**.

| If the brief says… | Then change… | Basis |
|---|---|---|
| `novice`, with `concept` goal and little prior instruction | Begin with narrower, more specific questions and hints, offer a bottom-out option, and tell learners what the tutor will do. Do not expect an open first question to work. | [Withholding frustrated some pre-service teachers; adaptive scaffolding was received positively](../claims/socratic-tutor-motivation-frustration-reception.md) [~M] |
| `advanced` learners who can start the problem | Open with the problem alone, hold hints back, and weight the time toward probing and the justification phase. | untested proposal |
| `online-self-paced` with an AI tutor | Write explicit role instructions that forbid giving the solution, and read transcripts to check them; a default model may answer directly. | [A standard Gemini model gave the complete solution directly](../claims/role-engineered-gem-socratic-vs-standard-gemini.md) [+W] |
| Teacher-curated sources or notation rules exist | Ground the tutor in them and verify its statements against them. | [A NotebookLM tutor with curated sources facilitated Socratic dialogue in test dialogues](../claims/notebooklm-socratic-tutor-facilitates-dialogue.md) [+M]; [a grounded robot linked claims to slides; the ungrounded one made wrong statements](../claims/kbd-manipulation-check-behavioral-differences-transcripts.md) [~M] |
| No curated material is available | Use a role-engineered model only for conceptual problems you can check yourself, and review early transcripts before release. | [A Gem guided electromagnetic induction reasoning from pre-trained knowledge in one illustrative use case](../claims/gem-socratic-electromagnetic-induction-reasoning.md) [+W] |
| `procedure` or `skill` goal with fluency as the aim | Do not rely on question-only dialogue; use demonstration or worked examples, then dialogue for the reasoning behind the steps. | untested proposal |
| `classroom` with human tutors supporting many learners | Give tutors prompts for eliciting explanations, and check that suggestions fit the grade level. | [Tutors with Tutor CoPilot prompted students to explain more](../claims/tutor-copilot-shifts-tutors-toward-understanding-fostering-strategies.md) [+S]; [suggestions sometimes "too smart"](../claims/tutors-perceive-tutor-copilot-helpful-but-grade-level-issues.md) [~W] |
| Limited time or `workplace` training with one short session | Set a turn cap with a bottom-out answer, and scope the tutor to the question asked. | [Three-attempt bottom-out tactic](../claims/tutor-tactics-three-attempt-bottom-out.md) [~W]; [more back-and-forth without context](../claims/ai-ta-query-volume-and-message-length.md) [~M] |
| The learner cannot take part in a live exchange | Offer a recorded dialogue with deep-level questions before each content statement, then a problem answered alone. | [Vicarious learners hearing deep-level questions outperformed interactive AutoTutor learners](../claims/full-questions-vicarious-outperforms-interactive-autotutor.md) [~S] |
| Stakes are high, or the session will be reported as evidence of learning | Treat the dialogue as practice; judge learning from a new problem solved alone, not from tutor-guided success. | untested proposal |

## The evidence by question

Each question links a general claim whose page gathers the studies behind it in one table, a row per distinct study, with those that count against it. No effect is averaged.

- *Does a tutor that answers with guiding questions, rather than giving answers or explanations, produce more learning?* [In an immediate post-test design, participants with an unrestricted chatbot achieved significantly higher learning deltas than participants with a Socratic chatbot (d = 0.80) or an EEG-adaptive exercise system (d = 0.85)](../claims/unrestricted-chatbot-higher-learning-delta-than-socratic-and-adaptive.md) [~M]
- *Do learners learn more by talking a topic through with a computer tutor than by reading about it?* [AutoTutor yields average learning gains of 0.3 to 0.8 sigma compared to reading text for an equivalent amount of time](../claims/autotutor-learning-gains-0-3-to-0-8-sigma-vs-reading.md) [+M]
- *Can watching or hearing a dialogue built around deep questions teach as much as taking part in one?* [Vicarious learners hearing deep-level questions before every content sentence outperformed interactive AutoTutor learners and other vicarious conditions](../claims/full-questions-vicarious-outperforms-interactive-autotutor.md) [~M]
- *Does an AI tutor give the answer away unless it is set up not to?* [A general-purpose LLM used as a tutor without pedagogical prompting overwhelmingly provides high assistance, with more than 95% of responses classified as Explaining or Solving](../claims/default-llm-tutoring-high-assistance-concentration.md) [~W]
- *Does a tutor that withholds the answer frustrate learners or put them off?* [Withholding direct answers frustrated some pre-service teachers, while an updated tutor with adaptive scaffolding received an overwhelmingly positive reception from approximately 95 in-service teachers](../claims/socratic-tutor-motivation-frustration-reception.md) [~W]

## Elements and limits

[Problem Scenario](../elements/problem-scenario.md), [Socratic Questioning](../elements/socratic-questioning.md), [Misconception Probes](../elements/misconception-probes.md), [Fading](../elements/fading.md), [Justification & Argumentation](../elements/justification-argumentation.md). Related elements: [Eliciting Student Thinking](../elements/eliciting-student-thinking.md), [Structured Questioning](../elements/structured-questioning.md), [Probing](../elements/probing.md), [Provide guidance](../elements/provide-guidance.md), [Articulation](../elements/articulation.md), [Self-Explanation](../elements/self-explanation.md) and [Prompts](../elements/prompts.md). Principles the dialogue draws on: [Scaffolding and Fading](../principles/scaffolding-and-fading.md), [Scaffolding](../principles/scaffolding.md) and [Prompted Self-Explanation](../principles/prompted-self-explanation.md).

This pattern is scoped to one lesson-length dialogue. It is not a substitute for explicit teaching of content the learner has no way to reconstruct, or for practice aimed at fluency. The offered evidence on the dialogue itself is mostly demonstrations, transcript patterns and perceptions. No claim in this wiki tests the full sequence, withholding the answer, the three-attempt bottom-out, any fading schedule or the phase doses against learning on a delayed problem solved alone.

## Phases and elements
<!-- One line per phase: the element it uses. learning-design-spec resolves an element to the packs and components that realise it; a phase whose element the wiki lacks says so. -->
1. **Pose the problem** (launch): [Problem Scenario](../elements/problem-scenario.md). The tutor presents a problem or question and explicitly withholds the solution.
2. **Elicit reasoning** (elicit): [Socratic Questioning](../elements/socratic-questioning.md). The tutor asks learners to state what they think and why before receiving any instruction.
3. **Probe errors** (probe): [Misconception Probes](../elements/misconception-probes.md). The tutor answers mistakes with targeted follow-up questions and counterexamples instead of corrections.
4. **Fade support** (fade): [Fading](../elements/fading.md). The tutor thins out hint frequency and specificity as learners' responses show growing competence.
5. **Learner articulates solution** (consolidate): [Justification & Argumentation](../elements/justification-argumentation.md). The learner states and defends the final answer in their own words while the tutor verifies rather than tells.

## Further evidence, not yet read against this model
Claims that bear on this pattern and that the model above does not yet use. Each marker's direction is the writer's reading and its strength is capped by the claim's recorded evidence.
- [In a blinded study with 50 learners, TACTutor receives the highest overall mean rating (5.54/7) and is rated above its backbone across all four teaching-behavior dimensions (+0.39 overall)](../claims/tactutor-highest-blinded-learner-rating-5-54.md) [~M]
- [Each agent role produces a distinct qualitative interaction pattern: Tutee elicits scaffolded cognitive acts, Peer sustains collaborative elaboration, Challenger prompts metacognitive self-monitoring, and Control collapses into turn-closing](../claims/role-specific-interaction-patterns.md) [~M]
- [A role-engineered Gem provides multimodal feedback on hand-drawn force diagrams and enforces course-specific notational rules from a Knowledge file](../claims/gem-multimodal-force-diagram-notation-feedback.md) [+W]
- [Ninth-graders using an AI chatbot reported lower cognitive load and more positive affect than those using textbook-style support on every post-test scale, with small-to-medium effects](../claims/chatbot-affective-gains-over-textbook-physics.md) [~M]
- [Both AI chatbot and tiered support significantly reduce intrinsic and extraneous cognitive load compared with static textbook-style support in ninth-grade physics problem solving](../claims/chatbot-tiered-support-reduce-cognitive-load-vs-textbook-physics.md) [~M]

## Claims

- [15% of students used an external LLM, with the highest descriptive rate in the Socratic + Full Context condition, mainly citing inadequate guidance](../claims/external-llm-use-inadequate-guidance.md) [-W]
- [The Socratic LLM tutor guided participants to resolve 64% of their errors, and 89% of participants who erred resolved at least one error](../claims/socratic-llm-tutor-resolves-64-percent-errors.md) [+W]
- [College students with low domain knowledge learn more from conversing with AutoTutor than from watching a recording of another student's session alone](../claims/autotutor-interactive-beats-individual-vicarious-observation.md) [+W]
- [Socratic tutoring raised situational interest and judgments of learning relative to explanation-only conditions](../claims/socratic-tutoring-raises-interest-and-jol.md) [+W]

## Related Patterns
- [AI Tutoring](../patterns/ai-tutoring.md): the wider pattern for AI tutors of any style; this page is the question-only dialogue within it, and applies to human tutors too.
- [Direct Instruction](../patterns/direct-instruction.md): the tutor explains first and the learner then practises; here the tutor withholds explanation and builds on the learner's own reasoning.
- [Cognitive Apprenticeship](../patterns/cognitive-apprenticeship.md): an expert models, coaches and fades over a longer span; this is a single dialogue where the tutor elicits and does not model.
- [Worked Examples](../patterns/worked-examples.md): gives learners a complete solution to study; this pattern withholds it until the learner produces and defends one.

## Examples

- [Ciclo Dial´ectico-Adaptativo: a five-phase iterative teaching-learning cycle (thesis, antithesis, synthesis, reflection, adaptation)](../designs/ciclo-dialectico-adaptativo-odychess.md)
- [Conceptual change instructional approach for countering naïve science conceptions](../designs/conceptual-change-approach-beetle.md)
- [Design refinements to reduce time burden of Socratic AI study tools](../strategies/socratic-ai-time-burden-reduction-strategy.md)

## Key Sources
- Hou, X., Weng, Y., Yeh, C. H., Lee, D. L., Zheng, L., Li, F., Wang, W., & Liu, Y. (2026). Adaptive Scaffolding Needs Contingency: An AI Tutor That Escalates and Fades on What the Learner Does. arXiv preprint. https://arxiv.org/abs/2609.22993 [doi:10.48550/arxiv.2609.22993](https://doi.org/10.48550/arxiv.2609.22993)
- Madeleine Eastwood, Harshith Narne, Joseph Hilby, Paul Denny, Ashish Aggarwal, and Amanpreet Kapoor. (2026). Guardrails or Roadblocks? Effects of Pedagogical Style and Context Awareness in AI Teaching Assistants for Programming. https://arxiv.org/abs/2609.29995
- Madeleine Eastwood, Harshith Narne, Joseph Hilby, Paul Denny, Ashish Aggarwal, and Amanpreet Kapoor. (2026). Guardrails or Roadblocks? Effects of Pedagogical Style and Context Awareness in AI Teaching Assistants for Programming. https://arxiv.org/abs/2609.29995 [doi:10.48550/arxiv.2609.29995](https://doi.org/10.48550/arxiv.2609.29995)
- Rose E. Wang, Ana T. Ribeiro, Carly D. Robinson, Susanna Loeb, and Dora Demszky. (2024). Tutor CoPilot: A Human-AI Approach for Scaling Real-Time Expertise. arXiv:2410.03017v2. https://arxiv.org/abs/2410.03017 [doi:10.48550/arxiv.2410.03017](https://doi.org/10.48550/arxiv.2410.03017)
- Rose E. Wang, Ana T. Ribeiro, Carly D. Robinson, Susanna Loeb, and Dora Demszky. (2025). Tutor CoPilot: A Human-AI Approach for Scaling Real-Time Expertise. arXiv:2410.03017v2. https://arxiv.org/abs/2410.03017
- Scotty D. Craig, Jeremiah Sullins, Amy Witherspoon, and Barry Gholson. (2006). The Deep-Level-Reasoning-Question Effect: The Role of Dialogue and Deep-Level-Reasoning Questions During Vicarious Learning. Cognition and Instruction, 24(4), 565-591. https://doi.org/10.1207/s1532690xci2404_4
- Alexandra Vassar 2024
- Degen, P.-B., & Asanov, I. (2025). Beyond Automation: Socratic AI, Epistemic Agency, and the Implications of the Emergence of Orchestrated Multi-Agent Learning Architectures. [doi:10.48550/arXiv.2508.05116](https://doi.org/10.48550/arXiv.2508.05116)
- Dzikovska, M., Steinhauser, N., Farrow, E., Moore, J., & Campbell, G. (2014). BEETLE II: Deep Natural Language Understanding and Automatic Feedback Generation for Intelligent Tutoring in Basic Electricity and Electronics. International Journal of Artificial Intelligence in Education, 24, 284–332. https://doi.org/10.1007/s40593-014-0017-9
- Eugenio Tufino. (2025). NotebookLM as a Socratic physics tutor: Design and preliminary observations of a RAG-based tool. arXiv preprint. [doi:10.1142/s2661339525500143](https://doi.org/10.1142/s2661339525500143)
- Gholson, B., & Craig, S. D. (2006). Promoting Constructive Activities that Support Vicarious Learning During Computer-Based Instruction. Educ Psychol Rev 18:119–139. https://doi.org/10.1007/s10648-006-9006-3
- Hyoungwook Jin, Weirui Peng, Jieun Han, Q. Vera Liao, and Xu Wang. (2026). HelpCoach: Scaffolding Targeted AI Help-Seeking During Problem-Solving. arXiv. https://arxiv.org/abs/2609.28918
- Hyoungwook Jin, Weirui Peng, Jieun Han, Q. Vera Liao, and Xu Wang. (2026). HelpCoach: Scaffolding Targeted AI Help-Seeking During Problem-Solving. arXiv. https://arxiv.org/abs/2609.28918 [doi:10.48550/arxiv.2609.28918](https://doi.org/10.48550/arxiv.2609.28918)
- LearnLM Team, Google & Eedi. (2025). AI tutoring can safely and effectively support students: An exploratory RCT in UK classrooms. [doi:10.48550/arXiv.2512.23633](https://doi.org/10.48550/arXiv.2512.23633)
- Mragisha Jain, Tirth Bhatt, Griffin Pitts, Aum Pandya, Peter Brusilovsky, Narges Norouzi, Arto Hellas, Juho Leinonen, Bita Akram. (2026). Retrieval-Augmented Tutoring for Algorithm Tracing and Problem-Solving in AI Education. Proceedings of the 21st Workshop on Innovative Use of NLP for Building Educational Applications (BEA 2026), co-located with ACL 2026. https://arxiv.org/abs/2605.12988
