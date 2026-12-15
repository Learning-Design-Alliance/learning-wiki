---
type: design
id: vr-trainer-rygb-training-curriculum-element
title: Four-hour VR-trainer MIS RYGB training curriculum with e-learning, basic MIS module, and four-step RYGB module
description: "A structured simulation curriculum the study developed for medical students: a 2-h e-learning session on MIS RYGB anatomy, illustrations and videos, followed by exercises on a Simbionix LAP Mentor VR trainer covering..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-06
sources:
  - id: cizmic-amila-2025
    resource: "https://doi.org/10.1007/s00464-025-11701-9"
    title: "Cizmic Amila, Reichert Paulina, Häberle Frida, Preukschas Anas A., Pianka Frank, Mehrabi Arianeb, Nießen Anna, Müller-Stich Beat P., Hackert Thilo, Grotelüschen Rainer, Nickel Felix. (2025). Effects of training in pairs versus training alone on reaching proficiency in minimally invasive Roux-en-Y-gastric bypass on a virtual reality trainer in medical students: a randomized-controlled trial. Surgical Endoscopy. https://doi.org/10.1007/s00464-025-11701-9"
    author: Cizmic Amila, Reichert Paulina, Häberle Frida, Preukschas Anas A., Pianka Frank, Mehrabi Arianeb, Nießen Anna, Müller-Stich Beat P., Hackert Thilo, Grotelüschen Rainer, Nickel Felix
---

# Four-hour VR-trainer MIS RYGB training curriculum with e-learning, basic MIS module, and four-step RYGB module

> **Design** · [All designs](index.md)
> **Evidence** · 6 claims (6 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 6 claims rest on one study

## Description
A structured simulation curriculum the study developed for medical students: a 2-h e-learning session on MIS RYGB anatomy, illustrations and videos, followed by exercises on a Simbionix LAP Mentor VR trainer covering a basic MIS skill module and a four-step MIS RYGB module, all "under the supervision of trained tutors". Performance was assessed with the BOSATS score, with proficiency defined as ≥ 105/110 points.

## Design Implications

### Context
#### Requirements
- Tutors previously trained by an experienced board-certified bariatric surgeon
- Participants must have completed a basic MIS training course covering camera guidance, PEG transfer, cutting, intracorporeal knotting, and laparoscopic cholecystectomy
#### Constraints
- The training curriculum was specifically developed for the purpose of the study and was not previously validated by other studies
- VR trainers' visual and haptic feedback remains constrained compared to animal and cadaver models, per the authors

### Target Learners
- medical students with basic MIS skills

### Learning Goals
- performing the individual steps of minimally invasive Roux-en-Y gastric bypass

### Claims

- [Pair Training Fewer Repetitions Rygb Proficiency](../claims/pair-training-fewer-repetitions-rygb-proficiency.md) [+M]
- [Pair training favored the intervention group on instrument movements and instrument pathway only during the fourth MIS RYGB, with no difference in performance time](../claims/pair-training-no-time-difference-instrument-metrics.md) [+W]
- [Pair-trained students experienced fewer bleeding complications than solo-trained students in the fifth and sixth MIS RYGB repetitions](../claims/pair-training-fewer-bleeding-complications.md) [+W]
- [Pair-trained students reported higher confidence in their performance but perceived the procedure as less challenging than solo-trained students](../claims/qcm-confidence-challenge-pair-training.md) [+W]
- [Pair-trained students achieved higher BOSATS scores than solo-trained students after the second, fourth, and fifth MIS RYGB repetitions](../claims/pair-training-higher-bosats-scores.md) [+W]
- [Within pairs, the second-performing participant outperformed their partner and solo-trained participants on some BOSATS comparisons](../claims/second-participant-bosats-advantage.md) [+W]

## Patterns Used
- [Staged Skill Training: Learn–See–Practice–Prove–Do–Maintain](../patterns/staged-skill-training.md): Sequencing the MIS RYGB curriculum as cognitive pre-learning (2-h e-learning on anatomy, illustrations and videos), then feedback-rich practice on a VR trainer under trained tutors, then performance assessment against a fixed proficiency standard (BOSATS ≥ 105/110)

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Anatomy e-learning** (teach): [Conceptual Overviews](../elements/conceptual-overviews.md). Delivers a 2-h e-learning session on MIS RYGB anatomy with illustrations and videos.
2. **Basic MIS skill module** (drill): [Part-task practice](../elements/part-task-practice.md). Exercises basic MIS skills on the Simbionix LAP Mentor VR trainer.
3. **Four-step RYGB module** (simulate): [Simulation](../elements/simulation.md). Has students run the four MIS RYGB steps on the VR trainer under trained tutors.
4. **BOSATS assessment** (assess): [Assess performance](../elements/assess-performance.md). Scores performance with the BOSATS against the 105/110 proficiency bar.

## Related Designs

- [16-hour combined CL and PT laparoscopic training curriculum with six cognitive and seven practical modules](16h-cl-pt-laparoscopic-curriculum-element.md)

## Examples
-

## Key Sources
- Cizmic Amila, Reichert Paulina, Häberle Frida, Preukschas Anas A., Pianka Frank, Mehrabi Arianeb, Nießen Anna, Müller-Stich Beat P., Hackert Thilo, Grotelüschen Rainer, Nickel Felix. (2025). Effects of training in pairs versus training alone on reaching proficiency in minimally invasive Roux-en-Y-gastric bypass on a virtual reality trainer in medical students: a randomized-controlled trial. Surgical Endoscopy. https://doi.org/10.1007/s00464-025-11701-9
