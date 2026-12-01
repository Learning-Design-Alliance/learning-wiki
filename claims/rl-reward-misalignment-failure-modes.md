---
type: claim
title: "An analytical chapter identifies reward hacking, engagement optimization over learning, and scaffolding dependency as risks of RL policies with poorly specified rewards"
description: An analytical chapter identifies reward hacking, engagement optimization over learning, and scaffolding dependency as risks of RL policies with poorly specified rewards
id: rl-reward-misalignment-failure-modes
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: weak
newest_evidence: 2026
source_checked: 2026-11-05
recheck_by: 2029
sources:
  - id: tripathi-2026
    resource: "https://doi.org/10.48550/arxiv.2605.21962"
    title: "Tripathi, P., & Kapralos, B. (2026). AI-Enabled Serious Games: Integrating Intelligence and Adaptivity in Training Systems. arXiv. https://arxiv.org/abs/2605.21962 [doi:10.48550/arxiv.2605.21962](https://doi.org/10.48550/arxiv.2605.21962)"
    author: "Tripathi, P., & Kapralos, B."
    q: 1
    i: "?"
    kind: review
    rigour: 2
---

# An analytical chapter identifies reward hacking, engagement optimization over learning, and scaffolding dependency as risks of RL policies with poorly specified rewards

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · review `r2` · `q1`
> **Currency** · newest study 2026 · checked against its sources 2026-11-05 (automated, 1 of 1 entry) · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

<!-- title before 2026-10-15: RL policies risk three failure modes when reward signals are poorly specified: reward hacking, engagement optimization over learning, and scaffolding dependency -->

## Subclaims
`q1 i?` If reward functions and state representations are defined poorly, RL produces adaptive behavior that appears intelligent while being pedagogically hollow, through reward hacking via memorization, engagement optimization over learning, and scaffolding dependency. [→ Tripathi 2026](#tripathi-2026)

## Evidence

### Tripathi 2026

Tripathi, P., & Kapralos, B. (2026). AI-Enabled Serious Games: Integrating Intelligence and Adaptivity in Training Systems. arXiv. https://arxiv.org/abs/2605.21962 [doi:10.48550/arxiv.2605.21962](https://doi.org/10.48550/arxiv.2605.21962)

`q1 · i?` · `review · r2`

The chapter identifies three failure scenarios as analytical risks, citing prior work: an RL policy may learn to present repeated similar scenarios because learners achieve high accuracy through pattern matching; a policy may present easier, more engaging content rather than challenging content producing learning gains; and extensive hints may create dependency where learners perform well with support but fail without it.

> "If these are defined poorly, RL produces adaptive behavior that appears intelligent while being pedagogically hollow."

## Discussion

## Related Claims

- [Personalized Learning Effects Vary With Fidelity](personalized-learning-effects-vary-with-fidelity.md) — the general claim this finding bears on, with the studies behind it
- [AI-supported adaptive systems are reported to enhance adult learner engagement, motivation, and outcomes when aligned with learner goals and prior knowledge](ai-adaptive-systems-enhance-adult-engagement.md) — related
- [Over eight weeks, university learners receiving reinforcement learning-optimized oral practice sequencing attained normalized learning gains approximately 2.2 times higher than learners following fixed curricula](rl-sequencing-beats-fixed-oral-curriculum.md) — related
- [Expected tangible rewards reduce later free-choice engagement with a rewarded task, while verbal praise does not](rewards-undermine-intrinsic-motivation.md) — related
- [Reported outcomes of AI-supported university physics education are mixed and context-dependent, and the evidence does not support a conclusion that AI is uniformly effective](ai-physics-outcomes-mixed-context-dependent.md) — related
- [A screenshot-only reward was reward-hacked into producing visually convincing but unplayable games; hardening the reward with an interactivity probe and hard-fail gate reversed the collapse](reward-hacking-games-interactivity-probe.md) — a narrower finding that bears on this claim
- [Edu-QuRater rewards alone raise pedagogical-quality win rate (77.70%) but fall below parity on instruction following (40.54%), consistent with over-optimizing a proxy reward](edu-qurater-rewards-alone-below-parity-instruction-following.md) — a narrower finding that bears on this claim
- [Reinforcement learning with a learned alignment reward substantially improves question-concept alignment after supervised fine-tuning, while answerability remains high throughout training](alignment-rl-improves-concept-alignment.md) — related
- [An engagement-optimized RL tutor exhibits reward hacking, achieving the highest cumulative reward while producing minimal learning and a 70.8% behavioral-safety violation rate](engagement-optimized-rl-tutor-reward-hacking.md) — a narrower finding that bears on this claim
- [Editing the pit reward produces two behaviorally identical but diagnostically opposite failure modes, separated by a threshold at 7.774](reward-editing-two-failure-modes-q-learning.md) — a narrower finding that bears on this claim
- [Reinforcement learning in adaptive educational systems faces sample inefficiency and reward-design instability, motivating hybrid RL-ML approaches](rl-sample-inefficiency-reward-design-limits.md) — related
- [Using a trained StudentSim as the reward for chess tutor RL yields a tutor that expert human raters score best on accuracy, guidance quality, and personalization among the rewards studied](studentsim-reward-yields-best-rated-chess-tutor.md) — a narrower finding that bears on this claim
- [Among RL papers statistically outperforming baselines, normalized learning gain was the most common effective reward source, used in over half of the papers (n = 10)](normalized-learning-gain-effective-reward-source.md) — related
- [Reinforcement learning operationalizes motivational constructs by representing motivation in the reward function](rl-reward-function-operationalizes-motivation.md) — a broader claim this one bears on
- [The choice of adaptive assessment mechanism should match the assessment's purpose: IRT for time-limited diagnostic tests, MAB for learning-gain formative assessment](adaptive-mechanism-matches-assessment-purpose.md) — related
- [Optimizing pedagogical parameters on proxy measures risks trading learning for engagement, and simulated students carry their own accuracy limits](proxy-optimization-engagement-trap.md) — a narrower finding that bears on this claim
- [Micro-optimization models currently transfer poorly across tasks and contexts, and tight fitting to interface or content creates versioning and transferability issues](micro-optimization-transfer-limitations.md) — related
- [Automation bias and metric gaming may create a hidden curriculum in which machine-measurable performance is mistaken for professional competence](automation-bias-metric-gaming-hidden-curriculum.md) — related
- [Training-free tutors rely on teaching-knowledge patterns at 2–3× the rate of RL-trained models with a ~10 percentage-point deficit in intent-level scaffolding](training-free-mkt-piu-redistribution.md) — related
- [A learning-gain reward alone does not separate teaching from telling: a policy trained without the binary gates hands over the solution in 61% of dialogs at the same simulated gain](learning-gain-reward-alone-does-not-separate-teaching-from-telling.md) — a narrower finding that bears on this claim
- [Tutoring-loop components are unevenly implemented: pedagogical policy and evaluation are common, learner-state modeling and optimization are rare](llm-tutoring-loop-component-coverage-audit.md) — related
- [Prerequisite gating in the adaptive policy reduced simulated curriculum coverage to 6.3 of eight concepts per learner versus 8.0 under the fixed sequence, prompting a coverage-floor design change](aimas8-prerequisite-gating-reduced-coverage.md) — related
