---
type: design
id: vision-based-sign-language-teaching-prototype
title: Webcam-based sign language e-learning platform prototype with full curriculum
description: A computer-assisted e-learning platform prototype for sign language teaching in which students follow prerecorded videos of an instructor, record their own signing via a conventional webcam, and receive real-time colo...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: kostas-blekos-2026
    resource: "https://doi.org/10.1109/TLT.2026.3670474"
    title: "Kostas Blekos, Dimitrios Kosmopoulos, and Klimis Antzakas. (2026). A Vision-Based System for Automated Sign Language Teaching. IEEE Transactions on Learning Technologies. https://doi.org/10.1109/TLT.2026.3670474"
    author: Kostas Blekos, Dimitrios Kosmopoulos, and Klimis Antzakas
---

# Webcam-based sign language e-learning platform prototype with full curriculum

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A computer-assisted e-learning platform prototype for sign language teaching in which students follow prerecorded videos of an instructor, record their own signing via a conventional webcam, and receive real-time color-coded feedback on handshape plus post-hoc trajectory feedback. The system includes a full sign language curriculum, progressing from static handshapes as a foundation to whole words and phrases with dynamic movements. Each teacher sign carries a label indicating its meaning, and users initiate and terminate recording with manual record/stop controls.

## Design Implications

### Context
#### Requirements
- Prerecorded teacher sign videos serving as ground truth; a conventional web camera; adjustable keyframe cluster count k.
#### Constraints
- Hand tracking occasionally failed under low-light conditions; the pipeline does not adapt frame-rate or brightness automatically.
- Positioned as a complementary tool rather than a stand-alone instructor.

### Target Learners
- beginners to skilled signers; family and friends of deaf individuals, educators, interpreters, health professionals, and students

### Learning Goals
- independent self-guided learning and practice of sign language vocabulary and signing technique

### Claims
- Sl Teaching System High Intuitiveness Ratings [+M]
- Sl Platform Strong Stated Future Use Intention [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Watch model sign** (input): [Guided Video Viewing](../elements/video-viewing.md). Follows a prerecorded instructor video of the target sign, labeled with its meaning.
2. **Record own signing** (practice): no wiki element named. Records their own signing via webcam, starting and stopping manually.
3. **Read live handshape feedback** (feedback): [Provide Feedback](../elements/provide-feedback.md). Sees real-time color-coded feedback on handshape while signing.
4. **Review trajectory feedback** (review): [Provide Feedback](../elements/provide-feedback.md). Checks post-hoc feedback on signing trajectories after the attempt.
5. **Advance through curriculum** (progression): no wiki element named. Progresses from static handshapes as a foundation to whole words and phrases with dynamic movements.

## Related Designs
- 

## Examples
-

## Key Sources
- Kostas Blekos, Dimitrios Kosmopoulos, and Klimis Antzakas. (2026). A Vision-Based System for Automated Sign Language Teaching. IEEE Transactions on Learning Technologies. https://doi.org/10.1109/TLT.2026.3670474
