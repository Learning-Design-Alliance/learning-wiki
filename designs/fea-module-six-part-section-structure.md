---
type: design
id: fea-module-six-part-section-structure
title: Six-part section structure for FEA-based experiential learning modules
description: "Each section of the FEA-based learning module followed a fixed internal structure of six sub-sections: \"Educational objective, Problem description and objective analysis, Mathematical equation, General steps of the FE..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-09-26
sources:
  - id: widiastuti-2018
    title: "Widiastuti, I. & Budiyanto, C. W. (2018). Applying an Experiential Learning Cycle with the Aid of Finite Element Analysis in Engineering Education. Journal of Turkish Science Education."
    author: "Widiastuti, I. & Budiyanto, C. W"
---

# Six-part section structure for FEA-based experiential learning modules

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
Each section of the FEA-based learning module followed a fixed internal structure of six sub-sections: "Educational objective, Problem description and objective analysis, Mathematical equation, General steps of the FE analysis, Comparison of analytical and numerical analysis, Summary and discussion". This structure pairs the mathematical formulation with numerical verification, supporting the cycle's movement from concrete experience to abstract conceptualization.

## Design Implications

### Context
#### Requirements
- A commercial FEA package must be available; problems should be verifiable against analytical solutions
#### Constraints
- The pattern was designed for a lecture-and-tutorial course without laboratory facility

### Target Learners
- undergraduate mechanical engineering education students

### Target Goals
- connecting mathematical equations of heat transfer to numerical solutions

### Claims
- 

## Related Patterns

- [Six-step engineering design process as the teaching and learning sequence](engineering-design-six-step-ict-sequence.md)
- [Weekly dance-first-then-physics cycle with dual experimental and experiential records](dance-first-physics-weekly-cycle-dual-record.md)
- [Performance-objective-driven curriculum pattern pairing each stated objective with matched student activities](objective-activity-matched-curriculum-guide-pattern.md)
- [Blended off-the-job and on-the-job module structure for supervisor training](off-job-on-job-module-blend.md)

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Educational objective** (orients): no wiki element named. States the educational objective the section targets.
2. **Problem description** (poses problem): [Problem Presentation](../elements/problem-presentation.md). Describes the heat transfer problem and analyses its objective.
3. **Mathematical equation** (formulates): no wiki element named. Presents the mathematical equation governing the problem.
4. **FE analysis steps** (guides procedure): [Procedural Information](../elements/procedural-information.md). Walks learners through the general steps of the FE analysis in the commercial FEA package.
5. **Comparison** (verifies): [Comparing Cases](../elements/comparing-cases.md). Compares the analytical and numerical analyses to verify the FEA result.
6. **Summary and discussion** (consolidates): no wiki element named. Closes the section with a summary and discussion of the findings.

## Principles Applied
- [Experiential Learning](../principles/experiential-learning.md)

## Examples

- [Predictability: Environment & Structure](../strategies/predictability-environment-structure.md)
- [ANSYS Workbench commercial FEA software as a learning aid for heat transfer concepts](../products/ansys-workbench.md)

## Key Sources
- Widiastuti, I. & Budiyanto, C. W. (2018). Applying an Experiential Learning Cycle with the Aid of Finite Element Analysis in Engineering Education. Journal of Turkish Science Education. https://eric.ed.gov/?id=EJ1313777
