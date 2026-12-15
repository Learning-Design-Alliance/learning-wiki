---
type: design
id: sequenced-prerequisite-tutorial-progression
title: Sequenced tutorial progression in which each alignment skill builds on previously mastered skills
description: "The eight tutorials form a deliberate skill ladder: each tutorial lists explicit prerequisites drawn from earlier tutorials, and each ends with a \"What is next?\" section pointing to the tutorials its final setup enables."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: glen-d-gillen-2024
    resource: "https://digitalcommons.calpoly.edu"
    title: "Glen D. Gillen. (2024). Laser Laboratory Beam Alignment Skills: Course Package. California Polytechnic State University, San Luis Obispo. https://digitalcommons.calpoly.edu"
    author: Glen D. Gillen
---

# Sequenced tutorial progression in which each alignment skill builds on previously mastered skills

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The eight tutorials form a deliberate skill ladder: each tutorial lists explicit prerequisites drawn from earlier tutorials, and each ends with a "What is next?" section pointing to the tutorials its final setup enables. Tutorial 3 states plainly that "The prerequisite for this tutorial is the successful completion of Tutorial 2." This chaining lets complex skills such as aligning a second laser along an established beam path be decomposed into previously mastered components like establishing a bolt-hole line, inserting mirrors, and walking a beam.

## Design Implications

### Context
#### Requirements
- Tutorials must be completed in order, or the student must independently verify the prerequisite skill (e.g., that the beam already follows a bolt-hole line)
#### Constraints
- Later tutorials assume the final setup of specified earlier tutorials as their initial setup

### Target Learners
- novice optics laboratory students

### Learning Goals
- progressive mastery of optical alignment skills from basic to advanced

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Master the prerequisite tutorial** (gate): [Mastery Progression](../elements/mastery-progression.md). Completes the earlier tutorial whose skills the next tutorial requires before being allowed to advance.
2. **Verify the prerequisite skill** (confirm readiness): [Self-Assessment](../elements/self-assessment.md). Independently checks the prior skill, e.g., that the beam already follows a bolt-hole line, if tutorials were not completed in order.
3. **Run the tutorial from the inherited setup** (practice): no wiki element named. Carries out the alignment tutorial beginning from the final setup left by the specified earlier tutorials.
4. **Follow the "What is next?" pointer** (navigate onward): [Hypertext Navigation](../elements/hypertext-navigation.md). Uses the end-of-tutorial pointers to continue to the tutorials that the final setup enables.
5. **Climb the skill ladder** (sequence): [Simple-to-complex sequencing](../elements/simple-to-complex-sequencing.md). Progresses from basic to advanced alignment as each complex skill decomposes into previously mastered components.

## Principles Applied
- [Sequencing](../principles/sequencing.md)

## Related Designs

- [Directed-graph navigation and transitive-reduction ordering of tutorials as a mastery path](plumed-tutorials-directed-graph-navigation.md)

## Examples
-

## Key Sources
- Glen D. Gillen. (2024). Laser Laboratory Beam Alignment Skills: Course Package. California Polytechnic State University, San Luis Obispo. https://digitalcommons.calpoly.edu
