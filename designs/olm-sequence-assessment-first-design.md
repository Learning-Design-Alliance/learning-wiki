---
type: design
id: olm-sequence-assessment-first-design
title: Online learning module (OLM) sequence with assessment-first design on the Obojobo platform
description: The OLM sequence is the instructional and measurement artifact of this research program, implemented on the open source Obojobo platform.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-18
sources:
  - id: kyle-m-whitcomb-2020
    resource: "https://arxiv.org/abs/2007.15051"
    title: "Kyle M. Whitcomb, Matthew W. Guthrie, Chandralekha Singh, and Zhongzhou Chen. (2020). Toward more accurate measurement of the impact of online instructional design on students' ability to transfer physics problem-solving skills. https://arxiv.org/abs/2007.15051"
    author: Kyle M. Whitcomb, Matthew W. Guthrie, Chandralekha Singh, and Zhongzhou Chen
---

# Online learning module (OLM) sequence with assessment-first design on the Obojobo platform

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The OLM sequence is the instructional and measurement artifact of this research program, implemented on the open source Obojobo platform. Each module pairs an assessment component with an instructional component: "Students have 5 attempts on the AC, which contains 1-2 multiple-choice problems, and must make at least one attempt before being allowed to access the IC." In a sequence, the required first attempt on each subsequent module assesses transfer of learning from the previous module's instruction.

## Design Implications

### Context
#### Requirements
- Students must make at least one attempt on the assessment component before being allowed to access the instructional component
- A student must either pass or use up all five attempts on the AC before being allowed to access the next module
#### Constraints
- Accurate transfer measurement holds only for the sub-population of students who did not frequently make brief submissions on their initial attempts; for those who did, the design provides an upper bound on transfer ability

### Target Learners
- introductory-level calculus-based physics students at UCF completing OLM sequences as homework

### Learning Goals
- transfer of physics problem-solving skills to slightly different contexts
- learning to solve specific problem types from online tutorials

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **First AC attempt** (pretest): [Assess performance](../elements/assess-performance.md). Makes at least one attempt on the module's 1-2 multiple-choice assessment component before any instruction is unlocked.
2. **Instructional component** (instruct): no wiki element named. Studies the module's instructional component once the required first attempt has been made.
3. **Pass or exhaust attempts** (gate): [Mastery Progression](../elements/mastery-progression.md). Keeps attempting the AC until passing or using up all five attempts, which unlocks the next module.
4. **Next module's first attempt** (measure transfer): [Transfer Tasks](../elements/transfer-tasks.md). Takes the next module's required first attempt, which assesses transfer of learning from the previous module's instruction.

## Related Designs
- 

## Examples
-

## Key Sources
- Kyle M. Whitcomb, Matthew W. Guthrie, Chandralekha Singh, and Zhongzhou Chen. (2020). Toward more accurate measurement of the impact of online instructional design on students' ability to transfer physics problem-solving skills. https://arxiv.org/abs/2007.15051
