---
type: claim
title: Sub-pixel dark-pupil eye tracking with canthus normalisation reduces head-still webcam gaze error from 184.6px (6.26°) with default WebGazer to 41.8px (1.42°) under GazeLearn-UI, remaining 47.6px (1.61°) in low light
description: Sub-pixel dark-pupil eye tracking with canthus normalisation reduces head-still webcam gaze error from 184.6px (6.26°) with default WebGazer to 41.8px (1.42°) under GazeLearn-UI, remaining 47.6px (1.61°) in low light
id: gazelearn-ui-gaze-rmse-improvement-webgazer
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: vemula-2026
    resource: "https://doi.org/10.22214/ijraset.2026.86367"
    title: "Vemula, S., & Kummar S, P. (2026). Adaptive User Interface Design Using Eye-Tracking and Emotion Recognition for Personalized E-Learning Systems. International Journal for Research in Applied Science & Engineering Technology (IJRASET). https://doi.org/10.22214/ijraset.2026.86367"
    author: "Vemula, S., & Kummar S, P."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Sub-pixel dark-pupil eye tracking with canthus normalisation reduces head-still webcam gaze error from 184.6px (6.26°) with default WebGazer to 41.8px (1.42°) under GazeLearn-UI, remaining 47.6px (1.61°) in low light

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In a head-still reading posture, the full GazeLearn-UI gaze pipeline achieves RMSE of 41.8px (1.42°), versus 184.6px (6.26°) for default head-locked WebGazer ridge regression, and holds 47.6px (1.61°) under low-light (<60 lux) conditions. [→ Vemula 2026](#vemula-2026)

## Evidence

### Vemula 2026

Vemula, S., & Kummar S, P. (2026). Adaptive User Interface Design Using Eye-Tracking and Emotion Recognition for Personalized E-Learning Systems. International Journal for Research in Applied Science & Engineering Technology (IJRASET). https://doi.org/10.22214/ijraset.2026.86367

`q2 · i?` · `design · r2`

Evaluation study of 25 postgraduate engineering students using 10Hz biometric session data, reported in Section V.A. The ocular gaze tracking precision analysis compares the proposed sub-pixel dark-pupil method against WebGazer ridge regression, printing RMSE values per method and lighting condition; the article reports "184.6px (6.26°)" for WebGazer versus "41.8px (1.42°)" head-fixed.

> "Default head locked WebGazer produced an error of 184.6px (6.26°). Full GazeLearn-UI lowered the error for when the head was fixed to 41.8px (1.42°) and to 47.6px (1.61°) under low light (<60 lux) conditions – both at 28.2FPS."

## Discussion
Problems in the article itself, found on checking this page against it: Table III's false alarms per hour (3.8 to 14.2) are said to come from an 1,800-frame, 3-minute test set, in which 3.8 per hour is about 0.2 of an event, so these rates cannot have been measured on that set; no variances or tests are printed anywhere.

## Related Claims
- [Glasses reflections can render eyes unrecognizable in webcam frames while OpenFace confidence stays above 0.97](glasses-reflection-high-openface-confidence.md) — related
