---
type: claim
title: "In one 8B tutor model, GRPO alignment cut Mathematical-Knowledge-for-Teaching sentences by about two thirds and raised Exploratory questions about fourfold"
description: "In one 8B tutor model, GRPO alignment cut Mathematical-Knowledge-for-Teaching sentences by about two thirds and raised Exploratory questions about fourfold"
id: alignment-shifts-mkt-collapse-exploratory-surge
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
sources:
  - id: codebook-shift-1
    resource: "https://doi.org/10.48550/arxiv.2605.30666"
    title: codebook-shift-1
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# In one 8B tutor model, GRPO alignment cut Mathematical-Knowledge-for-Teaching sentences by about two thirds and raised Exploratory questions about fourfold

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2`
> **Currency** · no dated study recorded · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Under GRPO alignment, the MKT sentence rate collapses from 18.1% to 6.5% (a 64% relative drop), Interaction nearly triples (4.4% to 12.3%), and PIU climbs from 20.0% to 28.7%; the Exploratory-question rate rises roughly fourfold. [→ codebook-shift-1](#codebook-shift-1)

## Evidence

### codebook-shift-1

Shim Jaechang and Unggi Lee. 2026. The Tutoring Effectiveness Index: Predicting LLM Math Tutor Quality from Four Conversation Signals. In Proceedings of The 35th ACM International Conference on Information and Knowledge Management (CIKM '26). https://arxiv.org/abs/2605.30666 [doi:10.48550/arxiv.2605.30666](https://doi.org/10.48550/arxiv.2605.30666)

`q2 · i?` · `causal · r1`

Codebook category distribution (Table 8, sentence-multilabel %, four-category view) over 119,009 tutor sentences labelled by GPT-4o-mini at temperature 0: "the aligned model’s MKT rate collapses from18.1%to6 .5%". TEI@4 selection on the base model moves the category rates much less (the largest change is MKT, 18.1% to 20.9%). No effect size printed.

> "the aligned model’s MKT rate collapses from18.1%to6 .5%(a64%relative drop) while its Inter- action rate nearly triples (4.4%to12 .3%) and its PIU rate climbs"

## Discussion


## Related Claims
- [GRPO pedagogical alignment of a reasoning LLM lowers actual student learning while raising judge-rated helpfulness (a multi-dimensional alignment tax)](grpo-pedagogical-alignment-tax-lowers-learning.md) — related
- [On a topic students had already met (work-energy theorem), groups led by a highly skilled Socratic teaching assistant scored higher than most other tutorial versions; on a new topic (momentum) the versions did not differ](instructor-quality-matters-with-prior-knowledge.md) — related
- [SPED-adaptive prompting shifts tutor behavior toward We-Do scaffolding, naturalistic language support, and participation-affirming feedback across three codebooks](sped-adaptive-shifts-tutor-behavior-codebooks.md) — related
- [Reinforcement learning with a learned alignment reward substantially improves question-concept alignment after supervised fine-tuning, while answerability remains high throughout training](alignment-rl-improves-concept-alignment.md) — related
- [Supervised fine-tuning followed by GRPO without a directness penalty raised a tutor model's Socratic scaffolding effectiveness with simulated students from 0.300 to 0.633 and cut keyword leakage from 30.0% to 13.3%](grpo-without-directness-raises-socratic-scaffolding-effectiveness.md) — related
- [Iterative prompt refinement shifted a generative-AI tutor from tutorial-style explanation delivery toward dialogic Socratic support for K-12 beginners](prompt-refinement-shifts-genai-toward-socratic-support.md) — related
- [A fine-tuned LLM (FT2) responds Socratically and informally where GPT-3.5 states solutions instructively, in an evaluation of fifty real student questions](fine-tuned-llm-socratic-responses-vs-gpt35.md) — related
- [Training-free tutors rely on teaching-knowledge patterns at 2–3× the rate of RL-trained models with a ~10 percentage-point deficit in intent-level scaffolding](training-free-mkt-piu-redistribution.md) — related
- [SHERPA-style teaching-specific training shows a side effect: mistake-location accuracy declines across all trained teachers, and most regress on Socratic questioning](teaching-training-side-effect-mistake-location-decline.md) — related
- [Socratic LLM tutoring improved learning on practice-aligned transfer questions by 0.24 SD relative to explanation-only feedback conditions](socratic-tutoring-practice-aligned-transfer-benefit.md) — related
