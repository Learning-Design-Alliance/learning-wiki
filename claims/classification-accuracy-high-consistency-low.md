---
type: claim
title: "Mastery classifications from a weather science game were accurate in simulated data but inconsistent across simulated repeat administrations for wind direction, cloud type and air movement"
description: "Mastery classifications from a weather science game were accurate in simulated data but inconsistent across simulated repeat administrations for wind direction, cloud type and air movement"
id: classification-accuracy-high-consistency-low
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-09
evidence_strength: moderate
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

# Mastery classifications from a weather science game were accurate in simulated data but inconsistent across simulated repeat administrations for wind direction, cloud type and air movement

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2019 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2022**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` For the game Raging Skies, simulated classification accuracy ranged from .75 to 1.00 for Bayesian knowledge tracing (BKT) and from .74 to 1.00 for a dynamic Bayesian network (DBN), but consistency was low for wind direction (.58 BKT, .46 DBN), cloud type (.38, .40) and air movement (.50, .43), so a second administration might classify the same student differently. [→ Ying Cui 2019](#ying-cui-2019)

## Evidence

### Ying Cui 2019

Ying Cui, Man-Wai Chu, Fu Chen (2019). Analyzing Student Process Data in Game-Based Assessments with Bayesian Knowledge Tracing and Dynamic Bayesian Networks. Journal of Educational Data Mining, Volume 11, No 1. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/397

`q2 · i?` · `design · r2`

Both models were fitted to logs from 460 Grade 5 students; 1,000 mastery profiles simulated from each model were then classified by that model to compute accuracy and consistency (Table 6). Accuracy here means agreement with the simulated profiles, not with any outside test of the students. The DBN was also inconsistent for precipitation amount (.46, against .88 for BKT).

> "the classification accuracy indices across different skills were relatively high, ranging from .75 to 1.00 for BKT, and from .74 to 1.00 for DBN"

## Discussion


## Related Claims
- [In a weather science game, Bayesian knowledge tracing classified skill mastery more accurately and consistently than a dynamic Bayesian network for most skills in simulated data](bkt-outperforms-dbn.md) — related
- [Learning curves show error rates decreased for wind direction, air movement, and cloud type but stayed high for wind speed and precipitation skills](bkt-learning-curves-skill-differences.md) — related
- [DBN analysis shows wind direction and air movement reached the highest posterior mastery probabilities while other skills stayed flat or declined](dbn-posterior-mastery-over-time.md) — related
- [BKT estimates show most students mastered wind direction and air movement but few mastered wind speed, precipitation type, or amount](bkt-mastery-profile-weather-skills.md) — related
- [Bayesian knowledge tracing predicted Grade 5 students' first attempts at steps in a weather science game with 77% accuracy](bkt-fits-raging-skies-process-data.md) — related
- [Applied to GED data, the simulation method yields consistency estimates similar to the split-half approach and accuracy estimates for the overall rule](ged-simulation-classification-accuracy-estimates.md) — a broader claim this one bears on
