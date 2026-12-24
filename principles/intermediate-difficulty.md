---
type: principle
id: intermediate-difficulty
aliases: [goldilocks]
title: Intermediate Difficulty (Goldilocks)
description: "Practice pitched just beyond what a learner can do alone, neither too easy nor too hard, is expected to teach more than practice far from that level; in the wiki's evidence, adapting difficulty to the learner helped some groups and not others, and a difficulty helps only when the learner can respond to it."
canonical: true
status: review
generated:
  by: claude/unspecified
  at: 2026-12-05
sources:
  - id: koedinger-booth-klahr-2013
    resource: "https://doi.org/10.1126/science.1238056"
    title: "Koedinger, K. R., Booth, J. L., & Klahr, D. (2013). Instructional complexity and the science to constrain it. Science, 342(6161), 935–937"
    author: "Koedinger, K. R.; Booth, J. L.; Klahr, D."
  - id: sibley-2026
    resource: "https://doi.org/10.1016/j.caeo.2026.100420"
    title: "Sibley, L., Berner, T., & Schmalfeldt, T. (2026). Effectiveness of adaptive versus non-adaptive intelligent tutoring systems in early primary mathematics. Computers and Education Open 11"
    author: "Sibley, L.; Berner, T.; Schmalfeldt, T."
---

# Intermediate Difficulty (Goldilocks)

> **Principle** · [All principles](index.md)
> **Evidence** · 34 claims (10 for, 22 mixed, 2 against) · 31 studies (9 causal, 8 theoretical, 6 quant-synthesis, 4 review, 2 associational, 2 qualitative), `q1`–`q4` · 8 of 31 report an effect size · 33 claims rest on one study

## Conditional relationship

When a learner practises, tasks they can almost but not quite do alone are expected to teach more than tasks they already do easily or tasks so far beyond them that they cannot respond. The LearnLab instructional-principles list calls this the Goldilocks principle; it is the design side of the [zone of proximal development](../theories/vygotsky-zone-of-proximal-development.md), and [adaptive difficulty](../elements/adaptive-difficulty.md) is the element that puts it into practice. The design move is choosing, or adapting, the difficulty of the next task to the learner's current state.

The wiki's evidence supports the relationship more as a mechanism and a qualification than as a tested comparison of "intermediate" against "easy" and "hard". **Adapting difficulty:** in classroom experiments adaptive task difficulty raised performance for some groups (students in non-academic-track schools, an inattentive lower-SES-associated profile, vocational students with low interest) and in a second-grade tutor did not improve mathematics posttest scores against an identical non-adaptive tutor. **Strength of adaptation:** in one game study only large adaptations changed how hard learners found the task or their motivation. **Difficulty relative to prior knowledge:** a difficulty that helps retention (spacing, retrieval, interleaving: the desirable difficulties) helps only when the learner has the knowledge to respond to it, and becomes undesirable when they do not. Desirable difficulties make practice feel harder and slower now for better retention later, so "just right" is not the same as "feels easy".

## Fitting the design to a situation

Ask for three facts when the brief omits them: **how will the learner's current level be known (a pretest, performance on recent tasks, their own judgement)?**, **is the goal retention and transfer later, or performance during practice?**, and **who sets the difficulty: the system, the teacher, or the learner?**

| If the brief says… | Then change… | Basis |
|---|---|---|
| Practice runs in a tutor or game that can adjust task difficulty | Adapt difficulty to recent correctness, and expect it to narrow the spread of correctness across learners; judge it on learning, not only on in-practice correctness | [Difficulty adaptation reduced the variance of correctness and perceived difficulty](../claims/adaptation-balances-outcome-variance-across-learners.md) [+M] |
| Learners are in lower-track schools or have weaker learning profiles | Adaptive task difficulty is more likely to pay off for them than for the whole class | [Adaptive difficulty helped students at non-academic-track schools](../claims/adaptive-task-difficulty-benefits-nonacademic-track.md) [+M]; [Adaptive difficulty helped the inattentive unfavourable profile](../claims/adaptive-task-difficulty-benefits-unfavorable-profile.md) [+M] |
| Young primary pupils in a mathematics tutor | Do not assume adaptive difficulty beats a fixed sequence; in a randomised field experiment with second graders it did not | [Adaptive difficulty gave no learning benefit in second grade](../claims/task-difficulty-adaptation-no-learning-benefit-second-grade.md) [-M] |
| Vocational students with low interest in the subject | Adapt difficulty; its effect was larger for low-interest students, though not, as expected, for low self-concept | [Adaptive difficulty compensated low interest but not low self-concept](../claims/adaptive-task-difficulty-compensates-low-interest-vs-students.md) [~M] |
| The plan nudges difficulty up or down in small steps for motivation | Make the adjustment large enough to be felt; minor adaptations had no motivational effect | [Adaptation strength must pass a threshold](../claims/difficulty-adaptation-strength-threshold-boundary-condition.md) [~M]; [Only major adaptation changed perceived difficulty](../claims/difficulty-adaptation-perceived-difficulty-changes.md) [~M] |
| The goal is long-term retention (vocabulary, facts, procedures to keep) | Add desirable difficulties (retrieval practice, spacing) even though practice feels harder; they raised achievement and retention in meta-analyses | [Retrieval practice and spaced retrieval improve achievement and retention](../claims/desirable-difficulties-enhance-learning.md) [+S]; [Harder-to-learn conditions enhanced long-term retention](../claims/desirable-difficulty-enhances-long-term-retention.md) [+M] |
| Learners lack the prior knowledge to respond to a difficulty (cannot yet retrieve or generate the answer) | Give more support first; a difficulty becomes undesirable when the learner cannot respond successfully | [Desirable difficulties depend on prior learning](../claims/desirable-difficulties-depend-on-prior-learning.md) [~W] |
| Novices and more expert learners share the same materials | Give assistance to the novices first; providing it to novices mattered more than withholding it from experts | [The expertise reversal effect is asymmetric](../claims/expertise-reversal-asymmetric-provide-assistance.md) [~M] |
| Learners with high mathematics anxiety | Offer a ladder of difficulty rather than only hard problems; under high difficulty they accepted far fewer challenges | [High-anxiety learners avoided high-difficulty problems](../claims/hma-avoid-high-difficulty-math-acceptance.md) [~M] |
| A difficult task where learners watch a model first | Show a coping model (one who struggles and recovers) rather than only a flawless one | [Coping models helped more than mastery models on a difficult task](../claims/coping-versus-mastery-models-task-difficulty.md) [+M] |
| Learners choose their own difficulty (games, self-paced practice) | Expect learners to abandon what feels insurmountable and lose interest in what is too easy; self-report only | [Optimal challenge sustained gaming engagement](../claims/optimal-challenge-sustains-gaming-engagement.md) [~M]; [Students said skill-matched challenge and accomplishment made learning fun](../claims/challenge-accomplishment-fun-primary.md) [~W] |
| The goal is transfer and self-regulation, and the system would set all difficulty | Leave some control of progression to the learner; system-controlled adaptation does not necessarily yield more transfer | [System control is not superior for transfer](../claims/system-control-not-superior-transfer.md) [~M]; [Adaptable task progression descriptively beat fixed progression in simulations](../claims/adaptable-task-progression-higher-effects.md) [~M] |

## The evidence by question

Each question links a general claim whose page gathers the studies behind it in one table, a row per distinct study, with those that count against it. No effect is averaged.

- *Does fitting task difficulty to the learner teach more than giving everyone the same difficulty?* [Increasing-difficulty training benefited transfer when difficulty increased adaptively but cost transfer when increased in fixed steps](../claims/id-adaptive-benefit-fixed-cost.md) [+M]
- *Do harder tasks lower learners' interest and willingness to take them on?* [Difficult math exercises impair elementary children's motivational, cognitive and affective task experiences relative to easier exercises](../claims/difficult-math-tasks-impair-motivation-engagement.md) [~M]
- *When the outcome is retention at a delay, does making practice harder help, and for whom and which material?* [Retrieval practice and spaced retrieval improve achievement and retention by medium amounts, while interleaving helps category learning only for some materials and blocking beats it for words](../claims/desirable-difficulties-enhance-learning.md) [+S]

## Default design, while the target level is untested

A proposal. The wiki's claims compare adaptive against fixed difficulty and describe desirable difficulties; none tests a target success rate or a number of tasks, so those steps are labelled untested.

1. **Find the current level before practice.** A short pretest or the first few tasks at varied difficulty. Untested as a procedure; the adaptive-difficulty experiments start from prior performance.
2. **Choose the next task from recent performance:** step up after consistent success, step down after repeated failure. Evidence for adapting at all: the adaptive-difficulty claims in the table above, which disagree by population. The stepping rule itself is an untested default.
3. **Make each step large enough to change the task.** Evidence: the adaptation-strength claims in the table above.
4. **Target success rate: untested.** The claims here give no rate; a designer choosing one (a majority of tasks correct, with some errors) is making a proposal to check against the learners' delayed results.
5. **Keep desirable difficulties in, once the learner can respond.** Space practice and use retrieval after initial success; do not raise difficulty by removing support from learners who cannot yet answer. Evidence: the desirable-difficulty claims in the table above.
6. **Progression across sessions:** early sessions closer to what the learner can already do, with models and support; later sessions with less support, retrieval and spacing, and some choice of difficulty handed to the learner. Untested as a schedule; it combines the expertise-reversal and transfer claims above.

## Observation, state and explanation

Record performance at a stated difficulty with the support given; "too hard" is an inference from it.

| Response | Plausible explanations | Observation that could change the interpretation |
|---|---|---|
| Near-perfect and fast on every task | Tasks too easy; already mastered; tasks testing recall of the examples | An unsupported changed task one step harder |
| Repeated failures, long pauses or quitting | Too hard; missing prerequisite; anxiety; disengagement | A step down in difficulty with the same content, and a check of the prerequisite |
| Slow and error-prone in practice, better at a delayed test | A desirable difficulty working as intended | Compare a delayed test with the practice record before lowering difficulty |
| Chooses the easiest option when given a choice | Anxiety or avoidance; low interest; accurate self-assessment | Ask what they expect to happen at the harder level; offer an intermediate step |

## Evidence and qualifications

- The adaptive-difficulty experiments disagree: helpful for some groups in fraction learning and vocational practice (Bach 2025, Hofer 2025 on the claim pages), and no benefit for second graders' mathematics (Sibley 2026, i0). None compares intermediate difficulty with fixed easy and fixed hard tasks directly; that comparison is absent in this wiki.
- The desirable-difficulties evidence is meta-analytic for retrieval and spacing (achievement g = 0.499; spaced over massed retrieval g = 0.74), with interleaving depending on the material. The claim that a difficulty must be one the learner can respond to is a theoretical argument ([Bjork 2020](https://doi.org/10.1016/j.jarmac.2020.09.003)), not a tested threshold.
- The ZPD claim cited here is a theoretical argument ([learning pitched at the edge of current ability](../claims/zpd-edge-learning-english-learners.md) [~W]).

## Claims

- [Non-linear (Goldilocks) effects of expectations and aspirations on outcomes are small and largely non-significant](../claims/goldilocks-effect-not-supported-expectations.md) [-W]
- [Continuously aligning assessment difficulty with learner proficiency significantly decreased dissatisfaction and improved accuracy rates](../claims/adaptive-difficulty-calibration-zhang-huang.md) [+W]
- [More experienced employees derive greater benefits from adaptive training, contrary to a compensatory pattern](../claims/experience-moderates-adaptive-training-benefit.md) [~W]

## Examples

- [Design games for graceful failure so failure becomes an expected step in learning](../strategies/graceful-failure-design-strategy.md)

## Related Principles

- [Classroom Space and Procedural Design](classroom-space-and-procedural-design.md)

## Related pages

- [Adaptive difficulty](../elements/adaptive-difficulty.md): the element that adjusts difficulty.
- [Vygotsky's zone of proximal development](../theories/vygotsky-zone-of-proximal-development.md): the theory behind the principle.
- [Desirable difficulties in spacing and retrieval](../theories/desirable-difficulties-spacing-retrieval-l2.md) and [the expertise reversal effect](../theories/expertise-reversal-effect.md): the two qualifications above.
- [Deliberate practice](deliberate-practice.md) and [productive failure](productive-failure.md): practice designed to be hard on purpose.

## Further evidence, not yet read against this model

- [Dynamic difficulty outperformed progressive difficulty in a VR task](../claims/dda-adaptation-direction-determines-outcomes.md) [+M]
- [Self-adaptive game design associated with intervention effectiveness](../claims/self-adaptation-supports-effectiveness.md) [+W]
- [Complexity and desirable difficulty did not interact on performance](../claims/complexity-difficulty-interaction-not-significant-performance.md) [~M]
- [Complexity and desirable difficulties did not affect interest or expectancies](../claims/complexity-and-difficulty-no-effect-self-task-perception.md) [~M]
- [Bringing desirable difficulties into education requires addressing motivation](../claims/motivation-required-to-adopt-desirable-difficulties.md) [~M]
- [AI-supplied solutions short-circuit desirable difficulties](../claims/ai-removing-struggle-short-circuits-desirable-difficulties.md) [~W]
- [The desirable-difficulties and cognitive-load recommendations may differ by kind of knowledge](../claims/desirable-difficulties-cognitive-load-opposition.md) [~W]
- [Writing original sentences with new L2 words neither harmed nor significantly helped recall](../claims/generation-no-detriment-l2-recall.md) [~W]
- [Removing GPT hints on harder tasks lowered initial performance](../claims/gpt-hint-removal-initial-performance-drop.md) [~M]
- [Imbalanced challenge and support makes novices give up or stay dependent](../claims/challenge-support-imbalance-effects-novice-learners.md) [~W]
- [Static assessment misses emerging functions](../claims/static-assessment-misses-emerging-functions.md) [~W]

## Key Sources

- Koedinger, K. R., Booth, J. L., & Klahr, D. (2013). Instructional complexity and the science to constrain it. *Science, 342*(6161), 935–937. [doi:10.1126/science.1238056](https://doi.org/10.1126/science.1238056) — the LearnLab wiki's [instructional principles](https://learnlab.org/mediawiki-1.44.2/index.php?title=IPL_Instructional_Principles) page lists the Goldilocks principle.
- Sibley, L., Berner, T., & Schmalfeldt, T. (2026). Effectiveness of adaptive versus non-adaptive intelligent tutoring systems in early primary mathematics. *Computers and Education Open, 11*. [doi:10.1016/j.caeo.2026.100420](https://doi.org/10.1016/j.caeo.2026.100420)
