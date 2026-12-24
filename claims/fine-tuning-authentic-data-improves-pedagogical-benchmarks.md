---
type: claim
title: Fine-tuning frontier LLMs on authentic tutoring data improves performance on all six conversational and pedagogical benchmarks, moving values toward human-tutor levels
description: Fine-tuning frontier LLMs on authentic tutoring data improves performance on all six conversational and pedagogical benchmarks, moving values toward human-tutor levels
id: fine-tuning-authentic-data-improves-pedagogical-benchmarks
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2025
source_checked: 2026-12-05
recheck_by: 2028
sources:
  - id: janos-perczel-2025
    resource: "https://doi.org/10.48550/arxiv.2510.05087"
    title: "Janos Perczel, Jin Chow, and Dorottya Demszky. (2025). TeachLM: Post-Training LLMs for Education Using Authentic Learning Data. https://arxiv.org/abs/2510.05087 [doi:10.48550/arxiv.2510.05087](https://doi.org/10.48550/arxiv.2510.05087)"
    author: Janos Perczel, Jin Chow, and Dorottya Demszky
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Fine-tuning frontier LLMs on authentic tutoring data improves performance on all six conversational and pedagogical benchmarks, moving values toward human-tutor levels

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2025 · checked against its sources 2026-12-05 (automated, 1 of 1 entry) · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Parameter-efficient fine-tuning of Gemini 2.5 Flash and GPT-4o on authentic Polygence data improves student talk time, words per tutor turn, questions per interrogative turn, turns before wrap-up, uncovering student background, and coding-skill checks. [→ Janos Perczel 2025](#janos-perczel-2025)

## Evidence

### Janos Perczel 2025

Janos Perczel, Jin Chow, and Dorottya Demszky. (2025). TeachLM: Post-Training LLMs for Education Using Authentic Learning Data. https://arxiv.org/abs/2510.05087 [doi:10.48550/arxiv.2510.05087](https://doi.org/10.48550/arxiv.2510.05087)

`q2 · i?` · `design · r2`

Automated multi-turn evaluations (Fig. 7) of fine-tuned Gemini 2.5 Flash and GPT-4o-2024-08-06 against the human training-data reference line. The article reports that "fine-tuning improves model performance on every benchmark," with simpler conversational metrics converging faster than complex pedagogical ones; no effect sizes are printed.

> "We see that fine-tuning improves model performance on every benchmark, bringing the resulting values closer to the human training data benchmarks."

## Discussion


## Related Claims
- [Users experienced a trade-off between conversational depth and interaction efficiency between the fine-tuned and baseline chatbots](depth-efficiency-tradeoff-instructional-chatbots.md) — related
- [A fine-tuned student model paired with GPT-4 produces conversational statistics closer to human-AI dialogues than two prompt-engineered base models](fine-tuned-student-model-approximates-human-ai-dialogue.md) — related
- [Frontier LLMs achieve the best balance between detecting misconceptions in correct-answer cases and not over-flagging correct students, while fine-tuned local models achieve under 58% TM recall](frontier-llms-best-balance-tm-detection.md) — related
- [Education-oriented instruction tuning consistently improves curriculum grounding, K-12 problem solving, and pedagogical tutoring at every evaluated model scale](omniedu-tuning-improves-all-three-educational-capability-groups.md) — related
- [Off-the-shelf LLM tutors are more verbose than human tutors, leaving students only 5-15% of talk time versus close to 30% in human tutoring](off-the-shelf-llms-verbose-low-student-talk-time.md) — related
- [Extended multi-turn dialogue does not produce effective tutoring: learning gains remain uniformly low and misconception reduction peaks around 24-25%](multi-turn-learning-gains-remain-low.md) — related
- [Participating teams found that smaller fine-tuned models can be competitive and that DialogRPT tends to prefer complete answers over pedagogically scaffolded ones.](team-observations-model-size-and-metric-bias.md) — related
- [On the HoCMaze-18 reference task, fine-tuned GPT-3.5 shows no significant difference from human tutors in student attempt synthesis](gpt35-ft-ss-approaches-tutorss-hocmaze18.md) — a narrower finding that bears on this claim
- [Fine-tuning an LLM on expert (task, solution) data significantly improves its student synthesis performance, including capturing the student's behavior](finetuning-improves-llm-ss-student-synthesis.md) — related
- [GenAI use in the workforce varies by work function and by the expertise of the user, from fine-tuned technical deployments to off-the-shelf applications](genai-use-varies-by-function-and-expertise.md) — related
- [Dialogue-based RL training on mathematics tutoring dialogues generalizes to unseen educational benchmarks while largely preserving factual knowledge](dialogue-rl-out-of-distribution-generalization.md) — related
- [RL-trained tutors discover pedagogical moves not named in the reward: push-for-justification more than doubles while support fading is trained out](rl-discovery-push-for-justification-doubles-support-fading-trained-out.md) — related
- [LLM tutors can improve learning, but gains depend conditionally on pedagogical structure, engagement, comparison, and measurement horizon](conditional-yes-llm-tutors-improve-learning.md) — related
- [Focus-group talk of a cohort taught in problem-centred sessions with a GPT-4 co-facilitator moved 60 per cent closer in semantic distance to disciplinary texts, in a comparison with the previous year's lecture cohort](gpt4-chatbot-cohort-60-percent-semantic-distance-reduction.md) — related
