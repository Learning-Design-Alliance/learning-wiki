---
type: design
id: three-stage-ct-kinematics-sequence
title: Three-stage didactic sequence pairing Python free-fall modeling with experimental measurement and individual code interpretation
description: "The pattern is a three-stage sequence: (1) subgroup programming of a free-fall function, testing it, simulating a 3.8 m drop with a 0.05-second time step, and graphing position and velocity; (2) deriving and implement..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: mateo-dutra-2025
    resource: "https://www.google.com/search?q=Code+in+Motion+Integrating+Computational+Thinking+with+Kinematics+Exploration"
    title: "Mateo Dutra, Álvaro Suárez and Arturo C. Martí. (2025). Code in Motion: Integrating Computational Thinking with Kinematics Exploration. https://www.google.com/search?q=Code+in+Motion+Integrating+Computational+Thinking+with+Kinematics+Exploration"
    author: Mateo Dutra, Álvaro Suárez and Arturo C. Martí
---

# Three-stage didactic sequence pairing Python free-fall modeling with experimental measurement and individual code interpretation

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The pattern is a three-stage sequence: (1) subgroup programming of a free-fall function, testing it, simulating a 3.8 m drop with a 0.05-second time step, and graphing position and velocity; (2) deriving and implementing a fall-time formula, then comparing it with the mean of 30 experimental trials; (3) an individual written interpretation of a provided program simulating free fall from 100 m. The final stage "was designed to assess specific CT skills—particularly those related to describing and interpreting code—that had been progressively introduced in prior activities."

## Design Implications

### Context
#### Requirements
- Students need prior foundation in basic kinematics and elementary Python programming covering variables, data types, lists, functions, conditionals, loops, and graphs.
#### Constraints
- Implemented over two 2-hour class sessions within the same week during regular classroom hours, with students from the same school and academic year.

### Target Learners
- K9 students with basic kinematics and elementary Python background

### Learning Goals
- modeling accelerated motion with code
- interpreting and explaining code in physics terms
- comparing theoretical and experimental fall times

### Claims
- [K9 Students Apply Ct Skills Accelerated Motion](../claims/k9-students-apply-ct-skills-accelerated-motion.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Program and simulate free fall** (model): [Simulation](../elements/simulation.md). Subgroups program a free-fall function, test it, simulate a 3.8 m drop with a 0.05-second time step, and graph position and velocity.
2. **Derive and compare fall-time formula** (compare): [Data Analysis](../elements/data-analysis.md). Students derive and implement a fall-time formula, then compare it against the mean of 30 experimental trials.
3. **Interpret provided code** (assess): [Assess performance](../elements/assess-performance.md). Each student individually writes an interpretation of a provided program simulating free fall from 100 m to demonstrate CT skills.

## Related Designs
- 

## Examples
-

## Key Sources
- Mateo Dutra, Álvaro Suárez and Arturo C. Martí. (2025). Code in Motion: Integrating Computational Thinking with Kinematics Exploration. https://www.google.com/search?q=Code+in+Motion+Integrating+Computational+Thinking+with+Kinematics+Exploration
