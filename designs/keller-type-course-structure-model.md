---
type: design
id: keller-type-course-structure-model
title: "Keller-type course model: content divided into Nu ordered units with Na assessment opportunities and Nc units required for approval"
description: "The article defines a Keller-type course as one whose content is divided into Nu units 'organized in a definite numerical order (1, ..., Nu)', with students required to 'show mastery in each unit before going to the n..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: danilo-t-alves-2022
    resource: "https://arxiv.org/abs/1412.0043"
    title: "Danilo T. Alves, Nelson P. C. de Souza, Silvio C. F. Pereira Filho. (2022). A simple mathematical model underlying Keller's individualized teaching method. https://arxiv.org/abs/1412.0043"
    author: Danilo T. Alves, Nelson P. C. de Souza, Silvio C. F. Pereira Filho
---

# Keller-type course model: content divided into Nu ordered units with Na assessment opportunities and Nc units required for approval

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article defines a Keller-type course as one whose content is divided into Nu units 'organized in a definite numerical order (1, ..., Nu)', with students required to 'show mastery in each unit before going to the next one', a total of Na assessment opportunities, and a minimal number Nc of units to be completed for approval. In typical Keller courses Na is much greater than Nu, whereas in traditional courses Na is approximately equal to Nu. This structural definition underlies the mathematical model of the paper.

## Design Implications

### Context
#### Requirements
- Students must demonstrate mastery of each unit before advancing to the next unit
#### Constraints
- The model assumes no dropping out of the course and that in each opportunity a student tries to pass in just one unit of content

### Target Learners
- higher education students in Keller-type or mastery-learning courses

### Learning Goals
- mastery of sequentially ordered units of course content

### Claims
- 

## Patterns Used
- [Mastery Learning](../patterns/mastery-learning.md): the design's ordered-unit sequence runs the pattern's gate-correct-recheck policy: each unit ends in a criterion-referenced assessment, students who fall short get further opportunities (Na far exceeding Nu) and must show mastery before advancing, with Nc units required for approval

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Study unit** (present content): no wiki element named. Works through the content of the current unit in the definite numerical order.
2. **Attempt assessment** (assess mastery): [Assess performance](../elements/assess-performance.md). Takes an assessment opportunity to try to pass the current unit.
3. **Show mastery to advance** (gate progression): [Mastery Progression](../elements/mastery-progression.md). Demonstrates mastery of the unit before moving to the next one.
4. **Complete required units** (earn approval): no wiki element named. Finishes at least Nc units to qualify for approval of the course.

## Principles Applied
- [Mastery Learning](../principles/mastery-learning.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Danilo T. Alves, Nelson P. C. de Souza, Silvio C. F. Pereira Filho. (2022). A simple mathematical model underlying Keller's individualized teaching method. https://arxiv.org/abs/1412.0043
