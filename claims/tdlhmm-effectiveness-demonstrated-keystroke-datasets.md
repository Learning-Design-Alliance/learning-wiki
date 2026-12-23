---
type: claim
title: "The proposed model's effectiveness was demonstrated by applying it to actual keystroke log datasets"
description: "The proposed model's effectiveness was demonstrated by applying it to actual keystroke log datasets"
id: tdlhmm-effectiveness-demonstrated-keystroke-datasets
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-28
evidence_strength: weak
newest_evidence: 2020
source_checked: 2026-12-23
recheck_by: 2023
sources:
  - id: uto-2020
    resource: "https://doi.org/10.1007/s40593-019-00189-9"
    title: "Uto, M., Miyazawa, Y., Kato, Y., Nakajima, K., & Kuwata, H. (2020). Time- and Learner-Dependent Hidden Markov Model for Writing Process Analysis Using Keystroke Log Data. Int J Artif Intell Educ, 30, 271–298. https://doi.org/10.1007/s40593-019-00189-9"
    author: "Uto, M., Miyazawa, Y., Kato, Y., Nakajima, K., & Kuwata, H."
    q: 2
    i: "?"
    kind: design
    rigour: "?"
---

# The proposed model's effectiveness was demonstrated by applying it to actual keystroke log datasets

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r?` · `q2`
> **Currency** · newest study 2020 · checked against its sources 2026-12-23 (automated, 1 of 1 entry) · not reviewed by a person · **overdue for a recheck since 2023**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Applying the proposed time- and learner-dependent HMM to actual keystroke log datasets demonstrated its effectiveness for estimating writing-process sequence patterns. [→ Uto 2020](#uto-2020)

## Evidence

### Uto 2020

Uto, M., Miyazawa, Y., Kato, Y., Nakajima, K., & Kuwata, H. (2020). Time- and Learner-Dependent Hidden Markov Model for Writing Process Analysis Using Keystroke Log Data. Int J Artif Intell Educ, 30, 271–298. https://doi.org/10.1007/s40593-019-00189-9

`q2 · i?` · `design · r?`

The authors report a demonstration of the proposed model on "actual keystroke log datasets," stating "effectiveness of the proposed model" was shown; the full text selects the number of states by log-marginal likelihood, compares the model's estimated distributions with the correct ones by Jensen–Shannon divergence, and clusters writers by their estimated writing processes, finding higher product quality in one cluster than the other. No effect size for learning is involved.

> "We demonstrate effectiveness of the proposed model by applying it to actual keystroke log datasets."

## Discussion


## Related Claims
- [Instructor feedback based on writing subtask sequence patterns becomes problematic as the number of learners increases](manual-sequence-analysis-unscalable.md) — related
- [Binary classification of students who might need support from keystroke data only slightly exceeds the majority-class baseline (highest AUC 0.57)](keystroke-classification-weak-auc.md) — related
- [Which keystroke features correlate with writing grade changes across stages of the writing process: pause-variance and focus-shift features matter early, sentence-transition and event features later](keystroke-grade-correlations-vary-over-writing-stages.md) — related
- [Keystroke-feature regression models fail to predict final writing grade at any point during the writing process](keystroke-regression-does-not-beat-grade-baseline.md) — related
