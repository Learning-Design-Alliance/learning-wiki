---
type: claim
title: Emotion dynamics during problem-solving predict learning outcomes in a manner that depends on scaffolding design
id: emotion-dynamics-during-problem-solving-predict-learning-outcomes-context-dependently
status: review
generated:
  by: claude/unspecified
  at: 2026-08-29
evidence_strength: moderate
newest_evidence: 2022
source_checked: 2026-12-17
sources:
  - id: sinha-2022
    resource: "https://doi.org/10.1080/10508406.2021.1964506"
    title: "Sinha, T. (2022). Enriching problem-solving followed by instruction with explanatory accounts of emotions. *Journal of the Learning Sciences, 31*(2), 151-198. [https://doi.org/10.1080/10508406.2021.1964506](https://doi.org/10.1080/10508406.2021.1964506)"
    author: Sinha, T.
    q: 3
    i: 1
    n: "132 university students (59% male), novices to the targeted concept (all had at least one semester of Python), 43-45 per condition"
    kind: causal
    rigour: "?"
---

# Emotion dynamics during problem-solving predict learning outcomes in a manner that depends on scaffolding design

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r?` · `q3` · `i1` small · n=132 university students (59% male), novices to the targeted concept (all had at least one semester of Python), 43-45 per condition
> **Currency** · newest study 2022 · checked against its sources 2026-12-17 (automated, 1 of 1 entry) · not reviewed by a person

Automated frame-by-frame facial-emotion coding of 132 university students across three randomized problem-solving-before-instruction scaffolding conditions found that failure-driven scaffolding produces more shame and more diverse emotion sequences than success-driven scaffolding, and that the same emotions (e.g., disgust, contempt) correlate with opposite learning-outcome directions depending on which scaffolding condition a student was in.

## Subclaims
`q3 i1` Failure-driven and success-driven scaffolding both produced more surprise than unscaffolded productive failure (d=0.32-0.34 and d=0.13-0.21 respectively), while unscaffolded productive failure produced more confusion than either scaffolded condition (d=0.24-0.43). [→ Sinha 2022](#sinha-2022)

`q3 i1` Failure-driven scaffolding and unscaffolded productive failure both produced more shame than success-driven scaffolding (d=0.32 and d=0.41 respectively); hostile emotions (anger, disgust, contempt) and happiness showed no meaningful difference across conditions (all d<0.2). [→ Sinha 2022](#sinha-2022)

`q3 i1` Failure-driven scaffolding produced the widest variety of discovered emotion sequences (n=12,927 sequential patterns) and, uniquely among the three conditions, showed frequent shame-repeating sequences (e.g., shame→shame→shame) despite similar overall shame incidence to unscaffolded productive failure — indicating a difference in emotional dynamics, not just frequency. [→ Sinha 2022](#sinha-2022)

`~M i1` Within the failure-driven condition, disgust incidence correlated positively with transfer and non-isomorphic posttest scores (ρ=0.41, ρ=0.47), while contempt and happiness correlated negatively with transfer (ρ=-0.43, ρ=-0.47); within the unscaffolded productive-failure condition, the same emotions (contempt, disgust) correlated negatively with the same outcomes — the direction of association reverses depending on scaffolding design, so no single emotion is generically "good" or "bad" for learning in this design. [→ Sinha 2022](#sinha-2022)

## Evidence

### Sinha 2022

Sinha, T. (2022). Enriching problem-solving followed by instruction with explanatory accounts of emotions. *Journal of the Learning Sciences, 31*(2), 151-198. [https://doi.org/10.1080/10508406.2021.1964506](https://doi.org/10.1080/10508406.2021.1964506)

`q3 · randomized three-condition experiment (n=132) with automated multimodal emotion detection (14.8 million video frames, three independent facial-coding schemes) and PANAS/curiosity self-report validation; single site, single domain, no replication` · `i1-i2 · emotion-incidence differences between randomized conditions are modest-to-medium (d~0.13-0.43) and directly attributable to the manipulation; emotion-outcome correlations (ρ~0.35-0.47) are observational within each condition, not causally isolated` · `n=132 university students (59% male), novices to the targeted concept (all had at least one semester of Python), 43-45 per condition` · `causal · r?`

132 university students were randomly assigned to failure-driven scaffolding, success-driven scaffolding, or unscaffolded [Problem-Solving Followed by Instruction](../theories/problem-solving-followed-by-instruction.md) using [Failure-Driven Scaffolding](../strategies/failure-driven-scaffolding.md) on a bivariate data-ranking task. Automated facial action coding of the two problem-solving attempts and the instruction phase (14.8 million frames) inferred 28 emotion categories per frame; sequential pattern mining identified which emotions co-occurred and in what order. Emotion-incidence differences between the randomized conditions (surprise, confusion, shame) are causally attributable to the scaffolding manipulation. The correlations between emotion incidence and posttest performance, however, are observational associations computed *within* each condition after random assignment — they show that the same emotion predicts learning in opposite directions depending on instructional context, but they do not establish that any specific emotion causally drives learning.

## Discussion
The paper's most important methodological caution is built into its own framing: correlations between emotion incidence and posttest scores are not causal evidence that manipulating emotion would change learning, even though the scaffolding conditions themselves were randomized. The context-dependent reversal of the disgust/contempt-outcome relationship across conditions is the paper's most novel and best-supported finding, and argues against treating any emotion as uniformly facilitative or debilitating for learning. Self-report data (PANAS, state curiosity, cognitive dissonance) converges with the automated coding in ordering the three conditions, which increases confidence that the facial-coding measure is capturing something real rather than an artifact of the classifier.

## Learner Variables
- [Achievement Emotions](../learner-variables/achievement-emotions.md) — moderator: an instructional effect differs with it

## Related Claims

- [PF design fidelity predicts larger PS-I effects, with four fidelity criteria showing significant subgroup differences](pf-fidelity-predicts-psi-effect-size.md) — the general claim this finding bears on, with the studies behind it

- [Peer conflicts did not always produce conceptual change; they appeared to work only for students prepared to reflect on and reconstruct their conceptions](peer-conflicts-conditional-on-reflection.md) — the general claim this finding bears on, with the studies behind it
- (none yet linked)
- [Attending to affect in co-design supports community formation and cross-scale transfer](attending-to-affect-in-co-design-supports-community-and-cross-scale-transfer.md) — related
- [Productive Failure Improves Conceptual Learning](productive-failure-improves-conceptual-learning.md) — related
- [High-confidence errors are more likely than low-confidence errors to be corrected on a later test after feedback.](high-confidence-errors-improve-retention.md) — related
- Emotions form a critical piece of how, what, when, and why people learn, so education should leverage the emotional aspects of learning — a broader claim this one bears on
- [AI scaffolding differs from human scaffolding in availability, feedback timing, and dynamic adjustment, making its developmental impact conditional](ai-scaffolding-developmental-impact-conditional.md) — related
- [AI task scaffolding is positively associated with critical thinking and technical problem-solving among AI-using university students](ai-task-scaffolding-positive-higher-order-outcomes.md) — related
- [Affective experience during situated collaborative problem solving is organized around a stable epistemic core linking curiosity, optimism, and confusion with short-range persistence](stable-epistemic-core-curiosity-optimism-confusion-cps.md) — related
- [Failure-driven and success-driven scaffolding before instruction produce similar posttest conceptual understanding](failure-and-success-scaffolding-similar-posttest-conceptual-understanding.md) — related
- [Students exposed to failure-driven scaffolding demonstrated higher quality of constructive reasoning](failure-driven-scaffolding-higher-quality-constructive-reasoning.md) — related
- [Differential scaffold benefits were more salient for the more difficult learning concept](scaffold-benefits-more-salient-for-difficult-concept.md) — related
- [Unscaffolded problem-solving before instruction lets students entertain exploratory hypotheses at the expense of experiencing initial failures](unscaffolded-problem-solving-exploratory-hypotheses-versus-failures.md) — related
- [Manipulation check: instructional condition significantly affected errors made during training, with exploratory learning producing more errors](manipulation-check-exploratory-more-errors.md) — related
- [Reflection on a prediction failure shifted students' isomorphism awareness from structural recognition to boundary awareness](prediction-failure-reflection-builds-boundary-awareness.md) — related
- [Backward curiosity may be an optimal starting point for promoting student learning](backward-curiosity-promotes-learning.md) — related
- [Among human-cell studies, only 5 of 14 found the expected positive effect of high emotional design on retention and 5 on transfer; only 5 of 9 studies measuring emotions found the expected effect on positive emotions](emotional-design-inconsistent-learning-effects.md) — related
- [Engagement was reported more during the unscaffolded fadeout phase, while curiosity and neutral were reported more during the scaffolded learning phase](affect-differences-scaffolded-fadeout-phases.md) — related
- Before data-driven adjustment, components of the pedagogy (problem-posing dialogue, multimodal online work) were experienced as inequitable by students — related
- [Scaffolding-guided augmentation improves pedagogical effectiveness and robustness of the dialogue model](singakids-scaffolding-guided-augmentation.md) — related
- [Confusion shows a context-dependent pattern unexpectedly similar to boredom during problem solving and scaffolded tutoring](confusion-context-dependent-pattern-assistments.md) — related
