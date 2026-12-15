---
type: design
id: test-diagnose-remedy-cyclic-learning-model
title: Test-Diagnose-Remedy cyclic learning model
description: The CSTPP is organized around a continuous improvement cycle in which students self-test, receive a diagnosis of subject-specific weaknesses mapped to each item in the question pool, and receive targeted remediation t...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-02
sources:
  - id: fu-yuan-chiu-2014
    resource: "http://www.tojet.net/"
    title: "Fu-Yuan Chiu. (2014). The Application of a Cloud-Based Student, Teacher, and Parent Platform in English as a Foreign Language Education. The Turkish Online Journal of Educational Technology, 13(3), 178-187. http://www.tojet.net/"
    author: Fu-Yuan Chiu
---

# Test-Diagnose-Remedy cyclic learning model

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The CSTPP is organized around a continuous improvement cycle in which students self-test, receive a diagnosis of subject-specific weaknesses mapped to each item in the question pool, and receive targeted remediation through answer explanations and short teaching videos before retesting. As the article states, "The entire learning process involved an uninterrupted cycle of Test, Diagnose, and Remedy, forming a progressive improvement learning process." Stronger students spend less time in the remedy stage and progress at their own pace, while weaker students build confidence by repeatedly addressing weaknesses across cycles.

## Design Implications

### Context
#### Requirements
- a test item pool in which every question corresponds to a subject-specific weakness
- remedial materials such as teaching videos targeted to those weaknesses
#### Constraints
- the model was studied with junior high school EFL learners over a 3-month period

### Target Learners
- junior high school students

### Learning Goals
- English learning progress customized to individual ability
- remediation of specific learning weaknesses

### Claims

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Test** (self-assess): [Self-Testing](../elements/self-testing.md). Students self-test with items from a pool where every question maps to a subject-specific weakness.
2. **Diagnose** (diagnose weaknesses): [Provide Feedback](../elements/provide-feedback.md). Each student receives a diagnosis of subject-specific weaknesses mapped to every item in the question pool.
3. **Remedy** (remediate weaknesses): [Provide guidance](../elements/provide-guidance.md). The student gets targeted remediation through answer explanations and short teaching videos for the diagnosed weaknesses.
4. **Retest** (retest): [Reassessment](../elements/reassessment.md). The student retakes the test and repeats the cycle at their own pace, addressing weaknesses across cycles.

## Related Designs
- 

## Examples
-

## Key Sources
- Fu-Yuan Chiu. (2014). The Application of a Cloud-Based Student, Teacher, and Parent Platform in English as a Foreign Language Education. The Turkish Online Journal of Educational Technology, 13(3), 178-187. http://www.tojet.net/
