---
type: design
id: problem-led-lecture-lab-integration
title: "Well-structured PS course design pattern: problem-led lectures integrated with guided practice labs"
description: "The experimental course design pattern organizes each weekly unit around a well-defined programming problem: lectures open with the problem, review prerequisite knowledge, present conceptual models (flowcharts plus ps..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-01
sources:
  - id: uysal-2014
    resource: "https://doi.org/10.30935/cedtech/6125"
    title: "Uysal, M. P. (2014). Improving First Computer Programming Experiences: The Case of Adapting a Web-Supported and Well-Structured Problem-Solving Method to a Traditional Course. Contemporary Educational Technology, 5(3), 198-217. https://doi.org/10.30935/cedtech/6125"
    author: "Uysal, M. P."
---

# Well-structured PS course design pattern: problem-led lectures integrated with guided practice labs

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The experimental course design pattern organizes each weekly unit around a well-defined programming problem: lectures open with the problem, review prerequisite knowledge, present conceptual models (flowcharts plus pseudo codes) and worked examples, while labs provide varied practice problems, support for searching different solutions (analogical problems, recalling prior programs, breaking problems into sub-problems), and reflection on effective solutions. This integrated lectures and labs "to model CP as a form of well -structured PS process with its required activities".

## Design Implications

### Context
#### Requirements
- Instructors trained to guide PS activities and provide just-in-time support
- A web-based tool presenting practice problems, worked examples and conceptual models
#### Constraints
- Effects were observed with military undergraduate novices on campus; the authors state the findings "may not be widely generalized"

### Target Learners
- first-year undergraduate novice programmers in engineering disciplines

### Learning Goals
- well-structured problem-solving skills
- C programming performance

### Claims
- [Ps Instruction Higher Cp Achievement](../claims/ps-instruction-higher-cp-achievement.md) [+M]
- [Ps Instruction Improved Psi Perceptions](../claims/ps-instruction-improved-psi-perceptions.md) [+M]

## Patterns Used
- [Problem-Based Learning](../patterns/problem-based-learning.md): structuring each weekly unit problem-first: lectures open with a well-defined programming problem, review what novices already know, then follow with explicit instruction (conceptual models, worked examples) and guided practice labs, judging units on individual achievement

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Problem opener** (anchor): [Problem Presentation](../elements/problem-presentation.md). Opens each weekly unit's lecture with a well-defined programming problem.
2. **Prior-knowledge review** (activate): no wiki element named. Reviews the prerequisite knowledge novices already bring to the unit.
3. **Conceptual models** (explain): [Conceptual Overviews](../elements/conceptual-overviews.md). Presents conceptual models of the solution process as flowcharts plus pseudo codes.
4. **Worked examples** (model): [Worked Examples](../elements/worked-examples.md). Has novices study worked examples within explicit instruction before attempting problems.
5. **Guided practice lab** (practice): [Guided Practice](../elements/guided-practice.md). Works varied practice problems in labs with instructor support.
6. **Solution search** (scaffold): [Problem Solving](../elements/problem-solving.md). Searches different solutions via analogical problems, recalling prior programs, and breaking problems into sub-problems.
7. **Solution reflection** (reflect): no wiki element named. Reflects on what makes solutions effective.
8. **Unit judgment** (assess): [Summative Assessment](../elements/summative-assessment.md). Judges each weekly unit on individual achievement.

## Principles Applied
- [Problem-based Learning](../principles/problem-based-learning.md)

## Related Designs

- [CIS 102Q Problem Solving Using LEGO Robotics service-learning course with four cooperative labs](cis102q-lego-robotics-service-learning-course.md)
- [PBL course structure with weekly problem situations, small-group problem-solving plans, and end-of-week solution presentations](pbl-weekly-problem-cycle-small-groups.md)

## Examples
-

## Key Sources
- Uysal, M. P. (2014). Improving First Computer Programming Experiences: The Case of Adapting a Web-Supported and Well-Structured Problem-Solving Method to a Traditional Course. Contemporary Educational Technology, 5(3), 198-217. https://doi.org/10.30935/cedtech/6125
