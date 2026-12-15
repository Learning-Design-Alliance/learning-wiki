---
type: design
id: progressive-spaced-simulation-practice-pattern
title: Progressively graded simulation practice with spaced repetition for surgical skill acquisition
description: "The rat tail program structures practice as short, recurring sessions sequenced from easier to harder material: training \"started with larger vessels at the proximal end of the rat tail and moved toward the finer vess..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-06
sources:
  - id: he-xuecheng-md-2025
    resource: "https://doi.org/10.1097/JS9.0000000000002259"
    title: "He Xuecheng MD, Gao Tao MD, Tang Jianfei MD, Jiang Zengxin MD, PhD, Zhang Zeng MD, PhD, Lin E. MD, Yuan Hengfeng MD, PhD. (2025). Assessment of simulation training efficacy in improving microsurgical skills: a retrospective analysis. International Journal of Surgery. https://doi.org/10.1097/JS9.0000000000002259"
    author: He Xuecheng MD, Gao Tao MD, Tang Jianfei MD, Jiang Zengxin MD, PhD, Zhang Zeng MD, PhD, Lin E. MD, Yuan Hengfeng MD, PhD
---

# Progressively graded simulation practice with spaced repetition for surgical skill acquisition

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The rat tail program structures practice as short, recurring sessions sequenced from easier to harder material: training "started with larger vessels at the proximal end of the rat tail and moved toward the finer vessels at the distal end". The twice-weekly schedule over one month was chosen, the authors state, to encourage "spaced repetition—a strategy proven to improve memory retention and skill acquisition". Repetition and categorization of essential skills (coordination, visual adaptation, positioning, dissection, suturing) are emphasized throughout.

## Design Implications

### Context
#### Requirements
- A simulation model offering vessels of graded diameter so difficulty can increase progressively
- Supervised practice sessions schedulable at regular intervals alongside clinical duties
#### Constraints
- The article states the schedule suited its clinical setting (two classes per week for a month, 16 hours total); it did not experimentally compare scheduling variants

### Target Learners
- novice microsurgeons
- surgical trainees

### Learning Goals
- microsurgical technique proficiency
- skill retention and mastery through repetitive graded practice

### Claims
- Rat Tail Microsurgery Training Program [+M]

## Patterns Used
- [Spaced Learning](../patterns/spaced-learning.md): distributing graded simulation practice as short twice-weekly sessions over a month, explicitly adopting spaced repetition to improve skill retention

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Graded easy start** (baseline practice): [Simulation](../elements/simulation.md). Practice microsurgical technique on larger vessels at the proximal end of the rat tail.
2. **Progressive difficulty** (raise complexity): [Simple-to-complex sequencing](../elements/simple-to-complex-sequencing.md). Move toward finer vessels at the distal end as sessions advance.
3. **Spaced recurring sessions** (distribute practice): [Spaced Repetition](../elements/spaced-repetition.md). Repeat short practice sessions twice weekly over one month rather than massing them.
4. **Essential-skill repetition** (automate subskills): no wiki element named. Repeatedly practice the categorized essential skills such as coordination, positioning, dissection, and suturing.

## Principles Applied
- [Spaced Learning](../principles/spaced-learning.md)

## Related Designs
- 

## Examples
-

## Key Sources
- He Xuecheng MD, Gao Tao MD, Tang Jianfei MD, Jiang Zengxin MD, PhD, Zhang Zeng MD, PhD, Lin E. MD, Yuan Hengfeng MD, PhD. (2025). Assessment of simulation training efficacy in improving microsurgical skills: a retrospective analysis. International Journal of Surgery. https://doi.org/10.1097/JS9.0000000000002259
