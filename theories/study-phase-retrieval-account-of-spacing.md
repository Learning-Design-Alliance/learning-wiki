---
type: theory
id: study-phase-retrieval-account-of-spacing
title: Study-Phase Retrieval (Reminding) Account of the Spacing Effect
description: "A repetition benefits memory because it reminds the learner of the earlier presentation, and a reminding helps more the harder it was, so benefits rise with the gap between presentations until forgetting makes reminding fail."
canonical: true
status: review
generated:
  by: claude/unspecified
  at: 2026-11-28
---

# Study-Phase Retrieval (Reminding) Account of the Spacing Effect

> **Theory** · [All theories](index.md)
> **Evidence** · 13 claims (8 for, 5 mixed) · 5 studies (3 causal, 2 quant-synthesis), `q1`–`q3` · 2 of 5 report an effect size · 13 claims rest on one study

## Description
Study-phase retrieval accounts hold that a repeated item benefits from spacing because, at the second presentation, the learner retrieves the first one, and that retrieval strengthens memory. Retrieval alone predicts the wrong direction (retrieval is most likely at short gaps), so the accounts that work add that a retrieval helps more the more difficult it was (Bjork, 1988; [Pavlik & Anderson, 2005](https://doi.org/10.1207/s15516709cog0000_14)).

Benjamin and Tullis (2010) set out what any account of distributed practice has to explain, with a meta-analysis of 829 conditions from 72 articles. Performance on twice-studied items rises above the level two independent study events would give (superadditivity), and the lag function is nonmonotonic: benefits rise with the gap and then fall. They argue that Stimulus Sampling Theory, the standard encoding-variability account, cannot produce either pattern, because it explains spacing by growing independence between the presentations. Deficient-processing accounts (inattention to an item repeated soon) explain why massed practice falls short but not why spaced practice exceeds independence. They propose a reminding model on three principles:

1. The first presentation is forgotten over time, following a power law.
2. The second presentation varies in its capacity to remind the learner of the first: a repetition reminds strongly, an associate less, an unrelated item hardly at all.
3. A successful reminding potentiates memory, more when it was difficult (after more forgetting or from a weaker cue).

The model produces superadditive, nonmonotonic lag functions. To capture the interaction of retention interval and lag (the best gap grows with the retention interval), it needed an added assumption: memories that were successfully reminded are forgotten more slowly.

## Implications

### Context
- Repeated study of verbal or pictorial material with a lag between repetitions and a test after a retention interval; Cepeda et al. (2006) synthesise 839 such assessments.
- Expanding schedules (gaps that grow) look better than equal gaps in Cepeda et al.'s synthesis, but they call the conclusion tentative.

### Target Learners
- Learners in the verbal-learning studies the meta-analyses pool, mostly adults.

### Target Learning Objectives
- Retention of repeated material; choosing the lag between repetitions for an intended retention interval.

## Claims

- [Meta-analysis of 829 conditions from 72 articles shows spaced repetitions increasingly exceed the independence baseline as lag grows](../claims/superadditivity-ubiquitous-meta-analysis.md) [+M]
- [Cued-recall conditions also show superadditivity, ruling out list-strength output-interference artifact](../claims/superadditivity-cued-recall-rules-out-list-strength.md) [+M]
- [A well-controlled experiment (Begg & Green, 1988) found superadditivity in all ten possible comparisons](../claims/begg-green-superadditivity-serial-position-controls.md) [+M]
- [Even with relaxed monotonic response assumptions, generalized SST cannot produce nonmonotonic lag functions](../claims/sst-cannot-produce-nonmonotonic-lag-functions.md) [+W]
- [Large Internet-based study (Cepeda et al., 2008) showed nonmonotonic lag functions with the optimal study interval increasing with retention interval](../claims/nonmonotonic-lag-functions-cepeda-2008.md) [+M]
- [Simulation of the reminding model captures the retention-interval-by-lag interaction, but only with an added retarded-forgetting assumption](../claims/reminding-simulation-captures-ri-interaction.md) [~W]
- [The lag effect is non-monotonic: beyond an optimal ISI, further increases in ISI reduce final-test accuracy for a given retention interval](../claims/non-monotonic-lag-effect-optimal-isi.md) [+M]
- [Spaced presentations produce better final-test recall than massed presentations, and this spacing benefit is not modulated by retention interval](../claims/spacing-beats-massed-recall-regardless-of-retention-interval.md) [+M]
- [Expanding inter-study intervals tend to produce better retention than fixed intervals, but conclusions are tentative due to large between-study variability](../claims/expanding-versus-fixed-isi-tentative-benefit.md) [~M]
- [Adding temporal spacing to blocked schedules improved classification performance (Experiment 2)](../claims/spacing-improves-blocked-classification.md) [+M] — attached 2026-12-05 from Sana et al. (2016), which proposed "Discriminative-contrast and commonality-abstraction accounts of blocking and interleaving benefits"; tests this page's relationship.
- [With test delays of 10 days and six months, final recall rises sharply as the gap between study sessions grows to an optimum, then falls slightly, a fall that was not statistically significant](../claims/non-monotonic-gap-effect-long-delays.md) [~W] — attached 2026-12-24 from Cepeda et al. (2009), which proposed "Quadratic function of log gap as a descriptive model of the non-monotonic distributed-practice function".
- [In continuous recognition memory, the probability of calling an item old on its second presentation declines monotonically as the lag since the first presentation increases.](../claims/recognition-second-presentation-lag-decline.md) [~W]
- [Across three paradigms the nonmonotonicity in the lag function is small (3 to 5%) but statistically significant in each experiment, while monotonic gains at long retention intervals reach about 12% in Experiments I and III and close to 25% in Experiment II's uncued conditions.](../claims/lag-effect-magnitudes-across-paradigms.md) [~W]

## Related Theories
- [Strength and Retrieval Effort Account](strength-and-retrieval-effort-account-of-retrieval-practice.md): the retrieval-difficulty principle the account relies on.
- [Activation-Based ACT-R Model of the Spacing Effect](act-r-activation-model-of-spacing.md): a computational account with study-phase retrieval and difficulty built in.
- [Multiscale Context Model of Spacing](multiscale-context-model-of-spacing.md): shares the retrieval-dependent update.
- [Power Law of Forgetting](power-law-of-forgetting.md): the forgetting function the reminding model assumes.

## Examples

- [Spaced learning](../principles/spaced-learning.md)
- [Expanding-interval retrieval schedules](../strategies/expanding-interval-retrieval-schedules.md)
- [Use validated computational models of spacing to predict forgetting and tailor the content and timing of training for individual learners](../strategies/model-based-tailored-training-scheduling.md)

## Key Sources
- Benjamin, A. S., & Tullis, J. (2010). What makes distributed practice effective? *Cognitive Psychology, 61*(3), 228-247. [doi:10.1016/j.cogpsych.2010.05.004](https://doi.org/10.1016/j.cogpsych.2010.05.004)
- Cepeda, N. J., Pashler, H., Vul, E., Wixted, J. T., & Rohrer, D. (2006). Distributed practice in verbal recall tasks: A review and quantitative synthesis. *Psychological Bulletin, 132*(3), 354-380. [doi:10.1037/0033-2909.132.3.354](https://doi.org/10.1037/0033-2909.132.3.354)
