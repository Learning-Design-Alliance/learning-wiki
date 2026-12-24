---
type: claim
title: "One meta-analysis reports that the effect of self-regulated learning does not differ by course type, strategy type, school level or learning context, but its printed statistics contradict this for all but strategy type"
description: "One meta-analysis reports that the effect of self-regulated learning does not differ by course type, strategy type, school level or learning context, but its printed statistics contradict this for all but strategy type"
id: srl-effect-no-significant-moderator-differences
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-02
evidence_strength: moderate
newest_evidence: 2024
source_checked: 2026-12-24
sources:
  - id: guntur-2024
    resource: "https://doi.org/10.24059/olj.v28i3.4025"
    title: "Guntur, M., & Purnomo, Y. W. (2024). A Meta-Analysis of Self-Regulated Learning Interventions Studies on Learning Outcomes in Online and Blended Environments. Online Learning Journal, 28(3). https://doi.org/10.24059/olj.v28i3.4025"
    author: "Guntur, M., & Purnomo, Y. W."
    q: 3
    i: "?"
    kind: quant-synthesis
    rigour: 2
---

# One meta-analysis reports that the effect of self-regulated learning does not differ by course type, strategy type, school level or learning context, but its printed statistics contradict this for all but strategy type

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · quant-synthesis `r2` · `q3`
> **Currency** · newest study 2024 · checked against its sources 2026-12-24 (automated, 1 of 1 entry) · not reviewed by a person

## Subclaims
`q3 i?` Categorical moderator analysis found no statistically significant variation in effect size across course type, SRL strategy, school level, or learning context (Qb < χ2; p > .05), but its table prints impossible p values for three of the four. [→ Guntur 2024](#guntur-2024)

## Evidence

### Guntur 2024

Guntur, M., & Purnomo, Y. W. (2024). A Meta-Analysis of Self-Regulated Learning Interventions Studies on Learning Outcomes in Online and Blended Environments. Online Learning Journal, 28(3). https://doi.org/10.24059/olj.v28i3.4025

`q3 · i?` · `quant-synthesis · r2`

Moderator analysis of the 15 included studies under the random effects model, using the Qbetween significance test across subgroups of course type, SRL strategy (Co, Me, Mx, Mo), school level, and learning context. The authors report that no moderator reached significance, but Table 3 prints p values above 1 for course type (Qb = 173.87, df 2, p = 1.75), school level (Qb = 161.69, df 3, p = 7.90) and learning context (Qb = 234.39, df 1, p = 6.55), and Qb values that large would be significant; only the strategy comparison (Qb = 3.098, df 3) fits the reported null.

> "Table 3 shows that no statistically significant variation exists in impact size across groups defined by course type, self-regulated approach, school level, and learning setting (Qb< χ2; p>.05)."

## Studies bearing on this claim

<!-- synthesis:start -->
*For whom, at which school level and in which subjects?* This table gathers the studies behind this claim and the 4 narrower claims that bear on it: **4 distinct studies** (3 quant-synthesis, 1 theoretical), `q2`–`q3`, 0 of 4 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Guntur 2024](https://doi.org/10.24059/olj.v28i3.4025) | q3 · quant-synthesis · r2 | i? | this claim |
| [Ergen 2017](https://doi.org/10.14689/ejer.2017.69.4) | q3 · quant-synthesis · r2 | i? | [The pooled effect of self-regulated learning does not differ significantly by school level](srl-effect-no-school-level-difference.md) (supports); [The pooled effect of self-regulated learning does not differ significantly by course type,](srl-effect-no-course-type-difference.md) (supports) |
| [Mathias Allemand 2026](https://doi.org/10.1007/s10648-026-10127-6) | q2 · theoretical · r3 | i? | [SRL intervention effects are moderated by delivery agent, duration, domain, and student ag](srl-intervention-moderators-agent-domain-age.md) (counts against) |
| [Theobald 2021](https://doi.org/10.1016/j.cedpsych.2021.101976) | q3 · quant-synthesis · r? | i? | [SRL training programs based on a metacognitive theoretical background show larger effects ](metacognitive-theory-background-larger-achievement-effects.md) (counts against) |
<!-- synthesis:end -->

## Discussion
Problems in the article itself, found on checking this page against it: Table 3 prints p values above 1 (1.75, 7.90, 6.55) beside Qb values of 173.87, 161.69 and 234.39, yet reports no moderator as significant; the text also counts 21 effect-size categories (5 low, 9 moderate, 7 large) for 15 studies.

## Related Claims
- [SRL interventions combining metacognitive, cognitive, and motivational components were most frequent and, per the authors, had the greatest impact](mixed-srl-strategy-interventions-greatest-impact.md) — related
- [The pooled effect of self-regulated learning does not differ significantly by course type, though mathematics shows the largest descriptive effect](srl-effect-no-course-type-difference.md) — a narrower finding that bears on this claim
- [The pooled effect of self-regulated learning does not differ significantly by school level](srl-effect-no-school-level-difference.md) — a narrower finding that bears on this claim
- [The pooled effect of self-regulated learning does not differ significantly by strategy type (cognitive, metacognitive, resource management, motivational)](srl-effect-no-strategy-type-difference.md) — a narrower finding that bears on this claim
- [In a meta-analysis of 15 intervention and association studies, self-regulated learning had a moderate pooled effect size (0.65) on learning outcomes in online and blended environments](srl-interventions-moderate-effect-online-blended.md) — related
- [Most study, measurement, and intervention moderators did not explain significant variance in SRL intervention effect sizes](srl-intervention-moderators-most-nonsignificant.md) — possibly the same claim (merge candidate)
- [Extra time on task and task motivation are proposed, but untested, explanations for part of the effect of self-regulated learning interventions on achievement](task-motivation-time-on-task-moderators-hypothesis.md) — related
- [School level significantly moderates effects: AI-enabled personalized STEM education is more effective in junior and senior high school than in kindergarten](school-level-moderates-ai-stem-effects.md) — reports the opposite
