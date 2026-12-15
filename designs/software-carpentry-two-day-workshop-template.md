---
type: design
id: software-carpentry-two-day-workshop-template
title: "Two-day workshop template: shell, Python/R, version control, and SQL in service of computational competence"
description: "Software Carpentry's core pattern is a two-day workshop with four half-day blocks: the Unix shell, programming in Python or R, version control, and databases with SQL."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: greg-wilson-2013
    resource: "https://arxiv.org/abs/1307.5448"
    title: "Greg Wilson. (2013). Software Carpentry: Lessons Learned. F1000Research draft article (pre-submission). https://arxiv.org/abs/1307.5448"
    author: Greg Wilson
---

# Two-day workshop template: shell, Python/R, version control, and SQL in service of computational competence

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
Software Carpentry's core pattern is a two-day workshop with four half-day blocks: the Unix shell, programming in Python or R, version control, and databases with SQL. The stated aim is not any specific tool but "to teach computational competence", using concrete tools to introduce higher-level concepts "without learners really noticing". Rooms are capped at 40 learners with at least one helper per eight learners, and a pre-assessment questionnaire streams learners by prior experience.

## Design Implications

### Context
#### Requirements
- Volunteer instructors recruited from past participants, plus local helpers during practicals
- A pre-assessment questionnaire to stream learners by prior experience
#### Constraints
- Software setup remains a persistent problem, and the pace of instruction suits some learners poorly
- Content varies widely across workshops, which the author calls a strength but wants to vary on purpose rather than by accident

### Target Learners
- Graduate students and researchers in the physical, life, and social sciences with little practical software training

### Learning Goals
- Program design, task automation, version control, testing, and working with structured data

### Claims
- [Two Day Workshops Retention Satisfaction](../claims/two-day-workshops-retention-satisfaction.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pre-assessment streaming** (stream): [Assess performance](../elements/assess-performance.md). Completes a questionnaire that streams them by prior experience before instruction begins.
2. **Unix shell block** (automate): no wiki element named. Works hands-on through the Unix shell block with helpers during practicals.
3. **Python or R block** (program): no wiki element named. Learns programming in Python or R toward program design and testing.
4. **Version control block** (track changes): no wiki element named. Picks up version control as the third half-day block of the workshop.
5. **Databases and SQL block** (query data): no wiki element named. Works with structured data in the closing databases-with-SQL block.

## Related Designs
- 

## Examples
-

## Key Sources
- Greg Wilson. (2013). Software Carpentry: Lessons Learned. F1000Research draft article (pre-submission). https://arxiv.org/abs/1307.5448
