---
type: claim
title: "In simulations of two-condition educational experiments, multi-armed bandit assignment gave higher average student outcomes than uniform random assignment but was less likely to detect a real difference"
description: "In simulations of two-condition educational experiments, multi-armed bandit assignment gave higher average student outcomes than uniform random assignment but was less likely to detect a real difference"
id: mab-assignment-higher-average-student-rewards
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
    kind: theoretical
    rigour: 3
---

# In simulations of two-condition educational experiments, multi-armed bandit assignment gave higher average student outcomes than uniform random assignment but was less likely to detect a real difference

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · theoretical `r3` · `q2`
> **Currency** · newest study 2019 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` With a moderate true effect, simulated students under multi-armed bandit (MAB) assignment averaged a 0.61 success rate against about 0.50 under uniform assignment, and 0.37 against about 0 on a normally distributed outcome; at a sample size giving uniform assignment 0.80 power, MAB assignment had 0.57 and 0.49. [→ Rafferty 2019](#rafferty-2019)

## Evidence

### Rafferty 2019

Rafferty, A. N., Ying, H., & Williams, J. J. (2019). Statistical Consequences of using Multi-armed Bandits to Conduct Adaptive Educational Experiments. Journal of Educational Data Mining, 11(1). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/357

`q2 · i?` · `theoretical · r3`

Simulated experiments with two conditions, 500 runs per setting, compared a bandit algorithm (Thompson sampling), which sends more students to the condition that is doing better so far, with uniform random assignment. Average outcomes were higher under the bandit for small, moderate and large true effects and rose as the experiment ran. The power figures are averages over effect sizes with a neutral starting assumption; doubling the sample raised them to 0.79 and 0.69. When the algorithm was replayed on student data from ten earlier ASSISTments experiments, average outcomes improved slightly in eight of ten. No students were assigned by the algorithm in this work.

> "MAB assignment does obtain greater rewards than uniform: the expected reward for a sin- gle student is close to the success rate of the more effective condition for binary rewards and approaches the mean of the better condition for normally distributed rewards a bit more slowly (Figure 4)."

## Discussion


## Related Claims
- MAB (Thompson sampling) assignment reduces statistical power relative to uniform random assignment, requiring roughly doubled sample sizes — related
- [In simulations, multi-armed bandit assignment throughout placed fewer students in the less effective condition than a shorter uniform experiment followed by choosing one condition for everyone else](mab-fewer-students-in-worse-condition-long-horizon.md) — related
- [MAB assignment overestimates effect sizes for normally distributed rewards, with greater overestimation for smaller true effects](mab-overestimates-effect-sizes.md) — related
- [In simulations of two-condition educational experiments, multi-armed bandit assignment produced false positives more often than uniform random assignment (9.4% against 5.0%)](mab-assignment-increases-type-i-error-rate.md) — related
- Type S errors (significant findings in the wrong direction) are rare under both MAB and uniform assignment — related
- [In simulations, starting a multi-armed bandit experiment with optimistic assumptions about both conditions recovered some of its lost statistical power with only a modest drop in average student outcomes](optimistic-prior-mitigates-mab-power-loss.md) — related
- [A multi-armed bandit controller achieves scoring accuracy comparable to exhaustive grid search while reducing LLM calls by 78.4% and token consumption by 72.8%](mab-prompt-selection-reduces-aes-costs.md) — related
- [Manual assignment achieved the highest average student preference toward assigned projects, with the algorithm competitive and both substantially above random assignment](manual-assignment-highest-preference-satisfaction.md) — related
- [Feedback type did not affect whether students solved assignments; solution rates were very similar across all conditions](feedback-type-no-effect-solution-rates.md) — related
