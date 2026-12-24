---
type: design
id: siapec-quiz-gamified-pathology-session
title: "The SIAPeC Quiz: a gamified, case-based pathology quiz session for junior pathologists"
description: "The SIAPeC Quiz was an interactive session at the 2024 SIAPeC annual congress designed to \"evaluate the utility of gamification in pathology education\" for junior pathologists."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-04
sources:
  - id: caputo-alessandro-2026
    resource: "https://doi.org/10.32074/1591-951X-N980"
    title: "Caputo Alessandro, Cima Luca, L'Imperio Vincenzo, Alecci Giuseppe, Ascione Andrea, Facchetti Mattia, Eren Özgür Can, Baskovich Brett, Mirza Kamran M., Bonert Michael, Fadda Guido, Fraggetta Filippo. (2026). Digitalization and Gamification to Improve Pathology Education: The SIAPeC Quiz Experience. Pathologica. https://doi.org/10.32074/1591-951X-N980"
    author: "Caputo Alessandro, Cima Luca, L'Imperio Vincenzo, Alecci Giuseppe, Ascione Andrea, Facchetti Mattia, Eren Özgür Can, Baskovich Brett, Mirza Kamran M., Bonert Michael, Fadda Guido, Fraggetta Filippo"
---

# The SIAPeC Quiz: a gamified, case-based pathology quiz session for junior pathologists

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (3 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 3 claims rest on one study

## Description
The SIAPeC Quiz was an interactive session at the 2024 SIAPeC annual congress designed to "evaluate the utility of gamification in pathology education" for junior pathologists. It used case-based challenges simulating real-world diagnostic scenarios, immediate feedback, and digital tools including whole-slide images and multimedia platforms. Questions spanned histology, general pathology, subspecialties, and information-constrained formats, allowing trainees to "safely encounter and learn from errors in a simulated environment".

## Design Implications

### Context
#### Requirements
- A web-based quiz platform compatible with text, static images, links to whole-slide images, multiple-choice and open-text answers, and real-time pacing
- Participants need personal smartphones or similar devices to access the quiz
#### Constraints
- Open-text answers caused spelling-variation problems in answer recognition (e.g., "spiroadenoma" vs. "spiradenoma")
- A minority of participants experienced initial connection difficulties via smartphones

### Target Learners
- Junior pathologists (residents and fellows under 35 years)

### Learning Goals
- Diagnostic skills in pathology
- Active learning with immediate feedback
- Engagement with digital tools including whole-slide images

### Claims

- [Organisers of a live 27-question pathology quiz report that many junior pathologists said they learned at least one new concept](../claims/siapec-quiz-achieved-educational-and-engagement-objectives.md) [+W]
- [The SIAPeC Quiz revealed a gap in digital resource literacy among trainees](../claims/siapec-quiz-digital-resource-literacy-gap.md) [+W]
- [Participant performance in the SIAPeC Quiz varied widely, with correct response rates ranging from 0% to 100% across questions](../claims/siapec-quiz-performance-variation.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Case challenge** (pose scenario): [Case-Based Learning](../elements/case-based-learning.md). Takes a case-based challenge simulating a real-world diagnostic scenario.
2. **Answer questions** (elicit diagnoses): [Quizzes](../elements/quizzes.md). Answers multiple-choice and open-text questions spanning histology, general pathology, and subspecialties.
3. **Immediate feedback** (give feedback): [Immediate Feedback](../elements/immediate-feedback.md). Receives feedback right after each answer.
4. **Learn from errors** (consolidate learning): [Simulation](../elements/simulation.md). Encounters and learns from errors safely in the simulated diagnostic environment.

## Principles Applied
- [Gamification](../principles/gamification.md)

## Related Designs

- [Information-constrained question formats (#TooCloseToDiagnose and #TooFarToDiagnose) force diagnosis from minimal information](too-close-too-far-to-diagnose-formats.md)

## Examples
-

## Key Sources
- Caputo Alessandro, Cima Luca, L'Imperio Vincenzo, Alecci Giuseppe, Ascione Andrea, Facchetti Mattia, Eren Özgür Can, Baskovich Brett, Mirza Kamran M., Bonert Michael, Fadda Guido, Fraggetta Filippo. (2026). Digitalization and Gamification to Improve Pathology Education: The SIAPeC Quiz Experience. Pathologica. https://doi.org/10.32074/1591-951X-N980
