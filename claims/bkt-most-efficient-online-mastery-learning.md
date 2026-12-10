---
type: claim
title: BKT is the most efficient knowledge tracing approach overall in simulated online mastery learning, though DKT is more efficient for AS and M problems
description: BKT is the most efficient knowledge tracing approach overall in simulated online mastery learning, though DKT is more efficient for AS and M problems
id: bkt-most-efficient-online-mastery-learning
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-09-25
evidence_strength: moderate
sources:
  - id: eff-1
    title: eff-1
    q: 2
    i: "?"
    kind: causal
    rigour: 1
  - id: eff-2
    title: eff-2
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# BKT is the most efficient knowledge tracing approach overall in simulated online mastery learning, though DKT is more efficient for AS and M problems

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 2 causal `r1` · `q2`
> **Currency** · no dated study recorded · not yet checked against its sources · not reviewed by a person
> **Evidence quality** · No study behind this claim is a peer-reviewed article with a DOI: it rests on a source with no registered publication record (a web page, book or unpublished report). It is kept because a design page cites it; treat it as a lead to check, not an established finding.

## Subclaims
`q2 i?` Across simulated conditions, BKT generally had the best efficiency (predicted correctness divided by practice opportunities), while DKT random showed the highest efficiency for AS and M problems. [→ eff-1](#eff-1)
`q2 i?` Random gives the most training but is the least efficient condition because it administers all problems. [→ eff-2](#eff-2)

## Evidence

### eff-1

Qiao Zhang and Christopher MacLellan “Going Online: A simulated student approach for evaluating knowledge tracing in the context of mastery learning”. 2021. In: Proceedings of The 14th International Conference on Educational Data Mining (EDM21). International Educational Data Mining Society, 331-337. https://educationaldatamining.org/edm2021/

`q2 · i? · the article prints no effect size for this finding` · `causal · r1`

Simulation results summarized in Table 1 report efficiency scores per condition and problem type (e.g., BKT random 0.10 AD, 0.17 AS, 0.15 M; DKT random 0.30 AS, 0.31 M). The authors note "BKT random has lower predictions than Streak, however the model eﬃciency suggests that it is more eﬃcient."

> "BKT also work well for mastery learning and generally seems to have the best eﬃciency of the approaches we compared (although DKT seems to be more eﬃcient for AS and M problems)."

### eff-2

Qiao Zhang and Christopher MacLellan “Going Online: A simulated student approach for evaluating knowledge tracing in the context of mastery learning”. 2021. In: Proceedings of The 14th International Conference on Educational Data Mining (EDM21). International Educational Data Mining Society, 331-337. https://educationaldatamining.org/edm2021/

`q2 · i? · the article prints no effect size for this finding` · `causal · r1`

Efficiency metric computed by dividing AFM+S end-of-training predictions by number of opportunities, averaged over students and KCs. Random always gives all 80 problems per type, yielding the highest prediction but lowest efficiency.

> "Although Random gives the highest prediction in Figure 3 among all KCs, it is the least eﬃcient one as it gives all the problems during training."

## Discussion

## Related Claims

- [Adaptive scaffolding policies (BKT and DRL) significantly improve posttest performance over a non-adaptive control in a logic ITS](adaptive-icap-scaffolding-improves-posttest-logic-tutor.md) — the general claim this finding bears on, with the studies behind it
- [In simulated online mastery learning, BKT gave the fewest problems, Streak the second fewest, Random the most, and DKT gave almost as many as Random in one problem type and the least in the other two](problem-counts-by-knowledge-tracing-condition.md) — related
- Simulated students (Apprentice agents) can successfully evaluate online knowledge tracing models, exposing errors before costly classroom testing — a broader claim this one bears on
- Deep Knowledge Tracing has a fundamental limitation that prevents it from supporting mastery learning on multi-step problems — related
- BKT learning-rate parameters estimated from simulated student data correlate positively with those estimated from human data — related
- [Per-pitch BKT attains the highest accuracy, lowest BCE and lowest Brier score of the four model families, but lower AUC than IRT](bkt-highest-accuracy-lower-auc-than-irt.md) — related
- [KT4EQG remains competitive when evaluated with alternative knowledge tracers (BKT and DKT), though its advantage varies across modules](kt4eqg-competitive-under-alternative-tracers.md) — related
- [The survey reports, citing Lee and Brunskill, that individualized BKT in an intelligent tutoring system reduced by about half the questions required for 20% of students to achieve mastery.](individualized-bkt-reduces-questions-needed-for-mastery.md) — related
- [The survey states that deep learning knowledge tracing models exhibit superior performance to Bayesian and logistic models but have significant room for improvement in interpretability.](deep-learning-knowledge-tracing-outperforms-but-lacks-interpretability.md) — related
- [BKT is recommended as the knowledge estimation approach for SPOL learning awareness and intervention because it balances explanatory power against predicting accuracy](bkt-recommended-knowledge-state-estimation-spol.md) — related
- [BKT's interpretable latent estimates may not be as useful as thought, though BKT retains uses where model structure must be explained](bkt-latent-estimates-less-useful-than-thought.md) — related
- [In DKT-based simulated curriculum comparisons, blocking showed a notable advantage over mixing, and deeper-lookahead expectimax curricula (MDP-8) yielded higher predicted knowledge after fewer problems](dkt-curricula-blocking-mixing-mdp8.md) — related
