---
type: claim
title: "Smartphone accelerometer data fit the same model (R² = 0.90) and its fitted angular velocity differs by less than 1% from the video-analysis value"
description: "Smartphone accelerometer data fit the same model (R² = 0.90) and its fitted angular velocity differs by less than 1% from the video-analysis value"
id: crank-slider-accelerometer-fit-agreement-video
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-21
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-12-10
sources:
  - id: josep-ll-suñer-2026
    resource: "https://doi.org/10.48550/arXiv.2609.16833"
    title: "Josep Ll. Suñer, Rod Milbrandt, Juan C. Castro-Palacio, Alfonso Merchante, Francisco M. Muñoz-Peréz, Juan A. Monsoriu. (2026). Bringing Engineering into the Physics Lab: Exploring Crank-Slider Dynamics with Smartphones. [doi:10.48550/arXiv.2609.16833](https://doi.org/10.48550/arXiv.2609.16833)"
    author: Josep Ll. Suñer, Rod Milbrandt, Juan C. Castro-Palacio, Alfonso Merchante, Francisco M. Muñoz-Peréz, Juan A. Monsoriu
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Smartphone accelerometer data fit the same model (R² = 0.90) and its fitted angular velocity differs by less than 1% from the video-analysis value

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · checked against its sources 2026-12-10 (automated, 1 of 1 entry) · not reviewed by a person

## Subclaims
`q2 i?` Accelerometer data fitted with the same procedure gave R² = 0.90 and ω = 4.57 rad/s, noisier than video data but reproducing the overall behavior. [→ Josep Ll. Suñer 2026](#josep-ll-suner-2026)
`q2 i?` The angular velocity from smartphone data differs by less than 1% from the video-analysis value, which the authors take as strong evidence for the validity of both model and methodology. [→ Josep Ll. Suñer 2026](#josep-ll-suner-2026)

## Evidence

### Josep Ll. Suñer 2026

Josep Ll. Suñer, Rod Milbrandt, Juan C. Castro-Palacio, Alfonso Merchante, Francisco M. Muñoz-Peréz, Juan A. Monsoriu. (2026). Bringing Engineering into the Physics Lab: Exploring Crank-Slider Dynamics with Smartphones. [doi:10.48550/arXiv.2609.16833](https://doi.org/10.48550/arXiv.2609.16833)

`q2 · i?` · `design · r2`

Same demonstration run analyzed with the on-cart smartphone accelerometer via phyphox; the sensor data are noisier because the sensor "is more sensitive to vibrations and small mechanical imperfections". Figure 6 reports R² = 0.90.

> "Despite this additional noise, the theoretical model again reproduces the overall behavior of the measured acceleration as seen in Figure 6. The fitted angular velocity was 𝜔𝜔 = 4.57 𝑟𝑟𝑎𝑎𝑟𝑟 𝑅𝑅⁄ ."

## Discussion


## Related Claims
- [MLLM-based analysis of smartphone accelerometer data aligns with conventional spreadsheet analysis of the same dataset](mllm-analysis-matches-spreadsheet-drag-coefficient.md) — related
- [A smartphone browser app written entirely by an AI assistant measured angular velocity and angular acceleration within 1% of independent video analysis in a rotating-platform physics lab](uacm-angular-acceleration-three-methods-below-1-percent.md) — related
