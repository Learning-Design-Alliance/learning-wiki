---
type: pattern
id: peer-instruction
title: Peer Instruction
description: "A reusable question, individual vote, peer discussion, revote and explanation policy for conceptual questions, with an isomorphic individual check to separate revised reasoning from copying."
canonical: true
status: review
generated:
  by: claude/unspecified
  at: 2026-10-01
sources:
  - id: crouch-2001
    resource: "https://doi.org/10.1119/1.1374249"
    title: "Crouch, C. H., & Mazur, E. (2001). Peer instruction: Ten years of experience and results. *American Journal of Physics, 69*(9), 970-977"
    author: "Crouch, C. H., & Mazur, E"
author: Eric Mazur
grain_size: lesson
---

# Peer Instruction

> **Pattern** · [All patterns](index.md)
> **Evidence** · 54 claims (34 for, 19 mixed, 1 against) · 58 studies (29 causal, 7 review, 7 associational, 6 quant-synthesis, 6 theoretical, 3 qualitative), `q1`–`q4` · 15 of 58 report an effect size · 45 claims rest on one study

## Description and scope

A reusable policy for using a conceptual question to elicit an individual committed answer, have learners discuss their reasoning with peers, collect a second answer and close with explanation: **question → individual vote → peer discussion → revote → explanation**. It instantiates the [Peer Discussion principle](../principles/peer-discussion.md). The study configurations below are evidence; the response-dependent policy (when to discuss, when to explain, when to move on) is an **untested design proposal**. Use it to collect better observations of reasoning, not to certify that a class has understood because a revote converged.

## Inputs: establish the design brief

| Field | Record or elicit |
|---|---|
| Learner and starting observation | Each learner's individual answer and, where possible, confidence and a one-line reason; the class distribution; task-specific prior instruction. Preserve unknowns rather than labelling the class "novice". |
| Context and activities | Setting (`classroom`, `online-instructor-led`), class and group size, response mode (clickers, cards, digital poll, written), time per cycle, whether the distribution is shown before discussion, how groups are formed, language and access conditions, and what the instructor explains afterwards. |
| Learner-valued goal | Ask what learners want from the discussion and why. Record disagreement with the designer's objective; do not assume that participation means agreement. |
| Designer objective | The concept or principle targeted, the misconception or alternative the question is built to separate, and whether the aim is answering this kind of question, explaining it, or applying it to an unfamiliar case. |
| Outcome | An individual answer on a new isomorphic question, a justification rubric, and the horizon (`immediate` in-class, or `delayed`); any course exam or concept inventory used, and how closely it matches the questions practised. |

A request to "make lectures more interactive" does not specify these inputs. Ask for them before prescribing a cycle length, a correct-answer threshold for discussion, or an expected gain. Check that the question has one defensible answer and that its distractors represent reasoning learners actually hold.

## Sequence and conditional policy

1. **Pose the question and collect individual answers.** No discussion before the first vote. Record the distribution and, if feasible, confidence and reasons. Withhold the correct answer.
2. **Decide whether to discuss.** Use the distribution as one observation, not a rule: a split class suggests reasoning worth exchanging; near-unanimity in either direction may call for explanation or a harder question. Any threshold is a local choice; the evidence here does not set one.
3. **Peer discussion of reasoning.** Ask learners to convince a neighbour of their answer by giving a reason, not to agree on a letter. Circulate and sample what groups say.
4. **Revote, then an isomorphic check.** Collect a second individual answer. Where the aim is understanding, follow with a new isomorphic question answered alone, since the revote cannot separate revision from copying.
5. **Explain and reobserve.** Explain why the stronger reasoning is stronger, address the distractors chosen, and recheck at the stated horizon. If observations disagree with the expectation, revise the question, grouping or explanation rather than the interpretation.

| Observation | Discriminating probe | Proposed action, with its uncertainty |
|---|---|---|
| Individual answers split across options | Ask a sample of learners for their reasons before discussion. | Run peer discussion, then revote and an isomorphic question. If reasons show the question is ambiguous rather than diagnostic, fix the question; the split itself does not say which. |
| Most answer correctly on the first vote | Ask for a justification or pose an isomorphic question with changed surface features. | If justifications hold, explain briefly and move on; if they do not, the correct answers may be guesses or recognition, and a harder or changed question may be needed. |
| Few answer correctly on the first vote | Ask what learners took the question to be asking; check whether the needed concept was ever taught. | Consider explanation or a simpler bridging question before discussion. Discussion among learners who share one misconception may reinforce it; this is a proposal, not a tested branch. |
| Revote converges, isomorphic question does not improve | Compare who changed answers with who spoke first or most confidently in each group. | Treat the revote gain as possible copying; add instructor explanation and another isomorphic check rather than declaring understanding. |
| Some groups talk little or one member dominates | Ask privately or in writing for each learner's reasoning; vary group composition on the next question. | Adjust grouping, roles or response mode. Neither silence nor talk volume alone establishes understanding. |

## Choosing configurations from evidence

- For a check that separates revision from copying, [the isomorphic-question design](../claims/peer-discussion-improves-conceptual-understanding.md) [+M] supports following the revote with a new isomorphic question answered alone. In the recorded comparison, peer discussion followed by instructor explanation exceeded either alone in undergraduate genetics courses; that is one quasi-experimental classroom study with no standardized effect size, and its "similar gains" detail could not be confirmed from the abstract. It supports keeping the explanation step, not dropping it.
- For the expectation over a course, [active learning in undergraduate STEM](../claims/active-learning-improves-exam-performance.md) [+M] reports 0.47 SD higher exam and concept-inventory scores than traditional lecturing across 158 studies, largest on concept inventories and in small classes, and gap narrowing only under high-intensity active learning. Peer instruction is one of many formats pooled; the synthesis does not isolate it, and the entries have not been confirmed against their sources.
- For what the vote alone may contribute, [classroom quizzing](../claims/classroom-quizzing-improves-exam-performance-across-grades-and-content.md) [+W] is reported (second-hand, via a review chapter) to improve classroom exams without any discussion step. A design that drops discussion is a different configuration, and gains from the full cycle should not be attributed to discussion alone.
- For what the cycle may not change, [content gains without reasoning gains](../claims/reformed-pedagogy-content-gains-but-no-reasoning-gains.md) [~W] records normalized gains of about 0.38–0.42 on content instruments but 0.06 on a scientific-reasoning test under an active-engagement pedagogy, in a study with no comparison group. Do not expect concept-question practice to build general reasoning ability unless that is taught and measured.
- For grouping, [poor group leadership](../claims/cooperative-conceptual-change-chemistry-misconceptions.md) [~W] is reported (second-hand) to have prevented effective discussion in cooperative conceptual-change groups in community-college chemistry. Watch who closes the discussion.

Do not convert a normalized gain into a d, rank these studies by effect labels, or predict delayed retention from in-class revote changes. A precise abstention names the missing comparison, target or observation and the next way to resolve it.

## Fitting the design to a situation

Ask for three facts when the brief omits them: **whether a bank of conceptual questions with diagnostic distractors exists**, **how answers will be collected** (clickers, cards, poll), and **what follows class** (homework, exam items matched to the questions).

| If the brief says… | Then change… | Basis |
|---|---|---|
| A lecture course with a polling system and conceptual content | Run the full cycle: individual vote, discussion of reasons, revote, isomorphic question alone, instructor explanation | [Peer discussion improves conceptual understanding](../claims/peer-discussion-improves-conceptual-understanding.md) [+M] |
| Time pressure tempts the instructor to skip either discussion or explanation | Keep both; the recorded comparison found the combination ahead of either alone | [Peer discussion improves conceptual understanding](../claims/peer-discussion-improves-conceptual-understanding.md) [+M] |
| The exam has higher-order items | Write questions at application or analysis level rather than recall | [Higher-order clicker questions improve lower-order exam performance](../claims/hocs-clickers-improve-locs-exam-performance.md) [+M] |
| The lowest-performing students are a concern | Add a short take-home reflection asking learners to explain the discussed question; completing it went with better performance on related exam items | [Follow-up homework modestly boosts exam performance](../claims/follow-up-homework-modestly-boosts-exam-performance.md) [+W]; [Clicker participation does not help the lowest quartile](../claims/any-clicker-pattern-beats-absence-except-lowest-quartile.md) [~W] |
| Many learners switch to the correct answer on the revote | Treat switchers as not yet secure; give an isomorphic item later, since only correct-correct students outperformed on related exam items | [Correct-correct pattern predicts higher exam performance](../claims/correct-correct-clicker-pattern-higher-exam-performance.md) [~W] |
| The brief wants clicker questions without discussion, to save time | Expect some benefit from answering alone, but do not credit it to discussion; it is a different design | [Classroom quizzing improves exam performance](../claims/classroom-quizzing-improves-exam-performance-across-grades-and-content.md) [+W] |
| The goal includes general scientific reasoning | Add explicit reasoning instruction and a reasoning measure; concept-question practice did not move a reasoning test in one course series | [Content gains but no reasoning gains](../claims/reformed-pedagogy-content-gains-but-no-reasoning-gains.md) [~W] |
| Learners are pre-service teachers or others who may see clickers as a game | Say what the discussion is for; learners liked the routine and credited learning to the discussion rather than the device, but rated fun above learning | [Learning attributed to discussion, not technology](../claims/learning-attributed-to-process-not-technology.md) [+W]; [Students saw fun and variation as the main impact](../claims/clickers-fun-variation-over-learning.md) [~W] |
| Groups form freely and one member tends to decide | Ask each member for a reason before the revote and vary groups; poor group leadership has been reported to cut discussion short | [Poor group leadership undermined discussion](../claims/cooperative-conceptual-change-chemistry-misconceptions.md) [~W] |
| Fewer than about a third answer correctly on the first vote | Explain or pose a simpler bridging question before discussion, rather than discussing a shared misconception | untested proposal |
| Nearly everyone answers correctly on the first vote | Explain briefly and move to a harder or changed question | untested proposal |
| The class runs live online (`online-instructor-led`) | Use the poll for the votes and breakout rooms of two or three for discussion, with the isomorphic item answered alone in the poll | untested proposal |

## The evidence by question

- *Does discussing a committed answer with peers improve a later individual answer on a new question?* [After discussing a clicker question with peers, undergraduates in genetics courses answer a new matched question better on their own](../claims/peer-discussion-improves-conceptual-understanding.md) [+M]
- *How much comes from answering the question at all, before any discussion?* [Classroom quizzing delivered by clickers, computer software, or paper improves student performance on classroom exams in middle school and college courses](../claims/classroom-quizzing-improves-exam-performance-across-grades-and-content.md) [+W]
- *Which questions to discuss: recall-level or higher-order?* [HOCS clicker questions during learning improve performance on LOCS exam questions more than LOCS clicker questions do](../claims/hocs-clickers-improve-locs-exam-performance.md) [+M]
- *Do students taught with peer instruction learn more than students taught the same content by lecture or teacher explanation?* [In introductory physics, courses using peer instruction show larger normalized gains on the Force Concept Inventory than traditional lecture courses](../claims/pi-larger-normalized-learning-gains-than-lecture.md) [+M]
- *Do clickers or polling devices themselves raise test scores?* [Students taught with audience response systems (ARS) score slightly higher on examinations than control groups (pooled g = 0.29)](../claims/ars-positive-moderate-small-pooled-effect-exam-scores.md) [+M]
- *When partners disagree, do students change their answer because of who is confident or because of the argument?* [When peers disagree, students are more likely to keep their answer when it is correct, when they are more confident and when their partner is less confident](../claims/confidence-predicts-answer-switching.md) [~M]

## Phases and elements
<!-- One line per phase: the element it uses. learning-design-spec resolves an element to the packs and components that realise it. Written by sequence_designs.py --patterns where two models agreed on the element; each phase is quoted from this page's sequence. -->
1. **Pose and vote** (elicit): [ConcepTest](../elements/conceptest.md). Pose a conceptual question and collect each learner's individual committed answer before any discussion, withholding the correct answer.
2. **Decide whether to discuss** (gate): no wiki element named. Read the answer distribution as one observation to judge whether reasoning is worth exchanging, explaining, or a harder question.
3. **Peer discussion** (confront): [Peer Discussion](../elements/peer-discussion.md). Have learners convince a neighbour of their answer by giving a reason, while the instructor circulates and samples what groups say.
4. **Revote and isomorphic check** (reobserve): [Reassessment](../elements/reassessment.md). Collect a second individual answer, then, where the aim is understanding, pose a new isomorphic question answered alone to separate revision from copying.
5. **Explain and recheck** (consolidate): no wiki element named. Explain why the stronger reasoning is stronger, address the distractors chosen, and recheck at the stated horizon, revising the design if observations disagree.

## Further evidence, not yet read against this model
<!-- Restored 2026-10-01 (maintainer's decision): claims this page cited before the 2026-10-01 rewrite, which kept only claims whose sources it had re-read. Each marker keeps its old direction, capped by the claim's recorded evidence (strength_cap); each label says how far the claim's own entries have been checked against their sources by check_load_bearing.py. None has been re-read for the conditional model above, so treat them as candidates for it, not as part of it. -->
Claims this page cited before it was rewritten as a conditional model. They are evidence about the relationship, but none has yet been re-read against the model above; each says how far its own sources have been checked.

- [Prompting learners to self-explain improves understanding and problem solving on immediate tests by a moderate average amount, with little evidence yet on delayed or classroom gains.](../claims/self-explanation-improves-conceptual-understanding.md) [+S] — not settled: the text available could not confirm the entries (abstract)
- [Self-regulated learning models treat self-monitoring as a core process through which learners notice gaps and adjust strategy](../claims/self-monitoring-improves-self-regulation.md) [~M] — not settled: the text available could not confirm the entries (abstract)
- [In one small tutoring study contingent support taught long division better than other support, but other evidence on scaffolding that responds to the learner is mixed](../claims/contingent-scaffolding-improves-learning.md) [~M] — not settled: the text available could not confirm the entries (abstract)
- [Specific, difficult goals lead to higher performance than easy or vague "do your best" goals.](../claims/specific-difficult-goals-lead-to-higher-performance.md) [~M] — not yet checked against its sources
- [Pre-service teachers taught a methodology course with peer instruction scored higher on a conceptual comprehension post-test than those taught by traditional lecture](../claims/peer-instruction-higher-posttest-conceptual-comprehension.md) [+W] — attached 2026-11-03 from Safaa Mohammad Al-Hebaishi (2017), which proposed "Peer instruction lecture sequence: mini-lecture, individual concept-question response, peer discussion, and optional answer revision"; tests this page's relationship.
- [Performance scores rose significantly from pre-test to post-test after peer instruction, in one uncontrolled pre-post study of first-year osteopathic medical students in a preclinical microbiology session.](../claims/pi-improves-short-term-performance-osteopathic-microbiology.md) [+M] — attached 2026-11-04 from Nepal Hari Prasad et al. (2026), which proposed "Structured peer instruction sequence combining individual polling, peer discussion, re-polling, student explanation, and faculty review."; tests this page's relationship.
- [Number of peer-instructed seminars attended is positively associated with end-of-course exam scores, even when corrected for previous academic achievement](../claims/seminar-attendance-associated-exam-scores.md) [+W] — attached 2026-11-09 from Bouwmeester Rianne A. M. et al. (2016), which proposed "Peer-instructed seminar pattern: individual homework preparation, buzz-group consensus discussion, plenary presentation and wiki summarization"; tests this page's relationship.
- [Students who see the class-response bar graph before peer discussion switch to the most common answer more often than students who do not see it](../claims/bar-graph-display-biases-switch-to-most-common-answer.md) [~W] — attached 2026-11-10 from Perez Kathryn E. et al. (2010), which proposed "Show the class-response bar graph during clicker peer instruction judiciously, and withhold it before discussion when the goal is content-based peer discussion".
- [Seeing the class bar graph before discussion raised switching to the most common answer for both true/false questions (38%) and four-choice questions (28%)](../claims/bar-graph-bias-stronger-true-false-than-multiple-choice.md) [~W] — attached 2026-11-10 from Perez Kathryn E. et al. (2010), which proposed "Show the class-response bar graph during clicker peer instruction judiciously, and withhold it before discussion when the goal is content-based peer discussion".
- [In one quantum mechanics class, a hard concept test question was met with active peer discussion, and students who found their ideas were wrong were eager to resolve the discrepancy](../claims/concept-tests-spur-active-peer-discussion.md) [+W] — attached 2026-11-17 from Chandralekha Singh et al. (2010), which proposed "Award credit for concept-test participation even when students select incorrect answers".
- [In one upper-level quantum mechanics class, students answered more clicker questions correctly after discussing them with peers (85%) than on their own beforehand (69%)](../claims/qm-clicker-gct-improvement-over-ict.md) [+W] — attached 2026-11-17 from Ryan Sayer et al. (2016), which proposed "Peer instruction sequence: individual clicker response, 1-2 minute peer discussion in groups of two or three, individual re-response, then whole-class discussion".
- [The author credits rotating student groups at each interaction with partly solving advanced students' influence on average students in Peer Instruction, without measuring it](../claims/group-rotation-reduces-advanced-student-influence.md) [+W] — attached 2026-11-19 from Paco H. Talero L (2022), which proposed "PI cycle with hands-on experiments and rotating groups of 2–4 students answering individually then by group".
- [In one uncontrolled pre-post study, gain curves for learning about falling bodies through PI showed a more or less linear evolution over ten measurement points, without peaks, dips or interference usually reported](../claims/linear-learning-curve-no-peaks-pi.md) [~W] — attached 2026-11-19 from Paco H. Talero L (2022), which proposed "PI cycle with hands-on experiments and rotating groups of 2–4 students answering individually then by group".
- [Student performance rose from pre-test to post-test after implementing the quantum measurement MQS with peer instruction, in one group with no comparison group; questions 2b, 4b, and 4c showed major pre-test-to-post-test changes](../claims/mqs-improves-quantum-measurement-posttest.md) [+W] — attached 2026-11-21 from Yangqiuting Li et al. (2024), which proposed "Carefully sequenced multiple-choice question sequence with peer instruction, built from common student difficulties"; tests this page's relationship.
- [Formative assessment done often and kept low-stakes focuses on the distribution of answers and reasoning rather than the right answer](../claims/formative-assessment-informs-low-stakes-a2l.md) [+W] — attached 2026-11-22 from Dufresne et al. (2000), which proposed "Question cycle: a lesson structure of six phases built around formative assessment items".
- [A bulletin on classroom communication systems argues that students who commit to an answer become invested in the problem and attend more to the discussion that follows](../claims/ccs-answer-commitment-boosts-attention.md) [+W] — attached 2026-11-22 from Ian Beatty (2004), which proposed "Designing CCS questions around pedagogic goals, ambiguity, and divisive answer distributions"; an argument with no data, so it does not test this page's relationship.
- [Clickers add no significant conceptual-learning or problem-solving benefit over flashcards within Peer Instruction](../claims/clickers-no-added-learning-benefit-over-flashcards.md) [~W] — attached 2026-11-22 from N. Lasry (2004), which proposed "Implement Peer Instruction with low-budget flashcards when clicker costs are prohibitive, because the pedagogy is effective regardless of response modality".
- [Peer discussion substantially increases the number of students answering a ConcepTest correctly when the initial percentage correct is between 35% and 70%, and students rarely change from correct to incorrect (6%)](../claims/pi-discussion-increases-conceptest-correct-answers.md) [+W] — attached 2026-11-23 from Catherine H. Crouch et al. (2001), which proposed "Select ConcepTests of intermediate difficulty so that 35%–70% of students answer correctly before discussion"; tests this page's relationship.
- [Peer instruction outperforms self-explanation in improving comprehension of physiological concepts in first-year medical students](../claims/pi-outperforms-se-physiology-comprehension.md) [+W] — attached 2026-12-02 from Marjolein Versteeg et al. (2019), which proposed "Use peer instruction rather than individual self-explanation when the goal is conceptual comprehension of physiology"; tests this page's relationship.
- [Students with initially incorrect answers can turn correct after peer discussion even with an incorrect peer](../claims/incorrect-peer-discussion-still-improves.md) [+W] — attached 2026-12-02 from Marjolein Versteeg et al. (2019), which proposed "Use peer instruction rather than individual self-explanation when the goal is conceptual comprehension of physiology".
- [Peer discussion combined with teacher feedback during Socrative polling raises secondary students' self-reported metacognitive skills](../claims/cooperative-polling-feedback-improves-metacognition.md) [+W] — attached 2026-12-02 from François Molin et al. (2020), which proposed "Combine peer discussions with teacher feedback when using polling technology for formative assessment".
- [Peer discussion combined with teacher feedback during Socrative polling raises secondary students' self-reported motivation to learn physics](../claims/cooperative-polling-feedback-improves-motivation.md) [+W] — attached 2026-12-02 from François Molin et al. (2020), which proposed "Combine peer discussions with teacher feedback when using polling technology for formative assessment".

## Illustrative design instance and observation record

*Invented illustration, not a tested lesson.* In an introductory physics lecture, the instructor poses a question on whether a heavier and a lighter ball dropped together land at the same time. Individual answers split between two options. A learner says she wants to be able to explain her answer to a younger sibling; the instructor's objective is reasoning about acceleration that transfers to an inclined-plane case. After discussion and revote, learners answer an isomorphic question about two carts on a ramp alone, then the instructor explains and asks for a one-line justification; the same kind of question returns on a quiz the following week. These are local design choices; the evidence above does not establish their optimality.

Record: **question and intended distinction → individual answer, confidence and reason → distribution shown or withheld → group composition and sampled talk → revote → isomorphic individual answer → candidate interpretations (revision, copying, convergence) and their basis → instructor explanation given → next observation at the stated horizon**. Preserve the learner's stated purpose and any change in it. An agent may summarize this record but must not fabricate missing inputs or assign numerical probabilities of understanding without a calibrated model.

## Elements and limits

[ConcepTest](../elements/conceptest.md), [conceptual questioning](../elements/conceptual-questioning.md), [misconception probes](../elements/misconception-probes.md), [peer discussion](../elements/peer-discussion.md), [reassessment](../elements/reassessment.md), [feedback](../elements/feedback.md) and [debrief](../elements/debrief.md). Principles the cycle draws on: [Peer Discussion](../principles/peer-discussion.md), [Formative Assessment](../principles/formative-assessment.md), [Immediate Feedback](../principles/immediate-feedback.md) and [Purposeful Reflection](../principles/reflection.md).

This pattern is scoped to conceptual questions with a defensible answer. Open-ended discussion, procedural fluency, first exposure to unfamiliar material and attitude change need different configurations and evidence. The policy supports observation and design reasoning; its branches, any discussion threshold and its effect on delayed or transfer outcomes remain to be tested with learners.

## Claims

- [For revealing_answer, pedagogically undesired feedback achieves higher SuccScore in both semesters, suggesting success via copying revealed answers](../claims/revealing-answer-undesired-feedback-higher-succscore.md) [+W]
- [Clicker vote patterns show no significant effect on homework explanation quality, though correct-correct students tended to explain best](../claims/clicker-vote-patterns-null-on-homework-explanations.md) [~W]
- [In an online collective-intelligence task on hate speech, mean answer scores in a large group rose across the interaction phases, mostly in the later phases, with only a slight rise on question 3](../claims/large-group-mean-scores-rose-phases.md) [~W]
- [When others disagreed, learners were more likely to change the answers they were less confident in](../claims/low-own-confidence-drives-assumption-change.md) [~W]
- [High prior knowledge students learned most conceptual understanding from questions plus arguments; answering questions alone was least effective](../claims/high-prior-knowledge-arguments-best-conceptual-understanding.md) [+W]
- [Partner confidence does not significantly affect whether learners change their assumption in the face of disagreement](../claims/partner-confidence-no-effect-on-change.md) [~W]
- [Peer instruction students scored higher than lecture students on post-test comprehension after adjusting for pre-test scores](../claims/peer-instruction-higher-posttest-conceptual-comprehension.md) [+W]
- [Item-level analysis found statistically significant score rises on 9 of 10 peer instruction questions from pre-test to post-test in one group with no comparison group, after Holm–Bonferroni correction.](../claims/pi-item-level-improvement-nine-of-ten.md) [+W]
- [Former group members corrected initially incorrect responses at a conditional probability of .84 versus .25 for control individuals](../claims/conditional-probability-corrected-errors-84-vs-25.md) [+W]
- [Sound arguments change people's minds on intellective tasks even without confidence markers or epistemic authority](../claims/arguments-change-minds-intellective-tasks.md) [+W]
- [Dyad composition shifts toward both-correct after peer instruction, including among initially both-incorrect dyads](../claims/dyad-composition-shifts-toward-correct.md) [+M]
- [Giving students an opportunity to formulate their own responses before peer discussion (IG) did not significantly improve group performance compared with discussing first (GI).](../claims/individual-first-before-peer-discussion-no-gain.md) [-W]
- [Peer discussion after individual work and hints increased scientifically correct isobaric-process explanations from 52% to 80%](../claims/peer-discussion-isobaric-explanations-52-to-80.md) [+W]
- [Peer instruction improves student scores and comprehension compared with traditional lecture and with self-explanation](../claims/peer-instruction-improves-scores-comprehension.md) [+W]
- [Both peer instruction and self-explanation significantly improve post-test comprehension scores relative to pre-test](../claims/pi-and-se-improve-comprehension-prepost.md) [+W]
- [Both PI and SE improve transfer performance versus no intervention, with no significant difference between them](../claims/pi-se-transfer-versus-control.md) [+W]
- [Learning gains after peer discussion reflect more than copying, but revote improvements may overestimate understanding](../claims/pi-peer-discussion-more-than-copying.md) [~M]
- [Final course grade does not predict switching from less common to most common answers, but does predict switching from most common to less common answers when the bar graph is shown](../claims/grade-moderates-switch-direction-with-bar-graph.md) [~W]
- [Treatment effects on learning gains are robust to restricting analysis to question pairs asked in all conditions and to sufficiently challenging question pairs](../claims/learning-gain-effects-robust-to-question-restriction.md) [+W]

## Related Patterns
- [Think-Pair-Share](think-pair-share.md)
- [Discussion Group](../principles/collaborative-learning.md)

## Examples
- Physics learners debating force or motion concept questions before repolling.
- Medical learners comparing diagnostic reasoning on a conceptual clinical prompt.
- Math or engineering classes using concept checks before moving into longer problem work.
- [Lecture-based adaptation of Tutorials in Introductory Physics with whole-class checkouts and micro-lectures](../designs/lecture-based-tip-whole-class-checkouts.md)
- [Peer instruction with concept tests as a formative assessment framework for quantum mechanics](../designs/peer-instruction-concept-tests-qm-framework.md)
- [Blended pedagogical model combining peer instruction, group problem solving, and direct instruction with explicit growth-mindset framing](../designs/blended-peer-group-direct-growth-mindset-model.md)
- [PER-based reform pattern for a large upper-division lecture course: interactive engagement plus applications and conceptual emphasis](../designs/per-based-upper-division-course-reform-pattern.md)

## Key Sources
- Mazur, E. (1997). *Peer instruction: A user's manual*. Prentice Hall.
- Crouch, C. H., & Mazur, E. (2001). Peer instruction: Ten years of experience and results. *American Journal of Physics, 69*(9), 970-977. [https://doi.org/10.1119/1.1374249](https://doi.org/10.1119/1.1374249)
- Hake, R. R. (1998). Interactive-engagement versus traditional methods: A six-thousand-student survey of mechanics test data for introductory physics courses. *American Journal of Physics, 66*(1), 64-74. [doi:10.1119/1.18809](https://doi.org/10.1119/1.18809)
- Deslauriers, L., Schelew, E., & Wieman, C. (2011). Improved learning in a large-enrollment physics class. *Science, 332*(6031), 862-864. [doi:10.1126/science.1201783](https://doi.org/10.1126/science.1201783)
- Arduini-Van Hoose, N. (2020). Flipped classroom. In *Educational psychology*. Retrieved from https://edpsych.pressbooks.sunycreate.cloud. CC BY-NC-SA 4.0.

<!-- deprecated 2026-10-01: superseded by the conditional model above; the body it replaced, kept verbatim.

## Description
Peer Instruction is a pattern in which learners first answer a conceptual question individually, then discuss their reasoning with peers, and then answer again before instructor debrief. The key mechanism is not the poll itself. It is the combination of commitment, peer explanation, reconsideration, and feedback that helps learners confront misconceptions and refine understanding.

The pattern is especially effective for conceptual questions that require reasoning rather than recall. It works well in large classes because it creates active processing without needing the instructor to hear every learner individually.

In practice, students typically answer individually via clickers or a handheld response system (anonymously, with results visible immediately to the instructor); if a large fraction of the class (usually 30-65%) answers incorrectly, students discuss in small groups while the instructor circulates, then answer again, with the instructor closing the cycle by explaining the correct answer and following up with related questions — each full cycle typically taking 13-15 minutes. The evidence for its effectiveness is unusually well quantified: Hake's (1998) large survey compared 2,084 students in 14 traditionally-taught introductory physics courses against 4,458 students in 48 courses using "interactive engagement" methods (broadly, active, feedback-rich approaches including peer instruction), finding pre/post-test learning gains almost two standard deviations higher for the interactive-engagement group (0.48 ± 0.14 vs. 0.23 ± 0.04). Assessing peer instruction specifically across eight years at Harvard, Crouch and Mazur (2001) found even larger gains (0.49 to 0.74), compared to just 0.25-0.40 for traditionally-taught sections at the same institution during the same period. Deslauriers, Schelew, and Wieman (2011) found a similar effect in a more tightly controlled comparison: two sections of the same large-enrollment physics course, showing no prior differences, were taught identically until one section was "flipped" for a single week (pre-class reading and quizzes, in-class small-group discussion of clicker and written-response questions, no lecture) while the other continued as before — the flipped section still showed a substantial learning-gain advantage over the matched control from that single week's change alone.

## Implications

### Context
#### Requirements
- **Conceptually rich questions**: The prompt needs to provoke reasoning and disagreement, not simple memory.
- **Initial individual commitment**: Learners should answer before discussion so they have something to compare and defend.
- **Peer explanation time**: The discussion phase must give enough time for reasoning exchange.
- **Instructor debrief**: Learners need closure on why the stronger reasoning is stronger.
#### Constraints
- **Weak questions flatten the pattern**: Fact recall items do not generate much conceptual change.
- **Noisy consensus risk**: Learners can converge on an answer socially without improving reasoning if facilitation is weak.
- **Technology is optional but not sufficient**: Clickers or polling help, but the real work happens in the discussion.
- **Not ideal for first exposure to very unfamiliar material**: Some initial orientation may be needed before conceptual polling works.
#### Grain Size
- Lesson

### Target Goals
- **Conceptual understanding**: Surfacing and revising misconceptions.
- **Reasoning articulation**: Learners explain why an answer makes sense.
- **Formative diagnosis**: Instructors see where understanding is strong or weak.

### Target Learners
- **Learners in STEM and concept-heavy courses**: Strong fit for questions where common misconceptions are predictable.
- **Large-group settings**: Useful where whole-class interactivity is otherwise difficult.
- **Learners who benefit from peer explanation**: The pattern leverages students as reasoning partners.

### Theory
#### Supporting

- Social constructivist perspectives — learners refine ideas by explaining and comparing reasoning with peers.
- Conceptual change traditions — confronting conflicting explanations can trigger revision of prior understanding.
- Formative assessment perspectives — repeated questioning provides immediate evidence about current understanding.

#### Contradicting / Qualifying
- Peer instruction is not just polling; without discussion and debrief it loses much of its value.
- The pattern is stronger for conceptual reasoning than for pure procedural fluency.

### Claims
#### Supporting
- [Self-explanation improves conceptual understanding and problem-solving performance.](../claims/self-explanation-improves-conceptual-understanding.md) [+S]
- [Self-monitoring improves self-regulation and supports better learning decisions.](../claims/self-monitoring-improves-self-regulation.md) [~M]
- [In one small tutoring study contingent support taught long division better than other support, but other evidence on scaffolding that responds to the learner is mixed](../claims/contingent-scaffolding-improves-learning.md) [~M]
#### Contradicting
- [Specific, difficult goals lead to higher performance than easy or vague "do your best" goals.](../claims/specific-difficult-goals-lead-to-higher-performance.md) [~M]

## Design

### Sequence
1. Pose a conceptual question and have learners answer individually.
2. Reveal the distribution or ask learners to compare responses without announcing the answer.
3. Have learners discuss reasoning with peers.
4. Re-poll or reassess after discussion.
5. Debrief the reasoning and clarify the concept.

### Elements Used
- [Conceptual Questioning](../elements/conceptual-questioning.md)
- [Peer Discussion](../elements/peer-discussion.md)
- [Reassessment](../elements/reassessment.md)
- [Feedback](../elements/feedback.md)

### Affordances
- [Peer Discussion](../principles/peer-discussion.md)
- [Formative Assessment](../principles/formative-assessment.md)
- [Immediate Feedback](../principles/immediate-feedback.md)
- [Purposeful Reflection](../principles/reflection.md)

### Personalization
- Questions can be delivered through clickers, cards, hand signals, or digital polls.
- Pairs or small groups can be mixed intentionally depending on confidence and prior knowledge.
- The amount of instructor explanation after the repoll can vary depending on the quality of peer reasoning.

## Impact
- Often improves engagement and conceptual understanding in large classes.
- Most effective when misconceptions are surfaced through strong questions and resolved through debrief.

-->
