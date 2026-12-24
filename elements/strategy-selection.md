---
type: element
id: strategy-selection
title: "Strategy Selection"
description: "Students choose and sequence problem-solving strategies before computing."
canonical: true
status: review
generated:
  by: claude/unspecified
  at: 2026-12-15
---

# Strategy Selection

> **Element** · [All elements](index.md)
> **Evidence** · 17 claims (7 for, 9 mixed, 1 against) · 13 studies (7 causal, 3 associational, 3 design), `q1`–`q3` · 4 of 13 report an effect size · 17 claims rest on one study

## Description

Strategy Selection is the step where students decide how to attack a problem before they compute. They choose one or more approaches, such as drawing a diagram, drawing an analogy to a solved problem, or setting sub-goals. They then put those approaches in order and commit to a plan. In the staged problem-solving heuristic pattern this is the "devise a plan" phase. The output is a plan, not an answer. Computing starts only after the plan exists.

The element works by making a usually hidden decision visible and practicable. The student names the problem's features, lists candidate strategies, picks and orders them, and can say why. A teacher, tutor or system can then inspect and respond to that choice. It sits between understanding the problem and carrying out the solution. It suits any subject where more than one workable approach exists. The sections below are written as design guidance. Where no claim tests a point, the guidance is a proposal.

## Design Implications

### Context

#### Requirements
- Problems must admit more than one reasonable strategy, or at least a choice about what to do first. Otherwise there is nothing to select.
- Students need a repertoire of strategies they have already been taught or shown. No claim here tests selection from strategies students do not yet know. A proposal is to pair this element with [Explicit Instruction of Math Strategies](../principles/explicit-instruction-math-strategies.md) and worked cases beforehand.
- A prompt or template must make the plan explicit, for example a written plan, a ranked list or a verbal rationale. This lets the choice be seen and discussed. This is a proposal.
- Plan-making should be treated as a distinct kind of step from carrying out the plan. This is a proposal for design and for any logging of student work. The related claim is narrower. It shows that [distinguishing steps requiring planning from steps requiring only plan execution](../claims/separate-planning-from-execution-student-model.md) [+M] improved student model fit across three data sets. It does not test separating the two in time or in the student's record.

#### Constraints
- Students often struggle to match strategy to problem. [Log data from MATHia](../claims/mathia-students-hard-to-adapt-strategies.md) [-M] report that students find it hard to adapt their strategies to suit a problem. Unscaffolded selection should not be expected to work well.
- Strategy choice varies across students and tasks. In one intelligent tutoring study, [help-seeking strategy use](../claims/strategy-use-related-to-student-and-exercise.md) [~M] was related to both the student and the exercise, and most students favored one strategy. This concerned help-seeking, not problem-solving plans. As a proposal, expect a similar habit of defaulting to a favorite approach in planning.
- [Adaptivity profiles differ](../claims/four-adaptivity-clusters-subtraction-strategies.md) [~M] among students on subtraction strategies. A single selection prompt is unlikely to suit every learner equally.
- Early plans can be inefficient. In [factoring protocols](../claims/protocol-students-debug-factoring-procedures-part-iii-hardest.md) [~M], most students in both conditions began with the less efficient order of search. By the end of the session nearly all had moved to the more efficient one. Plan quality may therefore take practice to develop.
- Strategy use shifts as problems become familiar. In [multiplication](../claims/retrieval-use-increase-and-extension-multiplication.md) [~M], retrieval came to dominate and extended progressively to harder problems. A selection step may stop being needed on well-practiced problem types.
- Students may choose the easiest option. [Compare-condition students](../claims/comparison-optimizes-ease-not-proximity.md) [~M] more often selected the computationally easiest estimation strategy but did not optimize for proximity. Selection criteria need to be stated, not assumed.

### Target Learners
- Learners who already know several methods but tend to apply one by habit.
- Students in mathematics and physics courses, from elementary arithmetic to undergraduate physics, where the cited studies were run.
- Novices who skip planning and begin calculating at once. A proposal is to give them more scaffolding and prompts.

### Target Learning Goals
- Choose a strategy, or a sequence of strategies, suited to the features of a given problem.
- Justify the choice in terms of goals, problem features and expected difficulty.
- Defer numeric computation until a plan is in place.
- Build flexible, adaptive use of a repertoire of strategies.

### Affordances
- [Explicit Instruction of Math Strategies](../principles/explicit-instruction-math-strategies.md): named strategies and a stated selection routine give students something concrete to choose among.
- [Worked Examples](../principles/worked-examples.md): solved cases supply the analogies and the model plans that students draw on when selecting.
- [Sequencing](../principles/sequencing.md): the element asks students to order strategies, and the order of problems and prompts can support that.
- [Scaffolding](../principles/scaffolding.md): checklists, planning prompts and fading support address the difficulty of adapting strategies.
- [Interleaving](../principles/interleaving.md): mixing problem types forces a fresh choice on each problem instead of repeating the previous method.
- [Productive Failure](../principles/productive-failure.md): trying strategies before instruction can broaden the range of approaches students consider.
- [Adaptive Learning](../principles/adaptive-learning.md): systems can log strategy choices and respond to them.
- [Exploration Tools for Fast Hypothesis Testing](../principles/exploration-tools-fast-hypothesis-testing.md): quick tools let students try a candidate plan cheaply before committing to it.

### Claims
- [Students taught an explicit problem-solving framework](../claims/dp1-rp2-decision-differences.md) [+M] made goal, feature, difficulty and information-planning decisions more than non-framework students. The comparison was of devise-a-plan responses, which matches this element closely. Non-framework students more often focused on a potential solution.
- [An instructor reported](../claims/instructor-reported-deeper-conceptual-understanding.md) [+W] seeing students in an intervention cohort predict potential solutions before calculating, which he had not seen before. This is observation only.
- [A strategy intervention](../claims/intervention-improved-adaptive-use-versus-classmates.md) [+M] improved third graders' adaptive use of strategies relative to untreated classmates.
- [Comparing alternative solution strategies](../claims/comparison-greater-flexibility-estimation.md) [+M] gave greater procedural flexibility in estimation than studying the same strategies one after another. This supports placing strategies side by side when students choose.
- [Interleaved students](../claims/interleaved-improves-standard-algorithm-adaptivity.md) [+M] used the standard written algorithm more adaptively than blocked students.
- [Interleaving also shifted the strategy mix](../claims/interleaved-shifts-subtraction-strategy-distribution.md) [~M]. Interleaved third graders used shortcut strategies more often, and blocked students relied more on the standard algorithm and stepwise strategy.
- In one first-year physics teacher-training course, [students positively valued the Algoritmos-Rayuela strategy](../claims/algoritmos-rayuela-positively-valued-testimonies.md) [+W] for ordering information, orienting the solution steps and making their work comprehensible to a third party. This is student testimony about one strategy, not a test of strategy selection.
- [Instructor observation of exam work](../claims/exam-resolutions-ordered-graphs-postponed-numerics.md) [~M] found resolutions that were ordered, included graphs and postponed numeric substitution to the final stages. This is faculty perception, not coded analysis.
- [Exploration before instruction](../claims/exploration-strategy-variability-encoding.md) [~M] increased the variety of incorrect strategies and improved encoding of problem structure at midtest.
- [Trace data from a touch-based arithmetic tool](../claims/mutat-detects-strategy-selection-place-value.md) [~M] may have detected strategy selection, with place-value use varying across questions. Selection can potentially be observed and assessed.
- No claim in this wiki tests the full select-and-sequence step as a stand-alone element. The guidance above that goes beyond these claims is a proposal.

## Related Elements
- [Problem Solving](../elements/problem-solving.md): the broader activity that strategy selection sits inside.
- [Polya Method: six-step verbal problem strategy](../elements/polya-method-six-step-verbal-problem-strategy.md): a heuristic with an explicit planning step.
- [Math Story Chart](../elements/math-story-chart-four-step.md): an organizer that structures word-problem work before solving.
- [MATHia strategy-choice problems](../elements/mathia-strategy-choice-problems.md): problems where students select between independently taught strategies.
- [Example Problem Pairs](../elements/example-problem-pairs.md): paired solved cases that support analogy and comparison of strategies.
- [Cognitive Strategies](../elements/cognitive-strategies.md): the strategy repertoire students choose from.
- [Structured Questioning](../elements/structured-questioning.md): prompts that can elicit and probe the reasons for a plan.
- [Problem Presentation](../elements/problem-presentation.md): how a problem is framed affects which strategies look suitable.
- [Solution-step difficulty levels for simultaneous equations](../elements/solution-step-task-difficulty-levels-for-simultaneous-equations.md): a way to grade the difficulty of problems that call for a choice of approach.

## Examples
- Patterns that use this element are listed in the reverse index.

## Key Sources
- Menchón, R. E., Luna, S. H., Fourty, A. & Navone, H. D. (2025). Algoritmos de Resolución de Problemas como disparadores de procesos de carácter compensatorio y de reconstrucción de saberes previos. Propuestas de enseñanza – EJE 5 (Presentación: 10/06/2024). No DOI or URL printed in the article text. Originally published 2024. [doi:10.48550/arXiv.2502.13774](https://doi.org/10.48550/arXiv.2502.13774)
- Star 2009
- Kelly Miller, Olivia Miller, Georgia Lawrence. (2026). Teaching Problem Solving in Undergraduate Physics Courses: An Endorsement for Deliberate Practice. Originally published 2025. [doi:10.1103/7pqt-gd9c](https://doi.org/10.1103/7pqt-gd9c)
- DeCaro, M. S., & Rittle-Johnson, B. (2012). Exploring mathematics problems prepares children to learn from instruction. Journal of Experimental Child Psychology, 113, 552-568. https://doi.org/10.1016/j.jecp.2012.06.009
- Nemeth L, Werker K, Arend J, Vogel S and Lipowsky F (2019). Interleaved Learning in Elementary School Mathematics: Effects on the Flexible and Adaptive Use of Subtraction Strategies. Front. Psychol. 10:86. https://doi.org/10.3389/fpsyg.2019.00086
- Michael E. Robbins, Guillaume M. Laurent, Eric W. Burkholder. (2025). Evaluation of a deliberate-practice informed supplemental intervention in graduate Quantum Mechanics. [doi:10.48550/arXiv.2508.09917](https://doi.org/10.48550/arXiv.2508.09917)
- Aiso Heinze, Julia Arend, Meike Gruessing, Frank Lipowsky. (2018). Instructional approaches to foster third graders' adaptive use of strategies: an experimental study on the effects of two learning environments on multi-digit addition and subtraction. Instr Sci 46:869–891. https://doi.org/10.1007/s11251-018-9457-1
- Magar, A.T., Fancsali, S.E., Rus, V., Murphy, A., Ritter, S., Venugopal, D. (2025). Analyzing Strategies in MATHia with BERT. In: Artificial Intelligence in Education. AIED 2025. Springer, Cham. https://doi.org/10.1007/978-3-031-98465-5_15
- Adesina, A., Stone, R., Batmaz, F., & Jones, I. (2014). Touch Arithmetic: A process‐based Computer‐Aided Assessment approach for capture of problem solving steps in the context of elementary mathematics. https://doi.org/10.1016/j.compedu.2014.06.015
- Xinming Zhu and Herbert A. Simon. (1987). Learning Mathematics From Examples and by Doing. Cognition and Instruction, 4(3), 137-166. https://www.jstor.org/stable/3233583
- Lemaire, P., & Siegler, R. S. (1995). Four Aspects of Strategic Change: Contributions to Children's Learning of Multiplication. Journal of Experimental Psychology: General, 124(1), 83-97. https://doi.org/10.1037/0096-3445.124.1.83
- Stamper, J.C., Koedinger, K.R. (2011). Human-Machine Student Model Discovery and Improvement Using DataShop. In: Biswas, G., Bull, S., Kay, J., Mitrovic, A. (eds) Artificial Intelligence in Education. AIED 2011. Lecture Notes in Computer Science, vol 6738. Springer, Berlin, Heidelberg. https://doi.org/10.1007/978-3-642-21869-9_46
