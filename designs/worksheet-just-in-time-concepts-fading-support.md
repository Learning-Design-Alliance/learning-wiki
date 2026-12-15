---
type: design
id: worksheet-just-in-time-concepts-fading-support
title: Worksheet-driven problem sequence with just-in-time concepts and fading support
description: This instructional pattern sequences learning as worksheets, each describing a simulated problem to solve in Alice, with concepts introduced only when needed and teacher support progressively withdrawn.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-02
sources:
  - id: costa-and-miranda-2019
    resource: "https://doi.org/10.15388/infedu.2019.01"
    title: "Costa, J. M., & Miranda, G. L. (2019). Using Alice Software with 4C-ID Model: Effects in Programming Knowledge and Logical Reasoning. Informatics in Education, 18(1), 1-15. https://doi.org/10.15388/infedu.2019.01"
    author: "Costa, J. M., & Miranda, G. L"
---

# Worksheet-driven problem sequence with just-in-time concepts and fading support

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 mixed) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
This instructional pattern sequences learning as worksheets, each describing a simulated problem to solve in Alice, with concepts introduced only when needed and teacher support progressively withdrawn. "Each worksheet had a few concepts which would only be approached in the moment in which they would be necessary to the resolution of the problem." After the first problems, "the students solved new problems in which they would have to use the previous concepts but relying on less support by the teacher", culminating in a challenge solved without any help. Students demonstrating autonomy were invited to explore other approaches, while others continued with heavy teacher support until prepared for the next problems.

## Design Implications

### Context
#### Requirements
- The same teacher tutors the sequence and provides individualized cognitive and corrective feedback during worksheet resolution
#### Constraints
- 

### Target Learners
- secondary vocational education students without prior programming experience

### Learning Goals
- initial programming concepts such as variables, selection and repetition structures, sub-programming, and operations

### Claims
- [Post-test programming scores after Alice with 4C-ID, adjusted for ECDL logical reasoning, did not differ significantly between a very-low-SES school group with more grade retentions and an intermediate-SES school group (n = 14)](../claims/alice-4cid-programming-gains-no-ses-difference.md) [~W]

## Patterns Used
- [4C/ID (Four-Component Instructional Design)](../patterns/4cid-four-component-instructional-design.md): organizing the Alice programming sequence as simple-to-complex whole-problem worksheets with just-in-time concept introduction and teacher support that fades to an unaided challenge task

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Worksheet problem** (Engage): [Problem Scenario](../elements/problem-scenario.md). Tackle a worksheet describing a simulated problem to solve in Alice.
2. **Just-in-time concepts** (Introduce): [Just-in-Time Information](../elements/just-in-time-information.md). Meet each concept only at the moment it is necessary to resolve the problem.
3. **Tutored resolution** (Coach): [Provide Feedback](../elements/provide-feedback.md). Work through the worksheet with individualized cognitive and corrective feedback from the same teacher.
4. **Fading-support problems** (Fade support): [Fading](../elements/fading.md). Solve new problems reusing the previous concepts while relying on less support by the teacher.
5. **Unaided challenge** (Consolidate): [Practice](../elements/practice.md). Complete the culminating challenge task without any help.
6. **Branch by autonomy** (Differentiate): no wiki element named. Explore other approaches once demonstrating autonomy, while others continue with heavy teacher support until prepared.

## Related Designs
- 

## Examples
-

## Key Sources
- Costa, J. M., & Miranda, G. L. (2019). Using Alice Software with 4C-ID Model: Effects in Programming Knowledge and Logical Reasoning. Informatics in Education, 18(1), 1-15. https://doi.org/10.15388/infedu.2019.01
