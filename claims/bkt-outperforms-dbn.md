---
type: claim
title: "In a weather science game, Bayesian knowledge tracing classified skill mastery more accurately and consistently than a dynamic Bayesian network for most skills in simulated data"
description: "In a weather science game, Bayesian knowledge tracing classified skill mastery more accurately and consistently than a dynamic Bayesian network for most skills in simulated data"
id: bkt-outperforms-dbn
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-09
evidence_strength: mixed
newest_evidence: 2019
recheck_by: 2022
sources:
  - id: ying-cui-2019
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/397"
    title: "Ying Cui, Man-Wai Chu, Fu Chen (2019). Analyzing Student Process Data in Game-Based Assessments with Bayesian Knowledge Tracing and Dynamic Bayesian Networks. Journal of Educational Data Mining, Volume 11, No 1. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/397"
    author: Ying Cui, Man-Wai Chu, Fu Chen
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# In a weather science game, Bayesian knowledge tracing classified skill mastery more accurately and consistently than a dynamic Bayesian network for most skills in simulated data

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2019 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2022**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` With models fitted to 460 Grade 5 students' logs from the game Raging Skies, Bayesian knowledge tracing (BKT) had higher simulated classification accuracy and consistency than a dynamic Bayesian network (DBN) for the overall skill (accuracy .84 against .80, consistency .72 against .63) and for four of the six weather skills; wind speed was tied and cloud type slightly favoured the DBN. [→ Ying Cui 2019](#ying-cui-2019)

## Evidence

### Ying Cui 2019

Ying Cui, Man-Wai Chu, Fu Chen (2019). Analyzing Student Process Data in Game-Based Assessments with Bayesian Knowledge Tracing and Dynamic Bayesian Networks. Journal of Educational Data Mining, Volume 11, No 1. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/397

`q2 · i?` · `design · r2`

Comparison from the classification accuracy and consistency results (Table 6, Section 5.5). Each model was scored on 1,000 students simulated from that same model, so the comparison does not show which one tracks real students' mastery better. The DBN was also fitted only to each student's first completion of the game. The authors suggest the DBN may have had too many parameters for the sample and say the result may not generalise to other games.

> "In terms of the comparison of the performances between the two models, BKT tends to outperformance DBN across different skills."

## Discussion


## Related Claims
- [Bayesian knowledge tracing predicted Grade 5 students' first attempts at steps in a weather science game with 77% accuracy](bkt-fits-raging-skies-process-data.md) — related
- [Mastery classifications from a weather science game were accurate in simulated data but inconsistent across simulated repeat administrations for wind direction, cloud type and air movement](classification-accuracy-high-consistency-low.md) — related
- [BKT estimates show most students mastered wind direction and air movement but few mastered wind speed, precipitation type, or amount](bkt-mastery-profile-weather-skills.md) — related
- [DBN analysis shows wind direction and air movement reached the highest posterior mastery probabilities while other skills stayed flat or declined](dbn-posterior-mastery-over-time.md) — related
- [Learning curves show error rates decreased for wind direction, air movement, and cloud type but stayed high for wind speed and precipitation skills](bkt-learning-curves-skill-differences.md) — related
