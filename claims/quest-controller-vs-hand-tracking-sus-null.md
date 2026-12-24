---
type: claim
title: "No statistically significant difference in usability ratings between the Oculus Quest controller and Oculus Quest hand tracking in a 13-participant study with 51% statistical power"
description: "No statistically significant difference in usability ratings between the Oculus Quest controller and Oculus Quest hand tracking in a 13-participant study with 51% statistical power"
id: quest-controller-vs-hand-tracking-sus-null
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: weak
newest_evidence: 2021
sources:
  - id: michael-chan-2021
    resource: "https://doi.org/10.3390/mti5110066"
    title: "Michael Chan, Alvaro Uribe-Quevedo, Bill Kapralos, Michael Jenkin, Norman Jaimes, Kamen Kanev. (2021). Virtual and Augmented Reality Direct Ophthalmoscopy Tool: A Comparison between Interactions Methods. Multimodal Technol. Interact. 5(11), 66. https://doi.org/10.3390/mti5110066"
    author: Michael Chan, Alvaro Uribe-Quevedo, Bill Kapralos, Michael Jenkin, Norman Jaimes, Kamen Kanev
    q: 2
    i: 3
    kind: causal
    rigour: 1
  - id: michael-chan-2021-2
    resource: "https://doi.org/10.3390/mti5110066"
    title: "Michael Chan, Alvaro Uribe-Quevedo, Bill Kapralos, Michael Jenkin, Norman Jaimes, Kamen Kanev. (2021). Virtual and Augmented Reality Direct Ophthalmoscopy Tool: A Comparison between Interactions Methods. Multimodal Technol. Interact. 5(11), 66. https://doi.org/10.3390/mti5110066"
    author: Michael Chan, Alvaro Uribe-Quevedo, Bill Kapralos, Michael Jenkin, Norman Jaimes, Kamen Kanev
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# No statistically significant difference in usability ratings between the Oculus Quest controller and Oculus Quest hand tracking in a 13-participant study with 51% statistical power

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r1` · `q2` · `i3` large
> **Currency** · newest study 2021 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i3` A repeated measures ANOVA in Stage 2 revealed no statistically significant difference in mean SUS scores between the Oculus Quest controller (M = 70.76/100) and Oculus Quest hand tracking (M = 58.84/100), with η2 = 0.28 and only 51% statistical power. [→ Michael Chan 2021](#michael-chan-2021)
`q2 i?` Descriptive Stage 2 SUS scores were higher for the Oculus Quest controller than for Oculus Quest hand tracking, with the hand-tracking mean below the 68/100 usability threshold. [→ Michael Chan 2021 (2)](#michael-chan-2021-2)

## Evidence

### Michael Chan 2021

Michael Chan, Alvaro Uribe-Quevedo, Bill Kapralos, Michael Jenkin, Norman Jaimes, Kamen Kanev. (2021). Virtual and Augmented Reality Direct Ophthalmoscopy Tool: A Comparison between Interactions Methods. Multimodal Technol. Interact. 5(11), 66. https://doi.org/10.3390/mti5110066

`q2 · i3` · `causal · r1`

Online within-subjects study with 13 participants randomly assigned to start with either the Oculus Quest controller or hand tracking, completing the virtual DO examination and SUS questionnaire with each. The ANOVA printed "p = 0.051, η2 = 0.28"; a post hoc power analysis indicated 51% power, so the null is underpowered rather than evidence of equivalence.

> "A repeated measures ANOVA conducted in Stage 2 revealed no difference in mean usability scores between the Oculus Quest controller and the Oculus Hand-Tracking interventions (F(1, 12) = 4.69, p = 0.051, η2 = 0.28)."

### Michael Chan 2021 (2)

Michael Chan, Alvaro Uribe-Quevedo, Bill Kapralos, Michael Jenkin, Norman Jaimes, Kamen Kanev. (2021). Virtual and Augmented Reality Direct Ophthalmoscopy Tool: A Comparison between Interactions Methods. Multimodal Technol. Interact. 5(11), 66. https://doi.org/10.3390/mti5110066

`q2 · i?` · `causal · r1`

Descriptive Stage 2 SUS distributions from the same 13-participant online study: the controller mean "(M = 70.76/100, sd = 17.08)" exceeds the 68/100 threshold while hand tracking falls below it. These means are reported without a significance test in this sentence.

> "With respect to Stage 2, the SUS scores for the Oculus Quest controller (M = 70.76/100, sd = 17.08) and Oculus Quest hand tracking (M = 58.84/100, sd = 23.24)."

## Discussion
Problems in the article itself, found on checking this page against it: The earlier 10-participant pilot is reported two ways: section 2 gives Valve Index 92.5 and HTC Vive 88.5, section 5.1 gives HTC Vive 92.50 and Valve Index 84.50; section 2 also gives higher TLX workload scores to the controllers (92.5, 89.16) than to the HoloLens (60.83) while calling them lower load.

## Related Claims

- [Technology acceptance was high for both VR variants, with the simpler controller-based VRlow rated significantly easier and more enjoyable than the hand-tracking VRhigh](vrlow-higher-technology-acceptance-than-vrhigh.md) — the general claim this finding bears on, with the studies behind it
- [SUS usability scores do not differ significantly between VR controller and hand-tracking input in VR intubation training](sus-no-difference-controllers-hand-tracking-vr-intubation.md) — related
- [Physical VR controllers (HTC Vive, Valve Index) received higher usability scores than Microsoft HoloLens 1 hand gesticulation in a virtual direct ophthalmoscopy examination (Stage 1, n=5)](vr-controllers-higher-sus-than-hololens-gesticulation-do.md) — related
- [The game condition received a descriptively higher System Usability Scale score than the video condition, with no statistically significant difference](gbl-sus-higher-not-significant.md) — related
- [Physical VR controllers required lower task workload than Microsoft HoloLens 1 hand gesticulation in the virtual DO examination (Stage 1)](controllers-lower-rtlx-workload-than-gesticulation.md) — related
- [Interaction time per procedure does not differ significantly between controller and hand-tracking input across all seven VR intubation procedures](interaction-time-no-difference-vr-procedures.md) — related
- [USEQ usefulness, ease of use, ease of learning, and satisfaction do not differ between controller and hand-tracking input](useq-no-difference-vr-intubation-input.md) — related
