---
type: design
id: bkt-individualized-mastery-learning
title: Individualized mastery learning implemented via Bayesian Knowledge Tracing in the Cognitive Tutor
description: "Mastery learning, in which \"students are asked to master one topic before proceeding to the next topic\", is presented as the most common form of adaptation in adaptive educational systems and the one with the stronges..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-12
sources:
  - id: steve-ritter-2016
    resource: "https://doi.org/10.1145/2876034.2876039"
    title: "Steve Ritter, Michael Yudelson, Stephen E. Fancsali, Susan R. Berman. (2016). How Mastery Learning Works at Scale. L@S 2016, Edinburgh, UK. https://doi.org/10.1145/2876034.2876039"
    author: Steve Ritter, Michael Yudelson, Stephen E. Fancsali, Susan R. Berman
---

# Individualized mastery learning implemented via Bayesian Knowledge Tracing in the Cognitive Tutor

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 associational), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
Mastery learning, in which "students are asked to master one topic before proceeding to the next topic", is presented as the most common form of adaptation in adaptive educational systems and the one with the strongest base of research evidence. Computers implement it at a fine-grained "knowledge component" level "using techniques like Bayesian Knowledge Tracing (BKT; Corbett and Anderson, 1995)", enabling each student to move at his or her own pace. In the Cognitive Tutor, students "complete problems within the section until they are judged (by BKT) to have mastered each knowledge" component, at which time they automatically advance.

## Design Implications

### Context
#### Requirements
- Mastery must be evaluated at the knowledge-component level, with students completing problems until they are judged to have mastered each component before moving to the next section, unit or module
#### Constraints
- Teachers (and, in some cases, students) have some ability to override strict mastery learning prescriptions

### Target Learners
- middle school and high school mathematics students

### Learning Goals
- mastering mathematics knowledge components before advancing to new topics

### Claims
- [Mastery Following Classes Master More Sections Per Hour](../claims/mastery-following-classes-master-more-sections-per-hour.md) [+M]

## Patterns Used
- [Mastery Learning](../patterns/mastery-learning.md): running its Cognitive Tutor sequence as a per-knowledge-component mastery gate, in which students keep completing problems until BKT judges each component mastered and they automatically advance to the next section

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Practice problems** (practice): [Drill & Practice](../elements/drill-practice.md). Complete problems within the current section until each knowledge component is mastered.
2. **Mastery judgment** (assess): [Assess performance](../elements/assess-performance.md). Bayesian Knowledge Tracing judges whether each knowledge component has been mastered.
3. **Automatic advance** (progression): [Mastery Progression](../elements/mastery-progression.md). Move on automatically to the next section, unit or module.

## Principles Applied
- [Mastery Learning](../principles/mastery-learning.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Steve Ritter, Michael Yudelson, Stephen E. Fancsali, Susan R. Berman. (2016). How Mastery Learning Works at Scale. L@S 2016, Edinburgh, UK. https://doi.org/10.1145/2876034.2876039
