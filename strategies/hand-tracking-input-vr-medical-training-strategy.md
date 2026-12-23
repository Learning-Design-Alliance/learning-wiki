---
type: strategy
id: hand-tracking-input-vr-medical-training-strategy
title: Use hand tracking as user input for VR medical training where natural free-hand gestures benefit self-learning
description: The article recommends hand tracking as user input for VR medical training because free-hand gestures mirror real-world practice.
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
sources:
  - id: khundam-2021
    resource: "https://doi.org/10.3390/informatics8030060"
    title: "Khundam, C.; Vorachart, V.; Preeyawongsakul, P.; Hosap, W.; Noël, F. (2021). A Comparative Study of Interaction Time and Usability of Using Controllers and Hand Tracking in Virtual Reality Training. Informatics 2021, 8(3), 60. https://doi.org/10.3390/informatics8030060"
    author: Khundam, C.; Vorachart, V.; Preeyawongsakul, P.; Hosap, W.; Noël, F
---

# Use hand tracking as user input for VR medical training where natural free-hand gestures benefit self-learning

> **Strategy** · [All strategies](index.md)
> **Evidence** · 5 claims (1 for, 3 mixed, 1 against) · 2 studies (2 causal), `q3` · 1 of 2 report an effect size · 5 claims rest on one study

## Description
The article recommends hand tracking as user input for VR medical training because free-hand gestures mirror real-world practice. It argues that "hand tracking will play an important role as user input for VR medical training", allowing trainees to "recognize and correct their postures intuitively", which benefits self-learning and practicing without worrying about manipulating a controller. The recommendation rests on the finding that hand tracking performed equivalently to controllers on time and usability.

## Design Implications

### Context
#### Requirements
- A headset with built-in inside-out hand-tracking capability
- Gesture-based interaction design equivalent to the controller command set
#### Constraints
- Hand tracking cannot provide haptic feedback without accessories, which one interviewer said contributes to user satisfaction
- Inside-out hand tracking may not yet provide accurate real-time hand detection; tracking loss was reported

### Target Learners
- medical trainees
- learners in training simulations requiring hand interaction

### Target Learning Goals
- motor-skill procedures such as intubation
- intuitive posture recognition and correction

## Claims

- [Participants report hand tracking promotes better understanding through actual handling, while controllers are easier to command](../claims/hand-tracking-realism-understanding-interviews.md) [+W]
- [Interaction time per procedure does not differ significantly between controller and hand-tracking input across all seven VR intubation procedures](../claims/interaction-time-no-difference-vr-procedures.md) [~W]
- [SUS usability scores do not differ significantly between VR controller and hand-tracking input in VR intubation training](../claims/sus-no-difference-controllers-hand-tracking-vr-intubation.md) [~W]
- [USEQ usefulness, ease of use, ease of learning, and satisfaction do not differ between controller and hand-tracking input](../claims/useq-no-difference-vr-intubation-input.md) [~W]
- [Free-hand VR interaction yields significantly lower haptic realism ratings than controller, tangible, and real-world training](../claims/free-hand-vr-lowest-haptic-realism.md) [-W]

## Related Strategies

- [Allow free hand movements with a wearable tracking module instead of stiff hand-held controllers when designing VR for elderly users with cognitive impairment](free-hand-movement-vr-design-strategy.md)
- [Design VR learning tools with learner-centered UI/UX choices that limit cybersickness and extraneous cognitive load](learner-centered-vr-design-limit-cybersickness-load.md)
- [Extend free-hand VR interaction with a tracked tangible object matching the virtual model](tracked-tangible-object-free-hand-vr-strategy.md)
- [Prefer mixed reality with hand tracking over head-mounted-display controllers for gesture-simulation training](mr-hand-tracking-over-hmd-controllers.md)

## Examples
-

## Key Sources
- Khundam, C.; Vorachart, V.; Preeyawongsakul, P.; Hosap, W.; Noël, F. (2021). A Comparative Study of Interaction Time and Usability of Using Controllers and Hand Tracking in Virtual Reality Training. Informatics 2021, 8(3), 60. https://doi.org/10.3390/informatics8030060
