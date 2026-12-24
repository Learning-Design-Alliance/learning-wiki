---
type: claim
title: Segmentation increases learning time
description: Segmentation increases learning time
id: segmenting-increases-learning-time
aliases: [segmented-conditions-longer-completion-time]
status: review
generated:
  by: claude/unspecified
  at: 2026-12-24
evidence_strength: moderate
newest_evidence: 2025
source_checked: 2026-12-24
sources:
  - id: rey-2019
    resource: "https://doi.org/10.1007/s10648-018-9456-4"
    title: "Rey, G.D., Beege, M., Nebel, S., Wirzberger, M., Schmitt, T.H., & Schneider, S. (2019). A Meta-analysis of the Segmenting Effect. Educational Psychology Review, 31, 389–419. https://doi.org/10.1007/s10648-018-9456-4"
    author: "Rey, G.D., Beege, M., Nebel, S., Wirzberger, M., Schmitt, T.H., & Schneider, S."
    q: 3
    i: "?"
    kind: quant-synthesis
    rigour: "?"
  - id: wyssenbach-et-al-2025
    resource: "https://doi.org/10.1007/s10055-025-01186-1"
    title: "Wyssenbach, T., Kaufmann, K., & Schwaninger, A. (2025). Segmentation influences learning: A study of knowledge acquisition through virtual reality and 2D video with airport security screeners. *Virtual Reality, 29*(3), 107. [https://doi.org/10.1007/s10055-025-01186-1](https://doi.org/10.1007/s10055-025-01186-1)"
    author: "Wyssenbach, T., Kaufmann, K., & Schwaninger, A."
    q: 3
    i: "?"
    n: 130 airport security screeners in the four lesson groups
    kind: causal
    rigour: 2
---

# Segmentation increases learning time

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 1 causal `r2`, 1 quant-synthesis `r?` · `q3` · n=130 airport security screeners in the four lesson groups
> **Currency** · newest study 2025 · checked against its sources 2026-12-24 (automated, 2 of 2 entries) · not reviewed by a person

## Subclaims

`q3 i?` Segmented multimedia instruction increases learning time relative to continuous presentation. [→ Rey 2019](#rey-2019)
`q3 i?` Screeners took about a minute longer to finish an 11-minute lesson when it was split into segments they started themselves. [→ Wyssenbach et al. 2025](#wyssenbach-et-al-2025)

`q3 i?` Segmented groups took more time overall and for each relevant content segment (segments 1 to 13). [→ Thomas Wyssenbach 2025](#wyssenbach-et-al-2025)

## Evidence

### Rey 2019

Rey, G.D., Beege, M., Nebel, S., Wirzberger, M., Schmitt, T.H., & Schneider, S. (2019). A Meta-analysis of the Segmenting Effect. Educational Psychology Review, 31, 389–419. https://doi.org/10.1007/s10648-018-9456-4

`q3 · i?` · `quant-synthesis · r?`

The meta-analysis reports that segmentation "increases learning time"; no magnitude or test statistic for this outcome is printed in the available text.

> "Segmentation also reduces the overall cognitive load and increases learning time."

### Wyssenbach et al. 2025

Wyssenbach, T., Kaufmann, K., & Schwaninger, A. (2025). Segmentation influences learning: A study of knowledge acquisition through virtual reality and 2D video with airport security screeners. *Virtual Reality, 29*(3), 107. [https://doi.org/10.1007/s10055-025-01186-1](https://doi.org/10.1007/s10055-025-01186-1)

`q3 · randomised experiment` · `i? · no effect size reported` · `n=130 airport security screeners in the four lesson groups` · `causal · r2`

At an airport, 130 security screeners were randomly assigned to a lesson on 3D scanning as 2D video or in a virtual reality headset, played continuously or in 14 segments that learners started themselves. Logged time on the learning content was longer in the segmented versions: 700.42 against 644.53 seconds for video and 701.25 against 644.70 seconds in virtual reality, all ps < 0.001, one-tailed. The segmented times include the time learners took to start the next segment.

> "participants in the segmented conditions took more time to complete the learning content than in the continuous condition (all ps < 0.001"

<!-- merged 2026-12-24 from segmented-conditions-longer-completion-time: that page's entry for this study, which differed from the one above, kept verbatim.
### Thomas Wyssenbach 2025

Thomas Wyssenbach, Kaspar Kaufmann, Adrian Schwaninger. (2025). Segmentation influences learning: a study of knowledge acquisition through virtual reality and 2D video with airport security screeners. Virtual Reality. https://doi.org/10.1007/s10055-025-01186-1

`q3 · i?` · `causal · r2`

Logged completion times in the 130-participant experiment showed segmented conditions took longer overall (all ps < 0.001) and per segment; for 2D video groups all ps < 0.001 and for HMD VR groups all ps < 0.05 on one-tailed t-tests. No effect size was printed, so impact is coded i? (no magnitude reported; not a null effect).

> "As expected, participants in the segmented conditions took more time to complete the learning content than in the continuous condition (all ps < 0.001; t-tests, one-tailed) and for each of the relevant content segments (segment 1 to 13; for 2D video groups, all ps < 0.001; for HMD VR groups, all ps < 0.05; t-tests, one-tailed)."
-->

## Studies bearing on this claim

<!-- synthesis:start -->
*What does segmenting cost, and where does it add little?* This table gathers the studies behind this claim and the 2 narrower claims that bear on it: **7 distinct studies** (4 associational, 2 quant-synthesis, 1 causal), `q2`–`q3`, 1 of 7 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Rey 2019](https://doi.org/10.1007/s10648-018-9456-4) | q3 · quant-synthesis · r? | i? | this claim |
| [Wyssenbach et al. 2025](https://doi.org/10.1007/s10055-025-01186-1) | q3 · causal · r2 | i? | this claim |
| [Adesope 2012](https://doi.org/10.1037/a0026147) | q3 · quant-synthesis · r3 | i2 | [Nonsegmented spoken–written presentations show a larger advantage over spoken-only present](segmentation-moderates-verbal-redundancy.md) (qualifies) |
| [Kazuki Kawamura 2026](https://doi.org/10.48550/arxiv.2608.08990) | q2 · associational · r? | i? | [MOOC video engagement declines with video length, with median engagement under half the du](mooc-engagement-declines-with-video-length.md) (qualifies) |
| [Lagerstrom et al. 2015](https://doi.org/10.18260/p.24895) | q2 · associational · r2 | i? | [MOOC video engagement declines with video length, with median engagement under half the du](mooc-engagement-declines-with-video-length.md) (qualifies) |
| [Xie et al. 2018](https://doi.org/10.48550/arxiv.1803.01698) | q2 · associational · r1 | i? | [MOOC video engagement declines with video length, with median engagement under half the du](mooc-engagement-declines-with-video-length.md) (qualifies) |
| [Haugsbakken 2026](https://doi.org/10.3389/feduc.2026.1895636) | q2 · associational · r1 | i? | [MOOC video engagement declines with video length, with median engagement under half the du](mooc-engagement-declines-with-video-length.md) (qualifies) |
<!-- synthesis:end -->

## Discussion

Problems in the article itself, found on checking this page against it: abstract only

The experiment that logged time directly agrees with the meta-analysis: segments that learners start themselves add time, about a minute on an 11-minute lesson. Longer time did not bring better learning there: the segmented group scored lower on objective knowledge.

## Related Claims

- [Segmenting multimedia instruction into learner-paced segments improves retention and transfer performance with small-to-medium effects](segmenting-improves-multimedia-learning.md) — the general claim this finding bears on, with the studies behind it

- [Cognitive Load Management](cognitive-load-management.md) — a broader claim this one bears on
- [The segmenting, cognitive-load, and learning-time effects are confirmed for system-paced segmentation](segmenting-effects-confirmed-system-paced.md) — a narrower finding that bears on this claim
- [Learner control substantially increases time-on-task in animated multimedia instruction](learner-control-increases-time-on-task.md) — related
- [Continuous presentation produced significantly higher Objective Knowledge than segmented presentation, contradicting the segmenting principle](continuous-beats-segmented-objective-knowledge.md) — the same screener study: longer time, lower knowledge score
