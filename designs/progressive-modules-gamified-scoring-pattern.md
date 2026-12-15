---
type: design
id: progressive-modules-gamified-scoring-pattern
title: Progressive training modules with gamified scoring from basic target practice to full procedure simulation
description: "The simulator structures practice as progressive difficulty: training begins with basic target practice and advances to complete procedure simulation with placental models, with five target boards that increase in dif..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-06
sources:
  - id: windrim-catherine-2025
    resource: "https://doi.org/10.1002/pd.6807"
    title: "Windrim Catherine, Charleson Colin, Gualdron David Rojas, Quevedo Alvaro, Gotha Lara, Van Mieghem Tim, Ryan Greg, Windrim Rory. (2025). Virtual Reality Simulation in Teaching Fetoscopic Laser Placental Photocoagulation in Twin‐To‐Twin Transfusion Syndrome. Prenatal Diagnosis. https://doi.org/10.1002/pd.6807"
    author: Windrim Catherine, Charleson Colin, Gualdron David Rojas, Quevedo Alvaro, Gotha Lara, Van Mieghem Tim, Ryan Greg, Windrim Rory
---

# Progressive training modules with gamified scoring from basic target practice to full procedure simulation

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The simulator structures practice as progressive difficulty: training begins with basic target practice and advances to complete procedure simulation with placental models, with five target boards that increase in difficulty. Each level measures accuracy and time to produce an overall score and grade, and a persistent leaderboard "records and displays top scores across users, introducing an element of competitive motivation within the educational framework". Hidden assessment points enable objective evaluation of procedural competency.

## Design Implications

### Context
#### Requirements
- procedure time and accuracy metrics feeding a weighted scoring algorithm
- an educator to interpret performance data for competency determination
#### Constraints
- the automated assessment of definitive procedural competency is not yet fully integrated

### Target Learners
- fetal therapy fellows
- maternal-fetal medicine specialists

### Learning Goals
- laser targeting accuracy
- procedural timing
- technical skill in fetoscopic laser surgery

### Claims
- [Vr Ttts Simulator Strong Positive Validation](../claims/vr-ttts-simulator-strong-positive-validation.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Basic target practice** (build fluency): [Part-task practice](../elements/part-task-practice.md). Begins training with basic target practice to build laser targeting accuracy.
2. **Increasingly difficult target boards** (ramp difficulty): [Simple-to-complex sequencing](../elements/simple-to-complex-sequencing.md). Advances through five target boards that increase in difficulty.
3. **Scored levels** (measure performance): [Assessment Mechanic](../elements/assessment-mechanic.md). Each level measures accuracy and time to produce an overall score and grade.
4. **Leaderboard standing** (motivate competition): no wiki element named. A persistent leaderboard records and displays top scores across users to introduce competitive motivation.
5. **Full procedure simulation** (integrate skills): [Simulation](../elements/simulation.md). Advances to complete procedure simulation with placental models.
6. **Hidden competency assessment** (evaluate competency): [Assess performance](../elements/assess-performance.md). Hidden assessment points enable objective evaluation of procedural competency.

## Principles Applied
- [Gamification](../principles/gamification.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Windrim Catherine, Charleson Colin, Gualdron David Rojas, Quevedo Alvaro, Gotha Lara, Van Mieghem Tim, Ryan Greg, Windrim Rory. (2025). Virtual Reality Simulation in Teaching Fetoscopic Laser Placental Photocoagulation in Twin‐To‐Twin Transfusion Syndrome. Prenatal Diagnosis. https://doi.org/10.1002/pd.6807
