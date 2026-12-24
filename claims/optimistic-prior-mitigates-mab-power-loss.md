---
type: claim
title: "In simulations, starting a multi-armed bandit experiment with optimistic assumptions about both conditions recovered some of its lost statistical power with only a modest drop in average student outcomes"
description: "In simulations, starting a multi-armed bandit experiment with optimistic assumptions about both conditions recovered some of its lost statistical power with only a modest drop in average student outcomes"
id: optimistic-prior-mitigates-mab-power-loss
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-09
evidence_strength: moderate
newest_evidence: 2019
sources:
  - id: rafferty-2019
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/357"
    title: "Rafferty, A. N., Ying, H., & Williams, J. J. (2019). Statistical Consequences of using Multi-armed Bandits to Conduct Adaptive Educational Experiments. Journal of Educational Data Mining, 11(1). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/357"
    author: "Rafferty, A. N., Ying, H., & Williams, J. J."
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# In simulations, starting a multi-armed bandit experiment with optimistic assumptions about both conditions recovered some of its lost statistical power with only a modest drop in average student outcomes

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2019 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` When conditions truly differed, multi-armed bandit (MAB) simulations that began by assuming both conditions were better than they are found a significant effect in 68% of runs, versus 62% with neutral and 53% with pessimistic starting assumptions, with only a modest decrease in average outcome. [→ Rafferty 2019](#rafferty-2019)

## Evidence

### Rafferty 2019

Rafferty, A. N., Ying, H., & Williams, J. J. (2019). Statistical Consequences of using Multi-armed Bandits to Conduct Adaptive Educational Experiments. Journal of Educational Data Mining, 11(1). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/357

`q2 · i?` · `causal · r2`

Simulation comparison of three prior placements (above, between, below both condition means) with equal prior strength. The article reports "prior above found a significant effect in 68% of simulations", and attributes this to more equal early sampling because initial samples fall below the optimistic prior mean. The percentages pool small, moderate and large effects and four sample sizes; both lower rates differed reliably from the optimistic one (p < .0001). The size of the drop in average outcome is shown only in a figure. The authors note that twice as many students are still needed to reach 0.80 power.

> "An optimistic prior ( prior above) led to higher power and more accurate eﬀect sizes than the other two priors: prior above found a signiﬁcant eﬀect in 68% of simulations, compared to 62% for prior between, and 53% for prior below."

## Discussion


## Related Claims
- [In simulations of two-condition educational experiments, multi-armed bandit assignment gave higher average student outcomes than uniform random assignment but was less likely to detect a real difference](mab-assignment-higher-average-student-rewards.md) — related
- MAB (Thompson sampling) assignment reduces statistical power relative to uniform random assignment, requiring roughly doubled sample sizes — related
- [MAB assignment overestimates effect sizes for normally distributed rewards, with greater overestimation for smaller true effects](mab-overestimates-effect-sizes.md) — related
- [A multi-armed bandit controller achieves scoring accuracy comparable to exhaustive grid search while reducing LLM calls by 78.4% and token consumption by 72.8%](mab-prompt-selection-reduces-aes-costs.md) — related
- [In simulations, multi-armed bandit assignment throughout placed fewer students in the less effective condition than a shorter uniform experiment followed by choosing one condition for everyone else](mab-fewer-students-in-worse-condition-long-horizon.md) — related
- [The FPR inflation and Power reduction from Thompson Sampling persist across Welch's t-test and Bayes factor analyses](bandit-inference-issues-persist-across-tests.md) — related
