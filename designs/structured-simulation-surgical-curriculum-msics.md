---
type: design
id: structured-simulation-surgical-curriculum-msics
title: Structured simulation-based surgical curriculum combining self-study, classroom instruction, dry-lab, simulator practice and live surgery
description: The experimental curriculum is a structured, reproducible training program for scleral tunnel construction that sequences self-study using an eBook, instructor-led classroom instruction, hands-on dry-lab activities, t...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-08
sources:
  - id: nair-akshay-gopinathan-et-al-2021
    resource: "https://doi.org/10.1038/s41598-021-90410-4"
    title: "Nair Akshay Gopinathan et al. (2021). Effectiveness of simulation-based training for manual small incision cataract surgery among novice surgeons: a randomized controlled trial. Scientific Reports. https://doi.org/10.1038/s41598-021-90410-4"
    author: Nair Akshay Gopinathan et al
---

# Structured simulation-based surgical curriculum combining self-study, classroom instruction, dry-lab, simulator practice and live surgery

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (3 for) · 2 studies (1 causal, 1 design), `q1`–`q2` · 0 of 2 report an effect size · 3 claims rest on one study

## Description
The experimental curriculum is a structured, reproducible training program for scleral tunnel construction that sequences self-study using an eBook, instructor-led classroom instruction, hands-on dry-lab activities, training with the HelpMeSee Eye Surgery Simulator, and a live surgery phase. It spanned 6 days (35 h total), of which 80% of the time was dedicated to hands-on training on the simulator. During live surgery, a HelpMeSee surgeon was physically present in the operating room solely as an observer for the first 20 procedures.

## Design Implications

### Context
#### Requirements
- Trainees allowed time off from clinical responsibilities to attend the simulation-based training phase
- Instructor assessment of competence in individual tasks before progression
#### Constraints
- The article states the curriculum was evaluated in three highly specialized tertiary eye care centres, so the observed effect is not necessarily applicable to trainees across all training institutions

### Target Learners
- novice ophthalmology residents within 3 months of matriculation

### Learning Goals
- safe and efficient scleral tunnel construction in MSICS

### Claims

- [Simulation Training Reduced Major Errors Significantly](../claims/simulation-training-reduced-major-errors-significantly.md) [+M]
- [The authors attribute the observed error reduction to guided deliberate practice on the simulator, in which trainees repeated each tunnel-construction step until competent](../claims/guided-deliberate-practice-explanation-error-reduction.md) [+W]
- [Dry-lab training promotes technical skill development more than VR training](../claims/dry-lab-training-exceeds-vr-robotic-skills.md) [+W]

## Patterns Used
- [Staged Skill Training: Learn–See–Practice–Prove–Do–Maintain](../patterns/staged-skill-training.md): sequencing eBook self-study and classroom instruction, then coached dry-lab/simulator practice with competence assessment before progression, then observer-supervised live surgery to train novices in scleral tunnel construction

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Self-study** (prepare): [Assigned Readings](../elements/assigned-readings.md). Studies scleral tunnel construction through self-study using an eBook.
2. **Classroom instruction** (instruct): no wiki element named. Attends instructor-led classroom instruction.
3. **Dry-lab practice** (practice): [Practice](../elements/practice.md). Applies the procedure through hands-on dry-lab activities.
4. **Simulator training** (drill): [Simulation](../elements/simulation.md). Trains hands-on with the HelpMeSee Eye Surgery Simulator.
5. **Competence assessment** (assess): [Assess performance](../elements/assess-performance.md). Earns instructor assessment of competence in individual tasks before progression.
6. **Live surgery** (perform): [Whole-task performance](../elements/whole-task-performance.md). Performs live surgery with a surgeon observing the first 20 procedures.

## Related Designs

- [Multi-station surgical skills course combining cadaveric, animal tissue, simulator, and dry lab practice with pre-course online lectures and live demonstrations.](anzmsc-multi-station-course-pattern.md)

## Examples
-

## Key Sources
- Nair Akshay Gopinathan et al. (2021). Effectiveness of simulation-based training for manual small incision cataract surgery among novice surgeons: a randomized controlled trial. Scientific Reports. https://doi.org/10.1038/s41598-021-90410-4
