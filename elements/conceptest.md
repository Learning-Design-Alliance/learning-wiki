---
type: element
id: conceptest
title: ConcepTest
description: A multiple-choice question targeting a single conceptual difficulty, used with student voting and peer discussion to expose and confront misconceptions.
canonical: true
status: review
generated:
  by: "claude/unspecified"
  at: 2026-08-30
---

# ConcepTest

> **Element** · [All elements](index.md)
> **Evidence** · 16 claims (13 for, 2 mixed, 1 against) · 18 studies (7 causal, 4 quant-synthesis, 2 associational, 2 design, 2 theoretical, 1 qualitative), `q2`–`q4` · 6 of 18 report an effect size · 13 claims rest on one study

## Description
A ConcepTest is a short multiple-choice (or short-answer) question focused on a single concept — typically one where learners hold predictable misconceptions — posed to the whole class. Learners commit to an answer individually (often via clicker or show of hands), discuss with neighbors, revote, and then the instructor resolves the result. Developed by Eric Mazur in Harvard's physics course, it is the question engine of [Peer Instruction](../patterns/peer-instruction.md).

## Design Implications

ConcepTests convert lecture time into [active learning](../principles/active-learning.md) by forcing every student to commit to an answer before hearing an explanation, which surfaces misconceptions that passive listening conceals [Active learning improves exam performance relative to lecture alone.](../claims/active-learning-improves-exam-performance.md) [+S]. The individual vote creates cognitive engagement; the peer discussion creates [cognitive disequilibrium](../principles/cognitive-disequilibrium.md) when answers diverge, motivating conceptual change [Cognitive disequilibrium motivates conceptual change.](../claims/cognitive-disequilibrium-motivates-conceptual-change.md) [+M]. Peer discussion alone improves performance even when no student initially knows the correct answer, because reasoning aloud forces retrieval and elaboration [Smith et al. found peer discussion improves understanding even when no one in the group initially answers correctly.](https://doi.org/10.1126/science.1198704) [+S].

### Context
#### Requirements
- Questions targeting a *single* conceptual difficulty, with distractors that map onto known misconceptions — not multi-step calculation
- An individual commitment step (vote) before discussion; discussion without prior commitment produces conformity rather than reasoning
- Instructor willingness to adapt in real time: high correct rates (~90%+) mean move on; low rates (<35%) mean re-teach; middle rates mean discussion will be productive
- A response mechanism visible to the instructor (clickers, cards, poll) so results drive the next move ([Assessment](assessment.md) as feedback, not grading)

#### Constraints
- Poorly designed questions — recall items, ambiguous wording, or distractors that don't correspond to real misconceptions — produce discussion without conceptual payoff Question design quality determines the value of the resulting discussion.
- Rewards conceptual understanding at the expense of procedural fluency; ConcepTests alone do not build computational skill and must be paired with problem-solving practice
- Discussion can propagate wrong answers when the correct rate is very low and no student in a group has a defensible reason — instructor follow-up explanation is still required
- Grading votes for accuracy suppresses honest commitment and destroys the diagnostic function; stakes must be minimal

### Target Learners
- Large-enrollment introductory courses where individual questioning of every student is impossible
- Learners with entrenched misconceptions in concept-dense domains (physics, chemistry, biology, economics) — the distractor structure is what makes misconceptions visible
- Less effective for advanced learners who already share the expert conception, since discussion adds little beyond confirmation

### Target Learning Goals
- Conceptual understanding and misconception repair, rather than procedural skill
- Formative diagnosis: the vote distribution tells the instructor what the class actually believes ([Assessment for Learning](../principles/assessment-for-learning.md))
- Argumentation and justification: articulating reasoning to a peer strengthens it [Active learning improves exam performance relative to lecture alone.](../claims/active-learning-improves-exam-performance.md) [+S]

### Affordances
- [Active Learning](../principles/active-learning.md) — ConcepTests are a low-overhead way to make every student in a large lecture respond, commit, and reason, rather than a handful of volunteers
- [Cognitive Disequilibrium](../principles/cognitive-disequilibrium.md) — the revote after peer discussion, when answers change, is a designed moment of surprise that motivates re-examination of prior beliefs
- [Assessment for Learning](../principles/assessment-for-learning.md) — the anonymous vote distribution is real-time formative data that lets the instructor decide whether to move on, discuss, or re-teach
- [Cognitive Load Management](../principles/cognitive-load-management.md) — restricting each question to one concept keeps the discussion focused on a single schema rather than a multi-step problem that overloads working memory

### Claims
<!-- Claims bearing on this element, each a link to a claim page followed by its evidence tag, e.g. [+M] -->
- [Being present for a clicker question predicts a higher likelihood of providing a homework explanation demonstrating understanding, except in the lowest quartile](../claims/clicker-presence-predicts-homework-explanation-quality.md) [+W]
- [Clicker questions in Peer Discussion class sessions tend to be more challenging for students than those in the other two modes.](../claims/peer-discussion-sessions-more-challenging-questions.md) [+W] — attached 2026-11-09 from Lewin JD et al. (2016), which proposed "Community-vetted clicker question banks with challenging questions and supporting materials.".
- [Junior-senior level QM classes using concept tests as peer instruction tools significantly outperform a traditionally taught comparison class on a conceptual quiz](../claims/qm-concept-tests-outperform-traditional-instruction.md) [+W] — attached 2026-11-17 from Chandralekha Singh et al. (2010), which proposed "Bank of about 500 research-based QM concept test questions"; tests this page's relationship.
- [On quantum measurement questions, a traditionally taught comparison group averaged 26%, while students given concept tests averaged 68% and then 91% after the measurement QuILT](../claims/quilt-concept-tests-improve-quantum-measurement-scores.md) [+W] — attached 2026-11-17 from Guangtian Zhu et al. (2008), which proposed "Research-based concept tests on quantum measurement as peer instruction tools".
- [Upper-level QM students show moderate pretest-to-posttest gains on every question after engaging with the Larmor precession clicker question sequence with peer instruction](../claims/cqs-larmor-moderate-gains-all-questions.md) [+W] — attached 2026-11-18 from Paul Justice et al. (2019), which proposed "Larmor precession of spin clicker question sequence (CQS)".
- [Change of basis was the most difficult content, with common errors of dividing expansion coefficients by the square root of two or keeping coefficients unchanged, and the vast majority answered correctly on the post-test in one single-group pre-post study](../claims/change-of-basis-most-difficult-corrected-by-cqs.md) [+W] — attached 2026-11-20 from Peter Hu et al. (2024), which proposed "Clicker Question Sequence on basics and change of basis for two-state quantum systems"; tests this page's relationship.
- [Student difficulty with time-independence of expectation values in stationary states was resistant to CQS instruction: correct selection on CQS 4.2 rose only from 54% to 57% between polling rounds](../claims/stationary-state-expectation-values-resistant-difficulty.md) [-W] — attached 2026-11-20 from Peter Hu et al. (2021), which proposed "Research-validated clicker question sequence (CQS) on time-development of two-state quantum systems"; tests this page's relationship.
- [Post-test performance was comparable between online and in-person implementations despite reduced peer discussion online](../claims/comparable-posttest-online-in-person.md) [~W] — attached 2026-11-20 from Hu et al. (2022), which proposed "Clicker Question Sequence (CQS) on measurement uncertainty for two-state quantum systems".
- [Post-test performance rose from pre-test to post-test in online and in-person advanced quantum mechanics classes after a research-validated clicker question sequence on quantum measurement, in one uncontrolled pre-post study](../claims/cqs-quantum-measurement-improves-posttest-online-and-in-person.md) [+W] — attached 2026-11-20 from Peter Hu et al. (2023), which proposed "Clicker Question Sequence (CQS) on quantum measurement of two-state quantum systems".
- [Among students, the proportion confusing the action of an operator on a quantum state with measurement fell from pre-test to post-test after the CQS but remained around 40%, so the confusion remained a persistent student difficulty](../claims/operator-action-confused-with-measurement-persistent-difficulty.md) [+W] — attached 2026-11-20 from Peter Hu et al. (2023), which proposed "Clicker Question Sequence (CQS) on quantum measurement of two-state quantum systems".
- [Students show major difficulties with expectation values after lecture alone, and expectation-value scores rose from pre-test to post-test after the CQS during its single-year administration, in one uncontrolled pre-post study](../claims/expectation-value-difficulties-cqs-improvement.md) [+W] — attached 2026-11-20 from Peter Hu et al. (2023), which proposed "Clicker Question Sequence (CQS) on quantum measurement of two-state quantum systems".
- [A revised CQS implemented by a second instructor yielded poorer posttest performance than in the first class, attributed to students' low prior knowledge](../claims/cqs-class-b-worse-posttest-low-prior-knowledge.md) [~W] — attached 2026-11-21 from Paul Justice et al. (2026), which proposed "Addition of angular momentum clicker question sequence (CQS) for upper-level quantum mechanics".
- [Middle school students' clicker scores improve from individual answer to post-discussion answer and to a matched-pair question](../claims/middle-school-clicker-scores-improve-after-peer-discussion.md) [+W] — attached 2026-12-04 from Barth-Cohen et al. (2016), which proposed "Matched-pair clicker question design (Q1, peer discussion, Q1AD, Q2)"; tests this page's relationship.
- [Peer discussion followed by teacher feedback yields larger learning gains than teacher feedback alone in polling-based formative assessment](../claims/peer-discussion-plus-teacher-feedback-largest-gains.md) [+W] — attached 2026-12-06 from François Molin et al. (2021), which proposed "Socrative-based paired isomorphic question protocol for formative assessment in secondary physics".

## Related Elements

- [Class Discussion](class-discussion.md) — the peer discussion phase is a tightly structured, whole-class-simultaneous variant
- [Assessment](assessment.md) — ConcepTests function as ungraded formative assessment embedded in instruction
- [Activation](activation.md) — the initial vote activates prior conceptions, including misconceptions, before instruction addresses them
- [Enhanced multiple-choice (EMC) questions with up to ten answers, graded correctness, and partial credit](enhanced-mc-partial-credit-questions.md)

## Patterns That Use This Element
- [Peer Instruction](../patterns/peer-instruction.md) — the defining pattern: vote → discuss → revote → explain
- [Direct Instruction](../patterns/direct-instruction.md) — ConcepTests can serve as the checks-for-understanding between explanation segments, though their peer-discussion phase departs from the pattern's pure form

## Examples

**[Peer Instruction (Mazur, Harvard Physics)](https://www.per-central.org)** — The original implementation: ConcepTests on mechanics and E&M concepts, with clicker voting and neighbor discussion replacing roughly a third of lecture time.

**[Peer Instruction for Computer Science](https://www.peerinstruction4cs.org)** — Daniel Zingaro and Cynthia Taylor's collection of ConcepTests for CS1/CS2, demonstrating the format transfers beyond physics.

**[Project Galileo / ConcepTest collections](https://galileo.seas.harvard.edu)** — Harvard's curated question banks across physics, chemistry, and biology, with documented misconception-based distractors.
- [Peer Instruction structured questioning sequence: individual answers, convince-your-neighbors discussion, revote, and instructor feedback](../strategies/peer-instruction-questioning-sequence.md)
- [Strengthen misconception remediation by scheduling dissonance-inducing activities before lecture and checking emerging understanding with clickers](../strategies/schedule-dissonance-before-lecture-with-clickers.md)
- [Use concept tests with peer instruction: poll challenging multiple-choice questions, then have students discuss and repoll](../strategies/concept-tests-peer-instruction-improve-conceptual-understanding.md)
- [Use statistical-mode and induce-mode interactive questioning, especially for large classes, rather than passive or simple vote modes](../strategies/statistical-induce-interactive-modes.md)
- [Teach single-quanta experiments by presenting actual data from original sources with clicker-question discussion, omitting extraneous technical details.](../strategies/single-quanta-original-data-clicker-discussion-strategy.md)
- [Integrate concept tests on time dependence of expectation values into lectures with peer discussion](../strategies/concept-tests-peer-discussion-quantum-expectation-values.md)
- [Use sequenced concept tests that address similar concepts in different contexts as peer instruction tools in quantum mechanics lectures](../strategies/sequenced-context-varied-concept-tests-strategy.md)
- [Sequence a demonstration topic as clicker-answered group-discussion questions that build from a conventional device's limits to the superconducting alternative](../strategies/clicker-group-discussion-question-sequence-magnet-teaching.md)
- [Implement multiple-choice question sequences as clicker questions with individual commitment, peer discussion, and instructor-led whole-class discussion at checkpoints](../strategies/clicker-mqs-peer-discussion-implementation.md)
- [Use multiple-choice review questions constructed to guarantee every student engages with a known durable misconception](../strategies/multiple-choice-misconception-exposure-strategy.md)
- [Peer instruction with Concept Questions to surface and resolve conceptual confusions](../strategies/peer-instruction-concept-questions.md)
- [Archive clicker ConcepTest data across semesters to refine and build a core set of effective questions](../strategies/clicker-data-archiving-refine-conceptests.md)

## Key Sources
- Mazur, E. (1997). *Peer instruction: A user's manual.* Prentice Hall.
- Crouch, C. H., & Mazur, E. (2001). Peer instruction: Ten years of experience and results. *American Journal of Physics, 69*(9), 970–977. [doi:10.1119/1.1374249](https://doi.org/10.1119/1.1374249)
- Beatty, I. D., Gerace, W. J., Leonard, W. J., & Dufresne, R. J. (2006). Designing effective questions for classroom response system teaching. *American Journal of Physics, 74*(1), 31–39. [doi:10.1119/1.2121753](https://doi.org/10.1119/1.2121753)
- Smith, M. K., Wood, W. B., Adams, W. K., Wieman, C., Knight, J. K., Guild, N., & Su, T. T. (2009). Why peer discussion improves student performance on in-class concept questions. *Science, 323*(5910), 122–124. [doi:10.1126/science.1165919](https://doi.org/10.1126/science.1165919)