---
type: claim
title: Violent crowd behavior in a virtual train station shifts self-reported affect toward a more negative and aroused profile compared to non-violent crowd behavior, regardless of immersion
description: Violent crowd behavior in a virtual train station shifts self-reported affect toward a more negative and aroused profile compared to non-violent crowd behavior, regardless of immersion
id: violent-virtual-crowd-negative-affect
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
    i: 2
    kind: causal
    rigour: 2
  - id: massimiliano-pascoli-2026-2
    resource: "https://doi.org/10.1109/TVCG.2026.3747472"
    title: "Massimiliano Pascoli, Fabio Buttussi, and Luca Chittaro. (2026). Psychophysiological Effects of Violent and Non-Violent Crowd Behavior Simulation in Immersive and Non-Immersive Virtual Environments. IEEE Transactions on Visualization and Computer Graphics. https://doi.org/10.1109/TVCG.2026.3747472"
    author: Massimiliano Pascoli, Fabio Buttussi, and Luca Chittaro
    q: 3
    i: 3
    kind: causal
    rigour: 2
---

# Violent crowd behavior in a virtual train station shifts self-reported affect toward a more negative and aroused profile compared to non-violent crowd behavior, regardless of immersion

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q3` · `i2`–`i3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i2` Participants reported more negative emotional valence in the violent condition (SAM-VAL F(1,72)=11.21, p=0.001, η2p=0.13, medium). [→ Massimiliano Pascoli 2026](#massimiliano-pascoli-2026)
`q3 i3` Negative affect was higher and positive affect lower in the violent condition (PANAS-NA η2p=0.32, large). [→ Massimiliano Pascoli 2026 (2)](#massimiliano-pascoli-2026-2)

## Evidence

### Massimiliano Pascoli 2026

Massimiliano Pascoli, Fabio Buttussi, and Luca Chittaro. (2026). Psychophysiological Effects of Violent and Non-Violent Crowd Behavior Simulation in Immersive and Non-Immersive Virtual Environments. IEEE Transactions on Visualization and Computer Graphics. https://doi.org/10.1109/TVCG.2026.3747472

`q3 · i2` · `causal · r2`

Two-way 2x2 repeated-measures ANOVA on questionnaire data from the user study with 74 participants (within-subjects Violence, between-subjects VE Immersivity). The main effect of Violence in SAM-VAL was statistically significant (F(1,72)=11.21, p=0.001, η2p=0.13, medium effect size); the article reads the lower violent-condition score as more negative emotion, although its measures section says higher values indicate "negative valence of perceived emotions", so the coding direction is inconsistent in the article.

> "SAM-VAL was higher in the nV condition (M=6.58, SD=1.50) than the V condition (M=5.89, SD=1.65)."

### Massimiliano Pascoli 2026 (2)

Massimiliano Pascoli, Fabio Buttussi, and Luca Chittaro. (2026). Psychophysiological Effects of Violent and Non-Violent Crowd Behavior Simulation in Immersive and Non-Immersive Virtual Environments. IEEE Transactions on Visualization and Computer Graphics. https://doi.org/10.1109/TVCG.2026.3747472

`q3 · i3` · `causal · r2`

Same 74-participant repeated-measures ANOVA: the main effect of Violence in PANAS-NA was significant (F(1,72)=34.11, p<0.001, η2p=0.32, large effect size), and PANAS-PA was higher in the nV condition (F(1,72)=5.61, p=0.021, η2p=0.07). As printed in the article, the PANAS-NA sentence reports the nV mean as 29.04, matching the PANAS-PA nV value, an apparent typo in the article.

> "PANAS-NA was higher in the V condition (M=16.54, SD=5.89) than the nV condition (M=29.04, SD=7.36)."

## Discussion
Problems in the article itself, found on checking this page against it: The article contradicts itself on two SAM scales: it says higher valence scores mean more negative emotion and higher arousal scores mean less arousal, but interprets the means the opposite way. One PANAS sentence also prints the wrong mean for the non-violent condition (29.04; Table 2 gives 14.03 and 13.05).

## Related Claims
- [Violent crowd behavior reduces mean BVP amplitude, indicating a stress-related autonomic shift, while the HF interaction showed no significant post hoc differences](mnbvpa-violence-autonomic-shift.md) — related
- [Violent crowds raise self-reported arousal and immersive displays raise arousal independently of violence](sam-arousal-violence-immersivity.md) — a narrower finding that bears on this claim
- [Violent crowd behavior reduces perceived realism, general presence, and crowd plausibility compared to non-violent crowd behavior, regardless of immersion](violent-crowd-reduces-realism-plausibility.md) — related
- [Social presence did not differ significantly across violence or immersivity conditions, supporting the hypothesis of no substantial social presence differences](social-presence-no-difference-crowd-simulation.md) — related
- [Effortful regulation is maximized at moderate levels of emotional and physiological reactivity and declines at very low or very high levels](inverted-u-arousal-executive-function.md) — a broader claim this one bears on
- [Calm Tinkerers display significantly lower negative valence and arousal than Silent Wanderers, while Expressive Explorers show high arousal and negative valence similar to Silent Wanderers](affect-distinguishes-calm-tinkerers-from-silent-wanderers.md) — related
