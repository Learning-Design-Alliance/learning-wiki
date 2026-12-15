---
type: design
id: lu-c-program-external-course-decision-tree
title: Decision tree used by a curriculum administrator to assess external courses for the Lund C program
description: Based on correspondence with the former program director, the authors constructed a decision tree (Fig.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-10
sources:
  - id: arthur-nijdam-2026
    resource: "https://arxiv.org/abs/2608.05910"
    title: "Arthur Nijdam, Paul Stankovski Wagner, Sara Ramezanian. (2026). CourseGraph: Finding overlaps and differences in Computer Science courses across universities. https://arxiv.org/abs/2608.05910"
    author: Arthur Nijdam, Paul Stankovski Wagner, Sara Ramezanian
---

# Decision tree used by a curriculum administrator to assess external courses for the Lund C program

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
Based on correspondence with the former program director, the authors constructed a decision tree (Fig. 1) capturing how external courses are assessed for the Lund University Information and Communication Engineering (C) program. "Firstly, the program director decides whether a course is within the scope of the C program, or counted as external." External courses are capped at 15 ECTS; in-scope courses are matched to LU equivalents, assigned a level (G1/G2/A), and possibly counted toward one of five specialization tracks. Partial overlap is credited proportionally: "overlap below 20% (less than 1.5 ECTS) is disregarded; overlap between 20% and 66.7% warrants 2–5 ECTS; and overlap exceeding 66.7% (more than 5 ECTS) is treated as full equivalence." CourseGraph targets the content-overlap decisions in this tree.

## Design Implications

### Context
#### Requirements
- A curriculum administrator's decision process and program metadata (levels, specialization tracks) to ground the assessment rules
#### Constraints
- Automatic assignment of course level falls outside the scope of this paper

### Target Learners
- exchange students in the Lund University C program

### Learning Goals
- crediting external courses appropriately toward degree requirements

### Claims

- [In a worked example from real Erasmus+ decisions, some of CourseGraph's nearest-neighbor course mappings matched the program director's and others did not, one plausibly because it ignores differences in learning methods](../claims/coursegraph-mappings-align-with-program-director.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Scope decision** (Classify): [Decision-Making](../elements/decision-making.md). Decide whether the external course falls within the C program's scope or counts as external.
2. **Equivalence matching** (Match): no wiki element named. Match in-scope courses to corresponding Lund University course equivalents.
3. **Level assignment** (Place): no wiki element named. Assign the course a level within the program's G1/G2/A scheme.
4. **Track counting** (Credit): no wiki element named. Possibly count the course toward one of the program's five specialization tracks.
5. **Overlap crediting** (Quantify): no wiki element named. Credit partial content overlap proportionally, from disregard below 20% to full equivalence above 66.7%.

## Related Designs
- 

## Examples
-

## Key Sources
- Arthur Nijdam, Paul Stankovski Wagner, Sara Ramezanian. (2026). CourseGraph: Finding overlaps and differences in Computer Science courses across universities. https://arxiv.org/abs/2608.05910
