---
type: design
id: vr-street-emotion-recognition-task
title: Immersive VR street emotion recognition task with avatar stimuli and integrated eye-tracking
description: A novel immersive VR emotion recognition task set in a VR street environment created by CleVR, in which participants rated emotions of virtual characters (avatars) presented via an Oculus Rift DK2 with an integrated e...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: geraets-cnw-2021
    resource: "https://doi.org/10.1016/j.invent.2021.100432"
    title: "Geraets C.N.W., Klein Tuente S., Lestestuiver B.P., van Beilen M., Nijman S.A., Marsman J.B.C., Veling W. (2021). Virtual reality facial emotion recognition in social environments: An eye-tracking study. Internet Interventions. https://doi.org/10.1016/j.invent.2021.100432"
    author: Geraets C.N.W., Klein Tuente S., Lestestuiver B.P., van Beilen M., Nijman S.A., Marsman J.B.C., Veling W
---

# Immersive VR street emotion recognition task with avatar stimuli and integrated eye-tracking

> **Design** · [All designs](index.md)
> **Evidence** · 6 claims (5 for, 1 mixed) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 6 claims rest on one study

## Description
A novel immersive VR emotion recognition task set in a VR street environment created by CleVR, in which participants rated emotions of virtual characters (avatars) presented via an Oculus Rift DK2 with an integrated eye-tracker and ambient street noise. Twenty avatars stood at random locations and displayed one of seven expressions for 10 s when a participant came within a two-meter radius; participants selected from four answer options with a joystick and received green/red feedback. The task takes approximately 12 min and was compared against the FEEST photo task and BLERT video task.

## Design Implications

### Context
#### Requirements
- A head-mounted display with integrated eye-tracker and 9-point calibration before the task; participants with drift or insufficient calibration were excluded from eye-tracking analyses
#### Constraints
- Participants were offered only four emotion options (25% random-guess chance), feedback and two chances were given, and at the time eye-tracking could not be continuously registered alongside the VR environment, registering only at 75 Hz

### Target Learners
- Healthy adults in this study; intended for neuropsychiatric assessment and training populations

### Learning Goals
- Facial emotion recognition in socially relevant environments

### Claims

- [Vr Emotion Recognition Comparable Photo Video](../claims/vr-emotion-recognition-comparable-photo-video.md) [+M]
- [Vr Per Emotion Accuracy Differences](../claims/vr-per-emotion-accuracy-differences.md) [~M]
- [Environmental distractors (street crowding) do not reduce VR emotion recognition accuracy in healthy adults, though gaze shifts marginally toward the eyes](../claims/vr-distractors-no-accuracy-effect.md) [+W]
- [Confusion patterns for virtual faces strongly resemble those for real faces, with disgust most commonly confused with anger across all tasks](../claims/vr-confusion-patterns-resemble-real-faces.md) [+W]
- [Gaze duration in VR varies by emotion: harder-to-recognize emotions (disgust, sadness, fear) receive longer gaze at salient facial features](../claims/vr-gaze-duration-varies-by-emotion.md) [+W]
- [Age negatively predicts VR emotion recognition accuracy, while sex and education predict accuracy in none of the three tasks](../claims/age-predicts-vr-emotion-accuracy.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Eye-tracker calibration** (prepare): no wiki element named. Calibrates the integrated eye-tracker with a 9-point procedure before the task.
2. **Enter VR street** (immerse): no wiki element named. Immerses the participant in a CleVR VR street environment with ambient street noise via the head-mounted display.
3. **Avatar shows expression** (present): no wiki element named. Has an avatar display one of seven expressions for 10 s when the participant comes within a two-meter radius.
4. **Rate the emotion** (respond): [Multiple-choice retrieval practice questions with competitive alternatives](../elements/multiple-choice-retrieval-questions-with-competitive-alternatives.md). Has the participant select one of four emotion options with a joystick.
5. **Feedback and retry** (feedback): [Provide Feedback](../elements/provide-feedback.md). Gives green/red feedback on the choice and allows a second chance.

## Related Designs
- 

## Examples
-

## Key Sources
- Geraets C.N.W., Klein Tuente S., Lestestuiver B.P., van Beilen M., Nijman S.A., Marsman J.B.C., Veling W. (2021). Virtual reality facial emotion recognition in social environments: An eye-tracking study. Internet Interventions. https://doi.org/10.1016/j.invent.2021.100432
