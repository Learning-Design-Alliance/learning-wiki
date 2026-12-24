---
type: claim
title: "In simulations of two-condition educational experiments, multi-armed bandit assignment produced false positives more often than uniform random assignment (9.4% against 5.0%)"
description: "In simulations of two-condition educational experiments, multi-armed bandit assignment produced false positives more often than uniform random assignment (9.4% against 5.0%)"
id: mab-assignment-increases-type-i-error-rate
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

# In simulations of two-condition educational experiments, multi-armed bandit assignment produced false positives more often than uniform random assignment (9.4% against 5.0%)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2019 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` When conditions were equally effective, 9.4% of simulations using multi-armed bandit (MAB) assignment found a significant difference versus 5.0% under uniform assignment, both tested at alpha = 0.05; the rate reached as high as 95% when students with higher outcomes tended to enter the experiment later. [→ Rafferty 2019](#rafferty-2019)

## Evidence

### Rafferty 2019

Rafferty, A. N., Ying, H., & Williams, J. J. (2019). Statistical Consequences of using Multi-armed Bandits to Conduct Adaptive Educational Experiments. Journal of Educational Data Mining, 11(1). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/357

`q2 · i?` · `causal · r2`

Simulations with zero true effect size, aggregated across prior types, tested with standard tests at alpha = 0.05. The article reports "9.4% of simulations using MAB assignment found a difference" versus 5.0% under uniform assignment, so researchers using standard tests will underestimate their false positive rate. Assignment type was the strongest predictor of a false positive (p < .0001). In further simulations the order in which students arrived mattered: false positives rose steeply when students with higher outcomes came later and fell when they came earlier. All experiments had two conditions, 500 simulated runs per setting, and one bandit algorithm (Thompson sampling).

> "5.0% of simulations using uniform assignment found a signiﬁcant differ- ence between conditions, while 9.4% of simulations using MAB assignment found a difference."

## Discussion


## Related Claims
- [In simulations of two-condition educational experiments, multi-armed bandit assignment gave higher average student outcomes than uniform random assignment but was less likely to detect a real difference](mab-assignment-higher-average-student-rewards.md) — related
- [In simulations, multi-armed bandit assignment throughout placed fewer students in the less effective condition than a shorter uniform experiment followed by choosing one condition for everyone else](mab-fewer-students-in-worse-condition-long-horizon.md) — related
- MAB (Thompson sampling) assignment reduces statistical power relative to uniform random assignment, requiring roughly doubled sample sizes — related
- [MAB assignment overestimates effect sizes for normally distributed rewards, with greater overestimation for smaller true effects](mab-overestimates-effect-sizes.md) — related
- Type S errors (significant findings in the wrong direction) are rare under both MAB and uniform assignment — related
- [A multi-armed bandit controller achieves scoring accuracy comparable to exhaustive grid search while reducing LLM calls by 78.4% and token consumption by 72.8%](mab-prompt-selection-reduces-aes-costs.md) — related
- [Even when two arms have equal reward, Thompson Sampling can misleadingly allocate many participants to one arm](ts-misallocates-participants-equal-reward.md) — related
