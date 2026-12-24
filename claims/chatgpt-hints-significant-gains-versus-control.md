---
type: claim
title: Learners receiving ChatGPT-generated hints showed statistically significant learning gains compared to a no-hint control in an online mathematics tutoring experiment
description: Learners receiving ChatGPT-generated hints showed statistically significant learning gains compared to a no-hint control in an online mathematics tutoring experiment
id: chatgpt-hints-significant-gains-versus-control
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
newest_evidence: 2024
source_checked: 2026-12-04
sources:
  - id: pardos-za-2024
    title: Pardos ZA 2024
    q: 3
    i: "?"
    kind: causal
    rigour: 2
---

# Learners receiving ChatGPT-generated hints showed statistically significant learning gains compared to a no-hint control in an online mathematics tutoring experiment

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q3`
> **Currency** · newest study 2024 · checked against its sources 2026-12-04 (automated, 1 of 1 entry) · not reviewed by a person

## Subclaims
`q3 i?` The ChatGPT hint condition produced statistically significantly greater learning gains than the no-hint control (Dunn's test p = 0.011), with a 17% gain versus the control's 1.85%. [→ Pardos ZA 2024](#pardos-za-2024)

## Evidence

### Pardos ZA 2024

Pardos ZA, Bhandari S (2024) ChatGPT-generated help produces learning gains equivalent to human tutor-authored help on mathematics skills. PLoS ONE 19(5): e0304013. https://doi.org/10.1371/journal.pone.0304013

`q3 · i?` · `causal · r2`

Randomized online experiment (N = 274 Mechanical Turk participants) with a 3x4 design in the OATutor system; post-hoc Dunn's test on ranked learning gains. The article reports "statistically significantly greater learning gains (p = 0.011)" for ChatGPT hints over control; no observed effect size is printed for this comparison (the Cohen's d of 0.5 in the article is the effect size assumed for its power analyses).

> "From this test, we found that compared to the 1.85% gain of the control condition (i.e., “no hints”), learners in the ChatGPT condition exhibited statistically significantly greater learning gains (p = 0.011)."

## Studies bearing on this claim

<!-- synthesis:start -->
*Do hints during practice improve learning over no hints, and do AI-written hints work as well as tutor-written ones?* This table gathers the studies behind this claim and the 21 narrower claims that bear on it: **18 distinct studies** (10 causal, 3 review, 3 design, 1 associational, 1 quant-synthesis), `q2`–`q3`, 3 of 18 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Pardos ZA 2024](https://doi.org/10.1371/journal.pone.0304013) | q3 · causal · r2 | i? | this claim; [Learning gains from ChatGPT-generated hints were not statistically significantly different](chatgpt-gains-equivalent-human-tutor-hints.md) (supports); [Learning gains showed significant main effects of hint condition and subject, with no sign](condition-subject-main-effects-no-interaction.md) (qualifies); [Both hint conditions took more time-on-task than control, but ChatGPT and human tutor cond](hint-conditions-time-on-task.md) (qualifies); [ChatGPT 3.5 produced low-quality hints for 32% of problems, reducible to near 0% for algeb](chatgpt-hint-error-rate-self-consistency.md) (qualifies) |
| [Kirk Vanacore 2026](https://doi.org/10.48550/arxiv.2602.19303) | q2 · review · r2 | i? | [Generative AI-generated hints can be as effective as human-generated hints for mathematics](genai-hints-effective-but-require-validation.md) (supports) |
| [Reddig 2025](https://doi.org/10.1007/s40593-025-00505-6) | q2 · design · r2 | i? | [GPT-4 generates targeted corrective feedback for 66% of student errors, but 35% of hints a](gpt4-feedback-66-percent-targeted-35-percent-flawed.md) (qualifies) |
| [Malikova Z 2026](https://doi.org/10.3389/feduc.2026.1964629) | q2 · associational · r1 | i? | [Use of AI-generated homework hints was positively associated with scores on the one exam o](ai-hints-aligned-exam-performance-only.md) (qualifies) |
| [Yifan Lu 2025](https://doi.org/10.1103/v93w-ytyc) | q2 · causal · r2 | i? | [Use of AI-generated homework hints was positively associated with scores on the one exam o](ai-hints-aligned-exam-performance-only.md) (qualifies) |
| [Bastani Hamsa 2025](https://doi.org/10.1073/pnas.2422633122) | q3 · causal · r3 | i? | [A guardrailed GPT-4 tutor with teacher-designed hints improves assisted practice performan](gpt-tutor-improves-practice-more-than-gpt-base.md) (supports) |
| [Tsvetomila Mihaylova 2026](https://doi.org/10.48550/arxiv.2605.16933) | q2 · causal · r2 | i? | [Advanced students showed reduced attempts with all hint types, while novices did not clear](advanced-students-attempt-reduction-novices-not.md) (qualifies) |
| [hints-1](https://doi.org/10.48550/arxiv.2605.17857) | q2 · design · r? | i? | [K-12 learners preferred incremental hints and multiple attempts over immediately revealed ](learners-prefer-incremental-hints-over-solutions.md) (qualifies) |
| [Kenneth R. Koedinger 2013](https://doi.org/10.1609/aimag.v34i3.2484) | q2 · review · r2 | i? | [Hint Factory MDP-generated hints gave correct next-step hints over 80% of the time and a p](hint-factory-mdp-hints-effective.md) (supports) |
| [Elena Eleftheriou 2026](https://doi.org/10.1145/3808045.3808055) | q3 · causal · r1 | i3; i2 | [In one experiment, AI help limited to guided hints gave higher graded understanding than a](guided-hints-largest-learning-gains.md) (supports) |
| [Kochmar 2022](https://doi.org/10.1007/s40593-021-00267-x) | q2 · causal · r1 | i? | [Personalized hints raise student success at solving exercises: 60.47% success before secon](personalized-hints-improve-success-rate-pilot.md) (supports) |
| [Xusheng Dai 2025](https://doi.org/10.48550/arxiv.2505.08672) | q2 · causal · r2 | i2 | [In Experiment 1, compulsory GAI-powered personalized recommendation with heuristic hints s](gai-hints-improve-low-achievers-compulsory-recommendation.md) (qualifies) |
| [Rodríguez Rincón 2025](https://doi.org/10.1007/s11423-025-10516-8) | q2 · design · r1 | i? | [Uncontrolled hint use can considerably reduce students' learning and autonomous solving ca](uncontrolled-hint-use-reduces-learning.md) (qualifies) |
| [Jakob Schwerter 2022](https://doi.org/10.1007/s11423-022-10105-z) | q3 · causal · r2 | i? | [Adding hints to multiple-try feedback increases students' performance during the e-learnin](hints-in-multiple-try-feedback-increase-learning-phase-performance.md) (supports); [Hints in multiple-try feedback improve performance on a delayed test one week later](hints-improve-delayed-testing-one-week-later.md) (supports); [Hints in multiple-try feedback do not significantly improve performance on the immediate t](hints-no-significant-immediate-testing-effect.md) (counts against); [Treatment group assignment does not affect final exam grades, but performance in the e-lea](session-performance-predicts-exam-no-treatment-effect.md) (counts against) |
| Walter L. Leite 2025 | q3 · quant-synthesis · r3 | i? | [In one meta-analysis of U.S. K-12 studies, tutoring systems that offer worked examples or ](its-on-demand-features-significant-effects.md) (qualifies) |
| [McLaren et al. 2008](https://doi.org/10.1007/978-3-540-69132-7_75) | q3 · causal · r2 | i? | [In one meta-analysis of U.S. K-12 studies, tutoring systems that offer worked examples or ](its-on-demand-features-significant-effects.md) (qualifies) |
| [Long 2015](https://doi.org/10.1184/r1/6723413) | q3 · causal · r2 | i1 · small effect on equation-solving gains, d = .30 | [In one meta-analysis of U.S. K-12 studies, tutoring systems that offer worked examples or ](its-on-demand-features-significant-effects.md) (qualifies) |
| [Aleven 2016](https://doi.org/10.1007/s40593-015-0089-1) | q2 · review · r3 | i? | [Hints benefit local within-tutor learning only when students have a medium level of skill](hints-beneficial-at-medium-skill-level.md) (qualifies) |
<!-- synthesis:end -->

## Discussion


## Related Claims
- [Learning gains from ChatGPT-generated hints were not statistically significantly different from human tutor-authored hints, though ChatGPT gains were numerically higher in all subjects](chatgpt-gains-equivalent-human-tutor-hints.md) — related
- [Both hint conditions took more time-on-task than control, but ChatGPT and human tutor conditions did not differ in session time](hint-conditions-time-on-task.md) — related
- [Learning gains showed significant main effects of hint condition and subject, with no significant condition-by-subject interaction](condition-subject-main-effects-no-interaction.md) — a broader claim this one bears on
- [In one small programming study, students who taught a ChatGPT teachable agent achieved greater knowledge gains than students who learned the same material from online videos](chatgpt-teachable-agent-knowledge-gains.md) — related
- [AI multimodal feedback produces post-test learning gains equivalent to educator feedback after controlling for pre-test performance](ai-multimodal-feedback-equivalent-learning-gains.md) — related
- [In one small programming course, instructor feedback improved lab scores more than AI feedback; trials in other subjects find a teacher advantage on some outcomes and equivalence on others](instructor-feedback-greater-lab-score-improvements-than-ai-feedback.md) — related
- [Use of AI-generated homework hints was positively associated with scores on the one exam of three that shared questions with the homework, and not on the other two](ai-hints-aligned-exam-performance-only.md) — related
- [Feedback source (human tutor vs GPT-4) had no significant effect on ENL students' posttest writing scores](feedback-source-no-posttest-effect-enl.md) — related
- [AIfred and ChatGPT produce comparable math scores while assistance is available](aifred-chatgpt-comparable-assisted-math.md) — related
- [K-12 learners preferred incremental hints and multiple attempts over immediately revealed solutions](learners-prefer-incremental-hints-over-solutions.md) — related
- [Generative AI-generated hints can be as effective as human-generated hints for mathematics performance, but ensuring accuracy requires validation procedures that discard a substantial share of generated hints](genai-hints-effective-but-require-validation.md) — a broader claim this one bears on
- [AI-tutor pedagogical interventions (hints) correlate negatively with learning gains, more strongly for participants with higher pre-quiz scores](hints-negatively-correlate-gains-moderated-by-prior-knowledge.md) — reports the opposite
- [Students with prior GPT hints solved later GPT-free tasks significantly faster, while solution time did not differ significantly on tasks where hints were enabled](gpt-hints-faster-later-task-completion.md) — related
- [On tasks with GPT hints enabled, the experimental group scored higher on successful submissions averaged across attempts, with statistically parallel improvement slopes](gpt-hints-higher-successful-submissions.md) — related
- [Students did not show a clear preference for writing hints with or without the GPT-4 scaffold](no-clear-preference-gpt4-scaffold.md) — related
- [GPT-3.5-generated personalized hints for programming assignments improved task-solving but students showed lower success rates without hints, indicating potential reliance](gpt-hints-programming-reliance.md) — related
- [In Experiment 1, compulsory GAI-powered personalized recommendation with heuristic hints significantly improved physics performance for low-achieving students (d = 0.673)](gai-hints-improve-low-achievers-compulsory-recommendation.md) — related
- [Hint-writing design condition showed no significant difference in learning outcomes on post-test scores](hint-design-no-learning-outcome-difference.md) — related
- [ChatGPT use is associated with higher prior academic performance but no statistically significant effect on final academic outcomes](chatgpt-use-no-significant-final-outcome-effect.md) — related
- [ChatGPT usage for practical assignments did not statistically significantly affect lab work scores in a first-year object-oriented programming course](chatgpt-no-lab-work-score-difference.md) — related
