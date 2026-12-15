---
type: design
id: olm-mastery-learning-module-design
title: Online learning module (OLM) with embedded pre- and post-learning mastery assessment
description: "An OLM pairs an assessment component with an instructional component: \"Each OLM consisted of an instructional component (IC) and an assessment component (AC)\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-18
sources:
  - id: zhongzhou-chen-and-matthew-guthrie-2017
    resource: "https://eric.ed.gov/?q=%22Measuring+the+Effectiveness+of+Learning+Resources%22"
    title: "Zhongzhou Chen and Matthew Guthrie. (2017). Measuring the Effectiveness of Learning Resources Via Student Interaction with Online Learning Modules. https://eric.ed.gov/?q=%22Measuring+the+Effectiveness+of+Learning+Resources%22"
    author: Zhongzhou Chen and Matthew Guthrie
---

# Online learning module (OLM) with embedded pre- and post-learning mastery assessment

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
An OLM pairs an assessment component with an instructional component: "Each OLM consisted of an instructional component (IC) and an assessment component (AC)". Students must attempt a short 1-2 problem quiz before the instructional resources unlock, may study optional text, figures, and practice problems with immediate feedback, and can retry isomorphic problem sets differing only by surface features, passing on any attempt for full credit. In this study 10 such modules covered mechanical energy.

## Design Implications

### Context
#### Requirements
- An online platform that logs time-stamped events and can lock the instructional component during assessment attempts; the study hosted modules on the open-source Obojobo platform and assigned them via Canvas
#### Constraints
- Due to platform limitations at the time of the study, students could access the next module after making only the first attempt on the current module's assessment, though they were not informed of this setting

### Target Learners
- college students in calculus-based introductory physics

### Learning Goals
- conceptual understanding of mechanical energy and solving mechanical energy problems

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pre-learning quiz** (pretest gate): [Quizzes](../elements/quizzes.md). Attempt a short 1-2 problem quiz that must be completed before the instructional resources unlock.
2. **Study instructional component** (instruct): [Immediate Feedback](../elements/immediate-feedback.md). Study optional text, figures, and practice problems that give immediate feedback.
3. **Post-learning mastery assessment** (assess mastery): [Assess performance](../elements/assess-performance.md). Attempt problem sets and retry isomorphic versions differing only by surface features until passing for full credit.

## Related Designs
- 

## Examples
-

## Key Sources
- Zhongzhou Chen and Matthew Guthrie. (2017). Measuring the Effectiveness of Learning Resources Via Student Interaction with Online Learning Modules. https://eric.ed.gov/?q=%22Measuring+the+Effectiveness+of+Learning+Resources%22
