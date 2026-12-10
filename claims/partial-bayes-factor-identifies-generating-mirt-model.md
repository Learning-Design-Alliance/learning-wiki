---
type: claim
title: A partial Bayes factor cross-validation criterion identifies the generating MIRT model in simulation, though the M2PL also fits MLTM data closely
description: A partial Bayes factor cross-validation criterion identifies the generating MIRT model in simulation, though the M2PL also fits MLTM data closely
id: partial-bayes-factor-identifies-generating-mirt-model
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

# A partial Bayes factor cross-validation criterion identifies the generating MIRT model in simulation, though the M2PL also fits MLTM data closely

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2003 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2006**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` When M2PL data were simulated, the M2PL produced the higher marginal cross-validation log-likelihood all 20 times. [→ Bolt and & Lall 2003](#bolt-and-lall-2003)
`q2 i?` When MLTM data were simulated, the MLTM produced the higher marginal cross-validation log-likelihood 19 of 20 times, with an average log(BF) of −29. [→ Bolt and & Lall 2003 (2)](#bolt-and-lall-2003-2)

## Evidence

### Bolt and & Lall 2003

Daniel M. Bolt and Venessa F. Lall (2003). Estimation of Compensatory and Noncompensatory Multidimensional Item Response Models Using Markov Chain Monte Carlo. Applied Psychological Measurement, 27(6), 395-414. https://doi.org/10.1177/0146621603258350

`q2 · i?` · `design · r2`

Simulation study of the partial Bayes factor criterion, in which cross-validation data sets were simulated from each fitted model's item parameters; with M2PL-generated data, "the M2PL produced the higher marginal cross-validation log-likelihood all 20 times".

> "When the M2PL is the generating model, the M2PL produced the higher marginal cross-validation log-likelihood all 20 times."

### Bolt and & Lall 2003 (2)

Daniel M. Bolt and Venessa F. Lall (2003). Estimation of Compensatory and Noncompensatory Multidimensional Item Response Models Using Markov Chain Monte Carlo. Applied Psychological Measurement, 27(6), 395-414. https://doi.org/10.1177/0146621603258350

`q2 · i?` · `design · r2`

Same simulation study with MLTM-generated cross-validation data sets; "the MLTM produced the higher marginal cross-validation log-likelihood 19 of 20 times", with an average log(BF) of −29, so the correct model was almost always identified.

> "When the MLTM is the generating model, the MLTM produced the higher marginal cross-validation log-likelihood 19 of 20 times, with an average *log(BF)* of −29 (= −16117 − *(*−16088*)*)."

## Discussion


## Related Claims
- [M2Pl Preferred English Usage Test](m2pl-preferred-english-usage-test.md)
- [English usage test items reflect dimensionally distinct word usage and punctuation skills under both M2PL and MLTM fits](english-usage-dimensions-word-usage-punctuation.md) — related
- [Real-data MLTM difficulty estimates carry much larger standard errors than M2PL estimates, indicating generally more difficult parameter recovery](mltm-harder-to-estimate-than-m2pl.md) — related
- [MLTM difficulty-parameter recovery worsens as the correlation between abilities increases, requiring quite distinct dimensions or large amounts of data](mltm-recovery-worsens-with-ability-correlation.md) — related
