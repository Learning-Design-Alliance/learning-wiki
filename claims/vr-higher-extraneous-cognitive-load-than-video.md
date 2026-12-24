---
type: claim
title: VR induces higher extraneous cognitive load than video, and extraneous load is negatively associated with self-efficacy
description: VR induces higher extraneous cognitive load than video, and extraneous load is negatively associated with self-efficacy
id: vr-higher-extraneous-cognitive-load-than-video
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2023
source_checked: 2026-12-23
sources:
  - id: yizhen-huang-2023
    resource: "https://doi.org/10.1111/bjet.13254"
    title: "Yizhen Huang, Eric Richter, Thilo Kleickmann, Dirk Richter. (2023). Comparing video and virtual reality as tools for fostering interest and self-efficacy in classroom management: Results of a pre-registered experiment. British Journal of Educational Technology. https://doi.org/10.1111/bjet.13254"
    author: Yizhen Huang, Eric Richter, Thilo Kleickmann, Dirk Richter
    q: 3
    i: 2
    kind: causal
    rigour: 2
---

# VR induces higher extraneous cognitive load than video, and extraneous load is negatively associated with self-efficacy

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q3` · `i2` medium
> **Currency** · newest study 2023 · checked against its sources 2026-12-23 (automated, 1 of 1 entry) · not reviewed by a person

## Subclaims
`q3 i2` The VR group reported higher extraneous cognitive load than the video group (η2 = 0.08), and extraneous load correlated negatively with self-efficacy (r = −0.33). [→ Yizhen Huang 2023](#yizhen-huang-2023)

## Evidence

### Yizhen Huang 2023

Yizhen Huang, Eric Richter, Thilo Kleickmann, Dirk Richter. (2023). Comparing video and virtual reality as tools for fostering interest and self-efficacy in classroom management: Results of a pre-registered experiment. British Journal of Educational Technology. https://doi.org/10.1111/bjet.13254

`q3 · i2` · `causal · r2`

ANCOVA on posttest extraneous cognitive load with teaching experience and VR experience as covariates in the randomized experiment; the VR group scored higher, and neither covariate was significant. Extraneous load was also significantly negatively associated with self-efficacy (r = −0.33, p = 0.023).

> "The VR group (EMM = 1.74, SE = 0.07) reported higher extraneous cognitive load than the video group (EMM = 1.47, SE = 0.07), F(1, 87) = 8.28, p = 0.005, η2 = 0.08 (medium to large effect size)"

## Studies bearing on this claim

<!-- synthesis:start -->
*Does teaching in virtual reality load learners more than video, a screen or an ordinary lesson?* This table gathers the studies behind this claim and the 5 narrower claims that bear on it: **6 distinct studies** (3 causal, 2 review, 1 quant-synthesis), `q2`–`q3`, 2 of 6 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Yizhen Huang 2023](https://doi.org/10.1111/bjet.13254) | q3 · causal · r2 | i2 | this claim |
| Muhammad Shahzad 2026 | q2 · review · r2 | i3 | [A university science-lab experiment found higher presence (d = 1.30) with lower learning (](ivr-presence-higher-learning-lower-science-lab.md) (supports) |
| [Hamilton et al. 2021](https://doi.org/10.1007/s40692-020-00169-2) | q2 · review · r3 | i? | [Two science studies found I-VR produced significantly poorer test scores than non-immersiv](ivr-detrimental-cognitive-load-studies.md) (supports) |
| [Kaplan-Rakowski 2026](https://doi.org/10.1007/s11423-026-10676-1) | q3 · causal · r2 | i? | [VR and video instruction groups reported comparable cognitive load in the anatomy lesson](vr-video-comparable-cognitive-load.md) (counts against) |
| [Huda S. Alazmi · Ghader M. Alemtairy 2024](https://doi.org/10.1007/s10639-024-12682-3) | q2 · causal · r1 | i? | [Students learning social studies via IVR experienced significantly lower overall cognitive](ivr-lower-cognitive-load-social-studies.md) (counts against) |
| [José Gabriel Soriano-Sánchez 2025](https://doi.org/10.3390/educsci15101289) | q2 · quant-synthesis · r1 | i? | [An immersive virtual reality classroom in Primary Education significantly improved student](ivr-classroom-primary-science-motivation-performance.md) (counts against) |
<!-- synthesis:end -->

## Discussion
Problems in the article itself, found on checking this page against it: The ANCOVA on extraneous cognitive load reports F(1, 87), but the measure was taken once from 47 participants, which allows about 43 error degrees of freedom; the test appears to count each participant twice, so its p value and eta squared are doubtful.

## Learner Variables
- [Working Memory](../learner-variables/working-memory.md) — outcome: measured as an outcome of the instruction studied

## Related Claims
- [A pilot study found that using multiple real tools in VR induces high cognitive load because users must learn, transport, and replace the tools](pilot-multiple-tools-cognitive-load.md) — related
- [Student teachers' triggered interest and self-efficacy in classroom management also rose from pretest to posttest with a video task, by less than with VR](video-also-improves-interest-and-self-efficacy.md) — related
- [Within IVR teaching, presence correlates with most CAMIL affective and cognitive factors while agency correlates only with interest and cognitive load](presence-agency-camil-correlations.md) — related
- [Extraneous cognitive load is negatively associated with autonomous motivation and positively with disengagement, while intrinsic load is negatively associated with motivation, engagement, and achievement](cognitive-load-negatively-associated-motivation-engagement.md) — related
- [Immersion in virtual reality adds extraneous load yet can boost transfer, enjoyment, and motivation, with no significant effect on retention](immersion-cost-benefit-transfer-motivation.md) — a narrower finding that bears on this claim
- [VR simulation produces larger increments in triggered interest in classroom management than a video viewing task among student teachers](vr-higher-triggered-interest-than-video-classroom-management.md) — related
- [Refinements of CAMIL indicate immersion and interactivity independently shape VR learning outcomes, and poorly designed interactivity can increase cognitive load without improving learning](vr-immersion-interactivity-independent-poor-interactivity-load.md) — related
