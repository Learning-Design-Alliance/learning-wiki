---
type: element
id: unaided-attempt-first
title: "Unaided Attempt First"
description: "Learners draft, decide or defend their own answer before seeing any AI or expert output."
canonical: true
status: review
generated:
  by: claude/unspecified
  at: 2026-12-15
---

# Unaided Attempt First

> **Element** · [All elements](index.md)
> **Evidence** · 6 claims (6 mixed) · 6 studies (3 design, 1 causal, 1 associational, 1 qualitative), `q1`–`q3` · 1 of 6 report an effect size · 6 claims rest on one study

## Description

Unaided Attempt First is a short step placed before any AI or expert output appears. The learner (or, in some designs, the instructor) drafts an answer, makes a decision, or defends a position from what they already know. They commit to it, for example by writing it down or submitting it, before they see a model response, a hint, or an expert solution. The attempt can be imperfect. Its purpose is to leave the learner with something of their own to compare against, question, or revise.

The element works as a gate. The interface or facilitator holds back the AI's contribution until the learner's response is recorded. The later AI or expert output then arrives as feedback on a position the learner has taken, not as a replacement for forming one. Where a pattern phase calls for "unaided effort first", this element supplies that step.

## Design Implications

### Context

#### Requirements
- A prompt, problem or decision the learner can attempt with their existing knowledge, even if only partly.
- A way to capture the attempt before AI output is shown, such as a text box, a [Submission](../elements/submission.md) step, or a written note in a live session.
- A gate the learner cannot easily bypass. The AI tool, hint button or expert answer stays hidden or locked until the attempt is committed.
- A later step that uses the attempt, such as comparing it with AI output, revising it, or explaining differences. Otherwise the attempt is a hurdle with no purpose.
- Plain framing that an incomplete or wrong first attempt is expected and is not graded for correctness (a proposal, not a tested requirement).

#### Constraints
- Learners may do worse early on when AI help is absent. In one randomized experiment on harder programming tasks without GPT hints, the [experimental group solved correctly less often in the initial attempts but reached comparable correctness by the seventh attempt](../claims/gpt-hint-removal-initial-performance-drop.md) [~M]. That experiment did not test an attempt-before-AI sequence. As a proposal, plan support for after the attempt in case early performance dips.
- Use of feedback tools may fall across a problem sequence. In usage logs from one physics homework platform, [participation declined across assignment problems](../claims/evaluate-my-work-dominant-formative-usage.md) [~M]. Whether an attempt gate would show the same pattern is untested. As a proposal, keep the attempt requirement light when it repeats on every item.
- Learners may skip or minimise the attempt if the gate is easy to get around. In one 98-student classroom study, [learning-oriented intentions did not significantly predict enacted in-chat behaviour](../claims/intent-enactment-gap-genai-help-seeking.md) [~M]. As a proposal, build the gate into the tool and do not rely on learner discipline.
- No claim in this wiki tests unaided-attempt-first sequencing directly. The guidance on this page is a proposal drawn from adjacent evidence.

### Target Learners
- Learners who have some prior knowledge of the topic to draw on in an attempt.
- Learners who tend to reach for AI answers first, and who may need the gate imposed by the tool (proposal).
- Adult and professional learners, where prior experience gives a basis for a first position (proposal; not shown by a claim here).

### Target Learning Goals
- Retrieve and organise prior knowledge before new input arrives.
- Form and state a position that can later be checked, revised or defended.
- Evaluate AI or expert output against one's own reasoning and not accept it by default.
- Notice gaps between one's own attempt and a better answer.

### Affordances
- [Pretesting](../principles/pretesting.md): an attempt before input makes the learner's current understanding, and its gaps, visible to both learner and designer.
- [Elaborative reasoning](../principles/elaborative-reasoning.md): asking learners to give reasons for their draft or decision prepares the later comparison.
- [Prompted self-explanation](../principles/prompted-self-explanation.md): "why did you choose this?" prompts attached to the attempt make the learner's reasoning explicit.
- [Scaffolding](../principles/scaffolding.md): the gate can be relaxed or tightened, for example by allowing a hint after a committed attempt, and faded as learners gain skill.
- [Worked examples](../principles/worked-examples.md): an expert or AI solution shown after the attempt can be studied against the learner's own work.
- [Direct instruction](../principles/direct-instruction.md): explanation delivered after the attempt can address the specific gaps the attempt revealed (proposal).

### Claims
- [Single-turn tutors disclosed answers pervasively, and challenge scores were near zero across every model and subject](../claims/single-turn-answer-disclosure-challenge-near-zero.md) [~M]. This describes how the evaluated models behaved in single-turn settings. It did not test a gate or an attempt-first sequence, so it only shows the kind of default behaviour a gate might be designed to offset.
- [Learning-oriented intentions did not significantly predict enacted in-chat behaviour; only selecting final solutions predicted executive and answer-seeking requests](../claims/intent-enactment-gap-genai-help-seeking.md) [~M]. In one 98-student classroom study, stated intentions were a weak guide to behaviour. This is why this page proposes building the attempt into the tool.
- [Adult learners expect AI to support problem-centered learning and strengthen critical thinking](../claims/ai-supports-problem-centered-critical-thinking.md) [~M]. In interviews, one participant said it is better when AI makes them question their own answer. That presupposes the learner has an answer first, but the claim does not test an attempt-first design.
- [Students engaged deeply with LLM feedback, with coded reflection, rebuttal and acceptance](../claims/deep-engagement-llm-feedback-reflection-rebuttal-acceptance.md) [~W]. Reflection included comparing the output with the student's own thoughts. The claim does not test whether an earlier unaided attempt produced this.
- [When GPT hints were unavailable on harder tasks, the experimental group solved correctly less often initially but reached comparable correctness by the seventh attempt](../claims/gpt-hint-removal-initial-performance-drop.md) [~M]. In this one experiment, withholding AI help coincided with weaker early results. It is a caution for planning, not a test of this element.
- [Students predominantly used iterative formative feedback over more solution-revealing tools, with participation declining across assignment problems](../claims/evaluate-my-work-dominant-formative-usage.md) [~M]. This is usage data from one physics homework platform. It shows what students there chose to use, and it does not show that learners in general will engage with submit-and-get-feedback loops.

## Related Elements
- [Individual Response](../elements/individual-response.md): the learner's own written or spoken answer is the core output of this step.
- [Submission](../elements/submission.md): committing the attempt before AI output is released.
- [Practice](../elements/practice.md): attempts at problems or decisions that precede feedback.
- [Quizzes](../elements/quizzes.md): a low-stakes question can serve as the unaided attempt.
- [Generative Processing](../elements/generative-processing.md): drafting and explaining are generative activities that this step triggers.
- [Provide guidance](../elements/provide-guidance.md): guidance or hints arrive after the attempt.
- [Reassessment](../elements/reassessment.md): a later attempt can show whether the AI-supported phase changed the learner's answer.
- [Case Study](../elements/case-study.md): a case gives learners something to decide or defend before seeing AI or expert analysis.

## Examples
- Patterns that use this element are listed in the reverse index.

## Key Sources
- Jinhee Kim, Xi Lin, Seongryeong Yu, Rita Detrick. (2026). Adult learners' perspectives of AI applications in supporting andragogy. Education Tech Research Dev. https://doi.org/10.1007/s11423-026-10621-2
- Daniel M. Oppenheimer, Trent N. Cash, Allison E. Connell Pensky. (2025). You've Got AI Friend in Me: LLMs as Collaborative Learning Partners. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-025-00521-6
- Atharva Dange, Ramon E. Lopez, Nimish Shah, Louis Deslauriers. (2026). aiPlato: A Novel AI Tutoring and Stepwise Feedback System for Physics Homework. [doi:10.48550/arXiv.2601.09965](https://doi.org/10.48550/arXiv.2601.09965)
- Maciej Pankiewicz & Ryan S. Baker. (2023). Large Language Models (GPT) for automating feedback on programming assignments. Proceedings of the 31st International Conference on Computers in Education. [doi:10.58459/icce.2023.950](https://doi.org/10.58459/icce.2023.950)
- Rania Abdelghani, Peter Kaiser, and Kou Murayama. (2026). Regulating the AI Tutor: Intentions, Help-Seeking, and Self-Regulated Learning in Adolescent GenAI Use. Accepted at the NextGen Learning Interfaces Workshop, AIED 2026. https://arxiv.org/abs/2606.08568 [doi:10.48550/arxiv.2606.08568](https://doi.org/10.48550/arxiv.2606.08568)
- Rania Abdelghani, Peter Kaiser, and Kou Murayama. (2026). Regulating the AI Tutor: Intentions, Help-Seeking, and Self-Regulated Learning in Adolescent GenAI Use. Accepted at the NextGen Learning Interfaces Workshop, AIED 2026. https://arxiv.org/abs/2606.08568
- Rima Hazra, Bikram Ghuku, Ilona Marchenko, Yaroslava Tokarieva, Sayan Layek, Somnath Banerjee, Julia Stoyanovich, Mykola Pechenizkiy. (2026). SAFETUTORS: Benchmarking Pedagogical Safety in AI Tutoring Systems. arXiv preprint. https://arxiv.org/abs/2603.17373 [doi:10.48550/arxiv.2603.17373](https://doi.org/10.48550/arxiv.2603.17373)
- Rima Hazra, Bikram Ghuku, Ilona Marchenko, Yaroslava Tokarieva, Sayan Layek, Somnath Banerjee, Julia Stoyanovich, Mykola Pechenizkiy. (2026). SAFETUTORS: Benchmarking Pedagogical Safety in AI Tutoring Systems. arXiv preprint. https://arxiv.org/abs/2603.17373
