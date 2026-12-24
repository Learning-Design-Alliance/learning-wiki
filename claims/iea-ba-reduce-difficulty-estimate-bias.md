---
type: claim
title: "In a simulation, two adjustments based on semi-supervised deep learning estimated item difficulty more accurately than fitting a 2PL-IRT model directly when students skipped many items"
description: "In a simulation, two adjustments based on semi-supervised deep learning estimated item difficulty more accurately than fitting a 2PL-IRT model directly when students skipped many items"
id: iea-ba-reduce-difficulty-estimate-bias
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-08
evidence_strength: moderate
newest_evidence: 2020
recheck_by: 2023
sources:
  - id: xue-2020
    resource: "https://www.nwea.org/research/publication/semi-supervised-learning-method-for-adjusting-biased-item-difficulty-estimates-caused-by-nonignorable-missingness-under-2pl-irt-model-2/"
    title: "Xue, K., Huggins-Manley, A. C., & Leite, W. (2020). Semi-supervised Learning Method for Adjusting Biased Item Difficulty Estimates Caused by Nonignorable Missingness under 2PL-IRT Model. Proceedings of The 13th International Conference on Educational Data Mining (EDM 2020), 715-719. https://www.nwea.org/research/publication/semi-supervised-learning-method-for-adjusting-biased-item-difficulty-estimates-caused-by-nonignorable-missingness-under-2pl-irt-model-2/"
    author: "Xue, K., Huggins-Manley, A. C., & Leite, W."
    q: 1
    i: "?"
    kind: design
    rigour: 2
  - id: xue-2020-2
    resource: "https://www.nwea.org/research/publication/semi-supervised-learning-method-for-adjusting-biased-item-difficulty-estimates-caused-by-nonignorable-missingness-under-2pl-irt-model-2/"
    title: "Xue, K., Huggins-Manley, A. C., & Leite, W. (2020). Semi-supervised Learning Method for Adjusting Biased Item Difficulty Estimates Caused by Nonignorable Missingness under 2PL-IRT Model. Proceedings of The 13th International Conference on Educational Data Mining (EDM 2020), 715-719. https://www.nwea.org/research/publication/semi-supervised-learning-method-for-adjusting-biased-item-difficulty-estimates-caused-by-nonignorable-missingness-under-2pl-irt-model-2/"
    author: "Xue, K., Huggins-Manley, A. C., & Leite, W."
    q: 1
    i: "?"
    kind: design
    rigour: 2
---

# In a simulation, two adjustments based on semi-supervised deep learning estimated item difficulty more accurately than fitting a 2PL-IRT model directly when students skipped many items

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q1`
> **Currency** · newest study 2020 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2023**: tool and model accuracy changes quickly

## Subclaims
`q1 i?` In simulated data for 10 algebra domains, item equating adjustment (IEA) and bootstrapping adjustment (BA) both gave item difficulty estimates with lower error (RMSE) than direct 2PL-IRT fitting in every domain. [→ Xue 2020](#xue-2020)
`q1 i?` The BA method obtained more consistent (lower-variance) estimates than IEA, whose variance equaled that of direct 2PL-IRT fitting. [→ Xue 2020 (2)](#xue-2020-2)

## Evidence

### Xue 2020

Xue, K., Huggins-Manley, A. C., & Leite, W. (2020). Semi-supervised Learning Method for Adjusting Biased Item Difficulty Estimates Caused by Nonignorable Missingness under 2PL-IRT Model. Proceedings of The 13th International Conference on Educational Data Mining (EDM 2020), 715-719. https://www.nwea.org/research/publication/semi-supervised-learning-method-for-adjusting-biased-item-difficulty-estimates-caused-by-nonignorable-missingness-under-2pl-irt-model-2/

`q1 · i?` · `design · r2`

Numerical simulation results shown in Figure 3 comparing item difficulty RMSE across original direct 2PL-IRT fitting, IEA, and BA for the 10 simulated domains, using RMSE and variance as evaluation criteria. Both methods start from the students who answered every item in a domain and use a deep network to re-estimate their ability. RMSE values are plotted, not printed, and the simulation was built from the same platform's data, so accuracy on other item banks was not tested.

> "From Figure 3, in contrast to the directly 2PL-IRT model ﬁtting, both IEA and BA achieved much less RMSE for each domain."

### Xue 2020 (2)

Xue, K., Huggins-Manley, A. C., & Leite, W. (2020). Semi-supervised Learning Method for Adjusting Biased Item Difficulty Estimates Caused by Nonignorable Missingness under 2PL-IRT Model. Proceedings of The 13th International Conference on Educational Data Mining (EDM 2020), 715-719. https://www.nwea.org/research/publication/semi-supervised-learning-method-for-adjusting-biased-item-difficulty-estimates-caused-by-nonignorable-missingness-under-2pl-irt-model-2/

`q1 · i?` · `design · r2`

Variance results in Figure 3: IEA adjusted difficulty estimates via a parallel shift of the ability distribution, so its variance equaled direct 2PL-IRT results, whereas BA's bootstrapped standard-normal samples yielded "more consistent estimates". No numerical variance values are quoted in the text.

> "However, the BA method obtained more consistent estimates because bootstrapping in BA created standard normal distributed samples which matched the assumption of original IRT estimation."

## Discussion


## Related Claims
- [A semi-supervised deep learning architecture recovers the ability distribution of anchor students more accurately than direct 2PL-IRT fitting under simulated nonignorable missingness](semi-supervised-deep-learning-unbiased-ability-estimates.md) — related
- [In a statewide online algebra platform, students with lower pretest math scores skipped more items and whole domains, and harder items were skipped more](vle-item-skipping-nonignorable-missingness.md) — related
- [ChatGPT-generated HDR problems measure the same ability as human-created problems, with high internal consistency (Cronbach's α = 0.78) and no significant difficulty difference](chatgpt-generated-hdr-problems-equivalent-to-human-created.md) — related
- [Combining human and LLM-generated responses at a 1:1 ratio yields more accurate educational item calibration](human-synthetic-1to1-mix-improves-item-calibration.md) — related
