---
type: design
id: jonassen-well-structured-ps-model
title: "Jonassen's Instructional Design Model for Well-Structured Problems (seven-step sequence)"
description: "The article adopts Jonassen's (1997) \"Instructional Design Model for Well-Structured Problems\" as the design theory for the experimental treatment."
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

# Jonassen's Instructional Design Model for Well-Structured Problems (seven-step sequence)

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article adopts Jonassen's (1997) "Instructional Design Model for Well-Structured Problems" as the design theory for the experimental treatment. It prescribes a seven-step sequence: "Step-1: Presenting the problem", reviewing concepts, rules and principles, presenting conceptual models of the CP domain, presenting worked examples, presenting practice problems, supporting the search for different solutions, and reflecting on problem states and solutions. In the study the first four steps ran in lectures and the next three in lab hours, modeling CP as a well-structured PS process.

## Design Implications

### Context
#### Requirements
- Well-defined programming problems with preferred or prescribed solutions, since well-structured problems "require application of finite number of rules, principles and concepts"
- Instructor training in conducting PS-based course activities
#### Constraints
- The study applied the model only to well-structured problems; "the problems used in this study did not include ill-structured problems"

### Target Learners
- first-year undergraduate novice programmers

### Learning Goals
- problem-solving skills
- C programming knowledge and skills

### Claims
- [Ps Instruction Higher Cp Achievement](../claims/ps-instruction-higher-cp-achievement.md) [+M]
- [Ps Instruction Improved Psi Perceptions](../claims/ps-instruction-improved-psi-perceptions.md) [+M]

## Patterns Used
- [Direct Instruction](../patterns/direct-instruction.md): The seven-step sequence runs an explicit-teaching cycle in its setting: lectures review rules and concepts, present conceptual models and worked examples (explain and model), then practice problems with instructor support (guided practice), before lab hours hand over to students searching for their own solutions and reflecting on unaided work

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Present the problem** (orient): [Problem Presentation](../elements/problem-presentation.md). Open each cycle by presenting a well-defined programming problem for learners to solve.
2. **Review concepts and rules** (activate): [Direct instruction](../elements/direct-instruction.md). Review the relevant concepts, rules and principles in lecture before problem-solving work begins.
3. **Present conceptual models** (explain): [Conceptual Overviews](../elements/conceptual-overviews.md). Present conceptual models of the C programming domain to structure the material.
4. **Study worked examples** (model): [Worked Examples](../elements/worked-examples.md). Show complete worked solutions so novices can observe expert performance before attempting problems.
5. **Practice problems** (apply): [Practice](../elements/practice.md). Have learners work practice problems in lab hours with instructor support available.
6. **Search for solutions** (generate): no wiki element named. Support learners as they search for different solutions to the problem.
7. **Reflect on solutions** (consolidate): no wiki element named. Have learners reflect on the problem states they passed through and the solutions reached.

## Principles Applied
- [Direct Instruction](../principles/direct-instruction.md)

## Related Designs

- [Instructional root-cause analysis fishbone diagram for diagnosing the CP course](instructional-root-cause-analysis-fishbone.md)

## Examples
-

## Key Sources
- Uysal, M. P. (2014). Improving First Computer Programming Experiences: The Case of Adapting a Web-Supported and Well-Structured Problem-Solving Method to a Traditional Course. Contemporary Educational Technology, 5(3), 198-217. https://doi.org/10.30935/cedtech/6125
