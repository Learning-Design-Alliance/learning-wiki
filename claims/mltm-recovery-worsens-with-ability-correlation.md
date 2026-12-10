---
type: claim
title: MLTM difficulty-parameter recovery worsens as the correlation between abilities increases, requiring quite distinct dimensions or large amounts of data
description: MLTM difficulty-parameter recovery worsens as the correlation between abilities increases, requiring quite distinct dimensions or large amounts of data
id: mltm-recovery-worsens-with-ability-correlation
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2003
recheck_by: 2006
sources:
  - id: bolt-and-lall-2003
    resource: "https://doi.org/10.1177/0146621603258350"
    title: "Daniel M. Bolt and Venessa F. Lall (2003). Estimation of Compensatory and Noncompensatory Multidimensional Item Response Models Using Markov Chain Monte Carlo. Applied Psychological Measurement, 27(6), 395-414. https://doi.org/10.1177/0146621603258350"
    author: Daniel M. Bolt and Venessa F. Lall
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: bolt-and-lall-2003-2
    resource: "https://doi.org/10.1177/0146621603258350"
    title: "Daniel M. Bolt and Venessa F. Lall (2003). Estimation of Compensatory and Noncompensatory Multidimensional Item Response Models Using Markov Chain Monte Carlo. Applied Psychological Measurement, 27(6), 395-414. https://doi.org/10.1177/0146621603258350"
    author: Daniel M. Bolt and Venessa F. Lall
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# MLTM difficulty-parameter recovery worsens as the correlation between abilities increases, requiring quite distinct dimensions or large amounts of data

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2003 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2006**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` MLTM parameters are estimated well only when the dimensions are quite distinct or when a large amount of data, in the form of many examinees and many items per examinee, is available. [→ Bolt and & Lall 2003](#bolt-and-lall-2003)
`q2 i?` MLTM recovery at the highest simulated ability correlation improved considerably when the number of examinees was increased to 3,000 and items to 50. [→ Bolt and & Lall 2003 (2)](#bolt-and-lall-2003-2)

## Evidence

### Bolt and & Lall 2003

Daniel M. Bolt and Venessa F. Lall (2003). Estimation of Compensatory and Noncompensatory Multidimensional Item Response Models Using Markov Chain Monte Carlo. Applied Psychological Measurement, 27(6), 395-414. https://doi.org/10.1177/0146621603258350

`q2 · i?` · `design · r2`

Monte Carlo simulation of two-dimensional MLTM estimation varying sample size, number of items, and latent ability correlation; RMSE results led the authors to conclude that "the dimensions must be quite distinct, or a large amount of data" is needed for good MLTM estimation.

> "It would thus appear that for the parameters of the MLTM to be estimated well, the dimensions must be quite distinct, or a large amount of data (in the form of many examinees and many items per examinee) is needed."

### Bolt and & Lall 2003 (2)

Daniel M. Bolt and Venessa F. Lall (2003). Estimation of Compensatory and Noncompensatory Multidimensional Item Response Models Using Markov Chain Monte Carlo. Applied Psychological Measurement, 27(6), 395-414. https://doi.org/10.1177/0146621603258350

`q2 · i?` · `design · r2`

Same simulation study, with Figure 3 scatterplots of generating versus estimated MLTM difficulty parameters; recovery at the highest ability correlation "improves considerably" when the number of examinees (3,000) and items (50) are both increased.

> "However, recovery improves considerably for *ρθ*1*,θ*2 = *.*6 when both increasing the number of examinees (3,000) and items (50)."

## Discussion


## Related Claims
- [Mltm Harder To Estimate Than M2Pl](mltm-harder-to-estimate-than-m2pl.md)
- [English usage test items reflect dimensionally distinct word usage and punctuation skills under both M2PL and MLTM fits](english-usage-dimensions-word-usage-punctuation.md) — related
- [GLTM contains both component outcomes and complexity factors in a single model and may be applied to data that neither LLTM nor MLTM can handle](gltm-single-model-component-outcomes-complexity-factors.md) — related
- [Simulated-data study shows difficulty and skill are estimated from few data, while discrimination and variance require far more (at least 30 solvers; 50 problems and 150 students)](simulation-data-requirements-parameter-estimation.md) — related
- [In the Pychometrik item parameter recovery simulation across 27 conditions (Grades K-8, sample sizes 500, 1,000, and 2,000), recovery accuracy increased with sample size and was best for Grade 8 simulees](pychometrik-recovery-sample-size-and-grade-effects.md) — related
- [Estimated initial ability and modifiability show a negative bias in their correlation even when generated as uncorrelated](mrmlc-estimate-correlation-negative-bias.md) — related
- [A partial Bayes factor cross-validation criterion identifies the generating MIRT model in simulation, though the M2PL also fits MLTM data closely](partial-bayes-factor-identifies-generating-mirt-model.md) — related
- [A simulation study was conducted to evaluate parameter recovery for the item-family model](item-family-model-parameter-recovery-simulation.md) — related
- [SPARFA-Trace parameter estimation improves as the number of learners increases, remaining accurate even with 50 learners](sparfa-trace-parameter-estimation-scales-with-learners.md) — related
