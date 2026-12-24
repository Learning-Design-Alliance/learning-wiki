---
type: claim
title: "In simulations, multi-armed bandit assignment throughout placed fewer students in the less effective condition than a shorter uniform experiment followed by choosing one condition for everyone else"
description: "In simulations, multi-armed bandit assignment throughout placed fewer students in the less effective condition than a shorter uniform experiment followed by choosing one condition for everyone else"
id: mab-fewer-students-in-worse-condition-long-horizon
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
    rigour: 3
---

# In simulations, multi-armed bandit assignment throughout placed fewer students in the less effective condition than a shorter uniform experiment followed by choosing one condition for everyone else

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r3` · `q2`
> **Currency** · newest study 2019 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` With 256 simulated students and a normally distributed outcome, multi-armed bandit (MAB) assignment put an average of 19 (7.5%) in the worse condition, versus 64 (25%) when everyone after the first half got whichever condition had the higher mean and 77 (30%) when the switch depended on a significant difference; with a binary outcome and 176 students the shares were 8.4%, 25% and 30%. [→ Rafferty 2019](#rafferty-2019)

## Evidence

### Rafferty 2019

Rafferty, A. N., Ying, H., & Williams, J. J. (2019). Statistical Consequences of using Multi-armed Bandits to Conduct Adaptive Educational Experiments. Journal of Educational Data Mining, 11(1). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/357

`q2 · i?` · `causal · r3`

Large-sample simulations with a moderate true effect compared bandit assignment (Thompson sampling) throughout with uniform assignment for the first m students followed by one condition for the rest, where m is the number giving a uniform experiment 0.80 power. Runs lasted 2m, 6m and 11m students. At 11m the shares in the worse condition were 2.1% for the bandit, 4.6% for always switching to the higher mean and 14% for switching only on a significant difference. The bandit's average outcome per student was the highest throughout; the difference was reliable for normally distributed outcomes but not for binary ones. Its power passed 0.80 by 6m students (0.89 and 0.97), though it still underestimated the worse condition's mean. Only cases with a real difference between conditions were simulated.

> "for normally distributed rewards, an average of 19 out of 256 students were assigned to the worse condition by MAB assignment ( 7.5% of all simulated stu- dents), while revise always assigned an average of 64 students (25%) to this condition andrevise if diﬀerent assigned an average of 77 students (30%) to this condition."

## Discussion


## Related Claims
- [In simulations of two-condition educational experiments, multi-armed bandit assignment gave higher average student outcomes than uniform random assignment but was less likely to detect a real difference](mab-assignment-higher-average-student-rewards.md) — related
- [In simulations of two-condition educational experiments, multi-armed bandit assignment produced false positives more often than uniform random assignment (9.4% against 5.0%)](mab-assignment-increases-type-i-error-rate.md) — related
- MAB (Thompson sampling) assignment reduces statistical power relative to uniform random assignment, requiring roughly doubled sample sizes — related
- [MAB assignment overestimates effect sizes for normally distributed rewards, with greater overestimation for smaller true effects](mab-overestimates-effect-sizes.md) — related
- [A multi-armed bandit controller achieves scoring accuracy comparable to exhaustive grid search while reducing LLM calls by 78.4% and token consumption by 72.8%](mab-prompt-selection-reduces-aes-costs.md) — related
- [In simulations, starting a multi-armed bandit experiment with optimistic assumptions about both conditions recovered some of its lost statistical power with only a modest drop in average student outcomes](optimistic-prior-mitigates-mab-power-loss.md) — related
