---
type: claim
title: "Heart-rate variability (SDNN and RMSSD) was lower with an immersive headset than with a desktop display, which the authors read as higher physiological stress"
description: "Heart-rate variability (SDNN and RMSSD) was lower with an immersive headset than with a desktop display, which the authors read as higher physiological stress"
id: hrv-immersivity-sdnn-rmssd
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: massimiliano-pascoli-2026
    resource: "https://doi.org/10.1109/TVCG.2026.3747472"
    title: "Massimiliano Pascoli, Fabio Buttussi, and Luca Chittaro. (2026). Psychophysiological Effects of Violent and Non-Violent Crowd Behavior Simulation in Immersive and Non-Immersive Virtual Environments. IEEE Transactions on Visualization and Computer Graphics. https://doi.org/10.1109/TVCG.2026.3747472"
    author: Massimiliano Pascoli, Fabio Buttussi, and Luca Chittaro
    q: 3
    i: 3
    kind: causal
    rigour: 2
---

# Heart-rate variability (SDNN and RMSSD) was lower with an immersive headset than with a desktop display, which the authors read as higher physiological stress

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q3` · `i3` large
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i3` SDNN was higher in the niVE than the iVE condition (F(1,72)=20.65, p<0.001, η2p=0.23, large). [→ Massimiliano Pascoli 2026](#massimiliano-pascoli-2026)
`q3 i2` The Violence x VE Immersivity interaction on SDNN was significant (η2p=0.06), with nV-niVE higher than nV-iVE in post hoc tests. [→ Massimiliano Pascoli 2026](#massimiliano-pascoli-2026)

## Evidence

### Massimiliano Pascoli 2026

Massimiliano Pascoli, Fabio Buttussi, and Luca Chittaro. (2026). Psychophysiological Effects of Violent and Non-Violent Crowd Behavior Simulation in Immersive and Non-Immersive Virtual Environments. IEEE Transactions on Visualization and Computer Graphics. https://doi.org/10.1109/TVCG.2026.3747472

`q3 · i3` · `causal · r2`

HRV time-domain analysis of BVP-derived indices in the 74-participant study: the main effect of VE Immersivity in SDNN was significant (F(1,72)=20.65, p<0.001, η2p=0.23, large), and the Violence x VE Immersivity interaction was significant (F(1,72)=4.38, p=0.04, η2p=0.06, small effect size). RMSSD showed a parallel main effect (F(1,72)=16.10, p<0.001, η2p=0.18, large). The authors read lower variability as stress and say discomfort from the headset could contribute.

> "Post hoc tests showed that in the nV condition, there is a statistically significant difference between the iVE condition and the niVE condition (t(72) = −4.02, p =< 0.001,d = 0.47 indicating a small effect size), with the nV-niVE condition (M=8.39, SD=26.48) being higher than the nV-iVE condition (M=-15.53, SD=24.61)."

## Discussion
Problems in the article itself, found on checking this page against it: The article contradicts itself on two SAM scales: it says higher valence scores mean more negative emotion and higher arousal scores mean less arousal, but interprets the means the opposite way. One PANAS sentence also prints the wrong mean for the non-violent condition (29.04; Table 2 gives 14.03 and 13.05).

## Related Claims
- [Violent crowds raise self-reported arousal and immersive displays raise arousal independently of violence](sam-arousal-violence-immersivity.md) — related
- [HRV time-domain metrics (SDNN, RMSSD, AVNN) decrease significantly during surgical procedures under stress](hrv-time-metrics-decrease-under-surgical-stress.md) — related
- [Immersive VR increases self-reported involvement but not presence overall, with no Violence x Immersivity interaction on presence](ive-increases-involvement-partial-presence.md) — related
- [Violent crowd behavior reduces mean BVP amplitude, indicating a stress-related autonomic shift, while the HF interaction showed no significant post hoc differences](mnbvpa-violence-autonomic-shift.md) — related
- [Positive performance changes during VR buzzwire training are linked to higher physiological arousal](arousal-performance-link-vr-motor-training.md) — related
- [Slow-paced breathing shows no significant Time-by-Group effects on perceived stress, RMSSD, SDNN, or verbal fluency in simulated CPR](spb-no-effect-stress-hrv-fluency.md) — related
- [An adaptive COVID-19 simulation intervention increased heart rate variability (reduced physiologic stress) in emergency physicians during clinical shifts immediately following the intervention](adaptive-simulation-reduced-physiologic-stress-hrv.md) — related
