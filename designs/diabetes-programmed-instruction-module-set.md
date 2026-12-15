---
type: design
id: diabetes-programmed-instruction-module-set
title: Twelve diabetes learning modules with QR-code micro-videos, Bluetooth feedback, and electronic heatmaps
description: "Before the intervention, \"12 diabetes-specific learning modules aligned with Skinner's five principles were developed through a four-step process\": content mapping of 25 core knowledge points and 10 procedural skills,..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-05
sources:
  - id: zhang-ying-2026
    resource: "https://doi.org/10.1186/s12909-026-09031-y"
    title: "Zhang Ying, Zhang Yixuan, Wang Xiaofang, Luo Baoping. (2026). Skinner's programmed instruction improves diabetes knowledge and skills of undergraduate nursing students: a randomised controlled trial. BMC Medical Education. https://doi.org/10.1186/s12909-026-09031-y"
    author: Zhang Ying, Zhang Yixuan, Wang Xiaofang, Luo Baoping
---

# Twelve diabetes learning modules with QR-code micro-videos, Bluetooth feedback, and electronic heatmaps

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
Before the intervention, "12 diabetes-specific learning modules aligned with Skinner's five principles were developed through a four-step process": content mapping of 25 core knowledge points and 10 procedural skills, difficulty sequencing into three to five sub-modules per unit (Level 1 recall to Level 5 application), material development, and pilot testing with 15 volunteer students. Materials included a micro-video library of 45 QR-code linked videos (2–5 min each) with embedded 'pause-and-respond' checkpoints, an interactive quiz bank of 150 multiple-choice questions with immediate Bluetooth vibration feedback, and electronic progress dashboards using heatmaps (green = mastered, yellow = partial, red = needs practice).

## Design Implications

### Context
#### Requirements
- Pilot testing to refine module difficulty and feedback timing; the final version achieved a < 15% error rate on the first attempt
- Clinical instructor training before implementation
#### Constraints
- The authors report that designing effective programmed teaching materials requires considerable time, effort, and professional resources, and materials require ongoing adjustment and optimisation

### Target Learners
- undergraduate nursing students in endocrinology clinical rotations

### Learning Goals
- diabetes knowledge across diagnosis, medication, diet, exercise, and complications
- insulin injection and blood glucose monitoring technique

### Claims
- Skinners Programmed Instruction Five Principles [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Enter sequenced sub-modules** (sequence): [Simple-to-complex sequencing](../elements/simple-to-complex-sequencing.md). Progress through three to five sub-modules per unit ordered from recall to application.
2. **Watch micro-video** (instruct): [Direct instruction](../elements/direct-instruction.md). Scan a QR code to watch a short diabetes content video.
3. **Pause and respond** (prompt): [Structured Questioning](../elements/structured-questioning.md). Answer embedded prompts at video checkpoints before continuing.
4. **Take quiz** (assess): [Quizzes](../elements/quizzes.md). Answer multiple-choice questions from the interactive quiz bank.
5. **Receive feedback** (feedback): [Immediate Feedback](../elements/immediate-feedback.md). Get instant vibration feedback on quiz responses via Bluetooth.
6. **Check progress heatmap** (monitor): no wiki element named. View the electronic dashboard to see which content is mastered or needs practice.

## Related Designs
- 

## Examples
-

## Key Sources
- Zhang Ying, Zhang Yixuan, Wang Xiaofang, Luo Baoping. (2026). Skinner's programmed instruction improves diabetes knowledge and skills of undergraduate nursing students: a randomised controlled trial. BMC Medical Education. https://doi.org/10.1186/s12909-026-09031-y
