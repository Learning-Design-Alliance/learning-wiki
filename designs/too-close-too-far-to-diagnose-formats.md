---
type: design
id: too-close-too-far-to-diagnose-formats
title: "Information-constrained question formats (#TooCloseToDiagnose and #TooFarToDiagnose) force diagnosis from minimal information"
description: Two gamified question formats constrain the information available to the learner.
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

# Information-constrained question formats (#TooCloseToDiagnose and #TooFarToDiagnose) force diagnosis from minimal information

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
Two gamified question formats constrain the information available to the learner. In #TooCloseToDiagnose, participants see only "a specific high-power static image of a defining diagnostic feature of an entity", excluding clinical features and low-power view, and must type their answer without multiple choices. In #TooFarToDiagnose, the diagnosis must be reached from only a low-power image. Both formats increase difficulty and force recognition and interpretation of specific microscopic features.

## Design Implications

### Context
#### Requirements
- Open-text answer entry to increase difficulty
- Curated images that isolate defining diagnostic features at high or low power
#### Constraints
- These formats were associated with lower correct response rates in the SIAPeC Quiz

### Target Learners
- Pathology residents and trainees

### Learning Goals
- Pattern recognition from limited information
- Diagnostic reasoning under constrained conditions

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Constrained image view** (present): no wiki element named. See only a curated image isolating a defining diagnostic feature at high or low power, with clinical features and other cues excluded.
2. **Open-text diagnosis** (assess): [Constructed-Response Assessment Items](../elements/constructed-response-assessment-items.md). Type their diagnosis with no multiple-choice options, forcing recognition and interpretation of the microscopic features.

## Principles Applied
- [Gamification](../principles/gamification.md)

## Related Designs

- [The SIAPeC Quiz: a gamified, case-based pathology quiz session for junior pathologists](siapec-quiz-gamified-pathology-session.md)

## Examples
-

## Key Sources
- Caputo Alessandro, Cima Luca, L'Imperio Vincenzo, Alecci Giuseppe, Ascione Andrea, Facchetti Mattia, Eren Özgür Can, Baskovich Brett, Mirza Kamran M., Bonert Michael, Fadda Guido, Fraggetta Filippo. (2026). Digitalization and Gamification to Improve Pathology Education: The SIAPeC Quiz Experience. Pathologica. https://doi.org/10.32074/1591-951X-N980
