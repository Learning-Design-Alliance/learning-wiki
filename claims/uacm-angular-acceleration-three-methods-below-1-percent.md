---
type: claim
title: "A smartphone browser app written entirely by an AI assistant measured angular velocity and angular acceleration within 1% of independent video analysis in a rotating-platform physics lab"
description: "A smartphone browser app written entirely by an AI assistant measured angular velocity and angular acceleration within 1% of independent video analysis in a rotating-platform physics lab"
id: uacm-angular-acceleration-three-methods-below-1-percent
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: josep-ll-suñer-2026
    resource: "https://doi.org/10.48550/arXiv.2607.28352"
    title: "Suñer, J. Ll., Muñoz-Pérez, F. M., Castro-Palacio, J. C., Monsoriu, J. A., Monteiro, M., Stari, C., & Martí, A. C. (2026). Uniform and Accelerated Circular Motion with a Smartphone: A No-Code, AI-Generated Browser Laboratory. arXiv preprint. https://doi.org/10.48550/arXiv.2607.28352"
    author: "Suñer, J. Ll., Muñoz-Pérez, F. M., Castro-Palacio, J. C., Monsoriu, J. A., Monteiro, M., Stari, C., & Martí, A. C."
    q: 1
    i: "?"
    kind: design
    rigour: "?"
---

# A smartphone browser app written entirely by an AI assistant measured angular velocity and angular acceleration within 1% of independent video analysis in a rotating-platform physics lab

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r?` · `q1`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q1 i?` For uniformly accelerated circular motion, the app's orientation-angle quadratic fit gives α = 7.58(2) rad/s², the gyroscope linear fit gives α = 7.614(8) rad/s² (R² = 0.9999), and Tracker gives α = 7.56(2) rad/s² (R² = 0.9998), with maximum discrepancy below 1%. For uniform circular motion the app gives ω = 6.110(5) rad/s from the orientation angles and 6.10(8) rad/s from the gyroscope, against 6.13(2) rad/s from Tracker, agreement better than 0.5%. [→ Josep Ll. Suñer 2026](#josep-ll-suner-2026)

## Evidence

### Josep Ll. Suñer 2026

Suñer, J. Ll., Muñoz-Pérez, F. M., Castro-Palacio, J. C., Monsoriu, J. A., Monteiro, M., Stari, C., & Martí, A. C. (2026). Uniform and Accelerated Circular Motion with a Smartphone: A No-Code, AI-Generated Browser Laboratory. arXiv preprint. https://doi.org/10.48550/arXiv.2607.28352

`q1 · i?` · `design · r?`

The authors had Claude Sonnet 4.6 write a single-file browser app from natural-language prompts, with no code edited by hand, and recorded one analysed interval of each motion with one phone (Redmi Note 13 Pro 5G, 50 Hz) on a rotating platform. For accelerated motion, a quadratic fit of orientation API data over 2.7 s yields α = 7.58(2) rad/s² with R² ≈ 1; gyroscope fit gives α = 7.614(8) rad/s²; Tracker gives α = 7.56(2) rad/s². "The maximum discrepancy among the three methods is below 1%". The orientation angles and the gyroscope share hardware, so only the video analysis is an independent check. No students used the app in the report, so it says nothing about learning.

> "The gyroscope data [Fig. 4(b)] increase linearly in time, as predicted; the linear fit ω( t) = αt + ω0 gives α = 7.614(8) rad/s 2 (R 2 = 0.9999). The difference between the two smartphone determinations is only 0.5%. Video analysis with Tracker, fitting the angular position to the same quadratic model, gives α = 7.56(2) rad/s 2 (R2 = 0.9998). The maximum discrepancy among the three methods is below 1%"

## Discussion


## Related Claims
- [Smartphone accelerometer data fit the same model (R² = 0.90) and its fitted angular velocity differs by less than 1% from the video-analysis value](crank-slider-accelerometer-fit-agreement-video.md) — related
- [Tracker video analysis lets students infer kinematics quantities from real video, yielding values consistent with gravitational acceleration](tracker-video-analysis-infers-kinematics-values.md) — related
- [Students showed difficulties distinguishing vectors from their magnitudes and with radian-degree conversion during the circular motion modelling activities](student-difficulties-vector-magnitude-radian-conversion.md) — related
- [Students' courses of action differed by instrumentation: photogate and tape-timer groups centred on numbers and dots with motion concepts rare, while probeware groups centred on motion concepts](lab-discourse-differs-by-instrumentation.md) — related
- [Students self-report improved understanding of position-velocity-acceleration relationships after the smartphone activity](smartphone-activity-self-reported-understanding-gains.md) — related
