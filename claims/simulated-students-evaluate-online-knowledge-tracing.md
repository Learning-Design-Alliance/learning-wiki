---
type: claim
title: "With simulated learners in a fraction tutor, Bayesian Knowledge Tracing assigns the fewest problems but sometimes stops too early, while three correct in a row assigns somewhat more than needed"
description: "With simulated learners in a fraction tutor, Bayesian Knowledge Tracing assigns the fewest problems but sometimes stops too early, while three correct in a row assigns somewhat more than needed"
id: simulated-students-evaluate-online-knowledge-tracing
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-09-25
evidence_strength: moderate
newest_evidence: 2021
source_checked: 2026-12-24
recheck_by: 2024
sources:
  - id: sim-eval-1
    resource: "https://eric.ed.gov/?id=ED615518"
    title: "Zhang, Q., & MacLellan, C. J. (2021). Going Online: A simulated student approach for evaluating knowledge tracing in the context of mastery learning. Proceedings of The 14th International Conference on Educational Data Mining (EDM 2021), 331-337. https://eric.ed.gov/?id=ED615518"
    author: "Zhang, Q., & MacLellan, C. J."
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# With simulated learners in a fraction tutor, Bayesian Knowledge Tracing assigns the fewest problems but sometimes stops too early, while three correct in a row assigns somewhat more than needed

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2`
> **Currency** · newest study 2021 · checked against its sources 2026-12-24 (automated, 1 of 1 entry) · not reviewed by a person · **overdue for a recheck since 2024**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Simulated students exposed an error in a widely used Bayesian Knowledge Tracing (BKT) implementation and a weakness of Deep Knowledge Tracing; for the hardest problem type, BKT assigned about 11 to 14 problems and a three-correct-in-a-row rule about 17, out of 80. [→ sim-eval-1](#sim-eval-1)

## Evidence

### sim-eval-1

Zhang, Q., & MacLellan, C. J. (2021). Going Online: A simulated student approach for evaluating knowledge tracing in the context of mastery learning. Proceedings of The 14th International Conference on Educational Data Mining (EDM 2021), 331-337. https://eric.ed.gov/?id=ED615518

`q2 · i? · the article prints no effect size for this finding` · `causal · r1`

Simulation study with 30 Apprentice agents per condition in a fraction arithmetic tutor. Six conditions were compared: random order, three correct in a row (Streak), three BKT settings and Deep Knowledge Tracing. BKT gave the fewest problems overall but sometimes stopped too early: predicted correctness at the end was 73% to 86% on three skills. Streak gave somewhat more practice than needed but behaved reasonably. No human students were tested, so whether the same ranking holds in classrooms is not shown.

> "Our first key finding is that simulated students can successfully evaluate online knowledge tracing models."

## Studies bearing on this claim

<!-- synthesis:start -->
*Does the rule that decides when a skill is mastered change how much practice learners are given?* This table gathers the studies behind this claim and the 5 narrower claims that bear on it: **6 distinct studies** (3 causal, 1 associational, 1 review, 1 theoretical), `q1`–`q2`, 0 of 6 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| sim-eval-1 | q2 · causal · r1 | i? | this claim |
| counts-1 | q2 · causal · r1 | i? | [In simulated online mastery learning, BKT gave the fewest problems, Streak the second fewe](problem-counts-by-knowledge-tracing-condition.md) (supports) |
| Kenneth R. Koedinger 2012 | q2 · associational · r2 | i? | [Individualized Knowledge Tracing parameters fit student data significantly better and chan](individualized-kt-parameters-change-practice-decisions.md) (supports) |
| [Shuanghong Shen 2021](https://doi.org/10.48550/arxiv.2105.15106) | q2 · review · r2 | i? | [The survey reports, citing Lee and Brunskill, that individualized BKT in an intelligent tu](individualized-bkt-reduces-questions-needed-for-mastery.md) (supports) |
| Cen et al. 2007 | q2 · causal · r2 | i? | [Fitting knowledge-tracing parameters per KC indicated 58% of practices and 31% of exercise](post-mastery-practice-58-percent-of-practices.md) (supports) |
| [Doroudi 2019](https://doi.org/10.1145/3303772.3303838) | q1 · theoretical · r? | i? | [Knowledge-tracing mastery decisions are more equitable than fixed practice but can still u](knowledge-tracing-equity-depends-on-model-accuracy.md) (supports) |
<!-- synthesis:end -->

## Discussion


## Related Claims
- [BKT is the most efficient knowledge tracing approach overall in simulated online mastery learning, though DKT is more efficient for AS and M problems](bkt-most-efficient-online-mastery-learning.md) — a narrower finding that bears on this claim
- [In simulated online mastery learning, BKT gave the fewest problems, Streak the second fewest, Random the most, and DKT gave almost as many as Random in one problem type and the least in the other two](problem-counts-by-knowledge-tracing-condition.md) — a narrower finding that bears on this claim
- [Bayesian Knowledge Tracing learning rates estimated from simulated students correlated about 0.65 with those estimated from human students in fraction arithmetic, but guess and slip rates showed no notable correlation](simulated-data-initializes-bkt-parameters.md) — related
- [In a preliminary 2×3 controlled lesson study across five backbone LLMs, structured student agents produce more differentiated mastery and misconception traces than a baseline simulator](structured-student-agents-differentiated-mastery-traces.md) — related
- [In a simulated-student test, a tutor using Deep Knowledge Tracing to decide mastery kept treating skills in multi-step problems as unmastered and assigned nearly every problem of one type](dkt-limitation-multi-step-mastery-learning.md) — related
- [Standard Bayesian Knowledge Tracing never lets a student's estimated mastery fall below the skill's learn rate, even when every answer is wrong](bkt-mastery-floor-above-learn-rate.md) — a narrower finding that bears on this claim
