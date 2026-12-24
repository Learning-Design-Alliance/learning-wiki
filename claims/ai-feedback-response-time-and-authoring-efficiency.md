---
type: claim
title: The AI feedback system returns responses in under a second for MCQs and about six seconds for open-ended questions, and its reusable prompt is roughly 2.77 times more time-efficient to prepare than equivalent educator text
description: The AI feedback system returns responses in under a second for MCQs and about six seconds for open-ended questions, and its reusable prompt is roughly 2.77 times more time-efficient to prepare than equivalent educator...
id: ai-feedback-response-time-and-authoring-efficiency
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: weak
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: chloe-qianhui-zhao-2026
    resource: "https://doi.org/10.48550/arxiv.2601.15280"
    title: "Chloe Qianhui Zhao, Jie Cao, Jionghao Lin, and Kenneth R. Koedinger. (2026). LLM-based Multimodal Feedback Produces Equivalent Learning and Better Student Perceptions than Educator Feedback. LAK 2026. https://arxiv.org/abs/2601.15280 [doi:10.48550/arxiv.2601.15280](https://doi.org/10.48550/arxiv.2601.15280)"
    author: Chloe Qianhui Zhao, Jie Cao, Jionghao Lin, and Kenneth R. Koedinger
    q: 2
    i: "?"
    kind: causal
    rigour: 2
  - id: chloe-qianhui-zhao-2026-2
    resource: "https://arxiv.org/abs/2601.15280"
    title: "Chloe Qianhui Zhao, Jie Cao, Jionghao Lin, and Kenneth R. Koedinger. (2026). LLM-based Multimodal Feedback Produces Equivalent Learning and Better Student Perceptions than Educator Feedback. LAK 2026. https://arxiv.org/abs/2601.15280"
    author: Chloe Qianhui Zhao, Jie Cao, Jionghao Lin, and Kenneth R. Koedinger
    q: 1
    i: "?"
    kind: causal
    rigour: 2
---

# The AI feedback system returns responses in under a second for MCQs and about six seconds for open-ended questions, and its reusable prompt is roughly 2.77 times more time-efficient to prepare than equivalent educator text

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q1`–`q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly
> **Design limits** · Chloe Qianhui Zhao 2026: no comparison group (read from the study by two models, 2026-10-25)

## Subclaims
`q2 i?` Median system response time was 0.299 seconds for MCQs and 6.23 seconds for open-ended questions. [→ Chloe Qianhui Zhao 2026](#chloe-qianhui-zhao-2026)
`q1 i?` By word-count proxy, the system is approximately 2.77 times more time-efficient than authoring equivalent human text feedback. [→ Chloe Qianhui Zhao 2026 (2)](#chloe-qianhui-zhao-2026-2)

## Evidence

### Chloe Qianhui Zhao 2026

Chloe Qianhui Zhao, Jie Cao, Jionghao Lin, and Kenneth R. Koedinger. (2026). LLM-based Multimodal Feedback Produces Equivalent Learning and Better Student Perceptions than Educator Feedback. LAK 2026. https://arxiv.org/abs/2601.15280 [doi:10.48550/arxiv.2601.15280](https://doi.org/10.48550/arxiv.2601.15280)

`q2 · i?` · `causal · r2`

System response-time calculation in RQ1.2, covering total time to return structured text feedback and the slide reference for each question type. Descriptive statistics only; no comparison test.

> "For multiple choice questions, the median of system response time is 0.299 seconds (𝑀𝑒𝑎𝑛= 0.700,𝑆𝐷= 1.457); for open-ended questions, the median of system response time is 6.23 seconds (𝑀𝑒𝑎𝑛=7.210,𝑆𝐷=3.389)."

### Chloe Qianhui Zhao 2026 (2)

Chloe Qianhui Zhao, Jie Cao, Jionghao Lin, and Kenneth R. Koedinger. (2026). LLM-based Multimodal Feedback Produces Equivalent Learning and Better Student Perceptions than Educator Feedback. LAK 2026. https://arxiv.org/abs/2601.15280

`q1 · i?` · `causal · r2`

A proxy comparison of word counts: the prompt template contained 356 words versus 985 words of human-authored feedback across 8 MCQs (26 options) and 5 OEQs. The authors state educator time writing the feedback was not recorded, so this is an assumption-based estimate.

> "Assuming com- parable effort per word for preparing a set of reusable feedback, the system is approximately985/356≈ 2.77× more time-efficient than authoring equivalent human text feedback."

## Discussion


## Related Claims
- [Human scoring and feedback for HDR takes about 11 minutes 30 seconds per learner, while GPT-based scoring and feedback is nearly instant](hdr-human-scoring-time-burden.md) — related
- [On the live single-node deployment, short-answer rounds take ≈32 s (≈$0.015/round) while multiple-choice rounds are ≈4× faster (≈7.6 s, ≈$0.005/round) because grading is deterministic](collearn-latency-cost-efficiency.md) — related
- [Learners given educator feedback submit more attempts on multiple-choice items than learners given AI feedback, with no significant difference on open-ended items or overall](feedback-type-shifts-engagement-by-question-type.md) — related
- [Prebuilt quiz banks of 435 questions across 65 modules decouple practice from live generation, with warm practice-request medians of 4.8 and 5.8 ms](prebuilt-quiz-banks-decouple-practice.md) — related
- [LLM-written quiz questions were practical to use in data science lectures but mostly too easy to tell students apart, with about 70% of items answered correctly by everyone](llm-generated-retrieval-practice-deployable-but-high-accuracy-limits-variance.md) — related
- [Under a simulated load of 100 concurrent users, Taklif.AI averaged 30 seconds end-to-end response time per request](load-test-100-concurrent-users-30-second-response.md) — related
- [LearnLens reduces teacher feedback time, with half of teachers previously spending 10–30 minutes per assignment versus a median below 5 minutes with the system](learnlens-reduces-teacher-feedback-time.md) — related
- [LearnLens's modular pipeline outperforms direct-prompt baselines on scoring quality while matching latency and cost on 100 authentic student answers](learnlens-modular-pipeline-beats-baselines-scoring.md) — related
- [ConnectED reduces 45-minute lesson preparation time to approximately 15–20 minutes in-system, versus 3–4 hours for manual preparation](connected-reduces-lesson-preparation-time.md) — related
- [Generative AI, when used under precise conditions, reduces the cost and time of producing high-quality MCQs without compromising quality](genai-reduces-mcq-cost-and-time.md) — related
- [SensEmo's feedback system responds in about 3.1 seconds on average, and students made approximately 2.2 manual interventions per minute](sensemoo-response-time-and-acceptance.md) — related
- [MCQ-only practice takes significantly less completion time than open-response-only or combined practice, with roughly 29–35% practice-time reductions](mcq-only-faster-completion-time.md) — related
- [Once trained, the ML models annotate student responses far faster than manual application of the measurement scheme (under 1 minute versus about 5 hours per ~100 responses for one problem)](ml-annotation-faster-than-manual-coding.md) — related
- [Response times for LMQs and OEQs do not differ significantly, but both take longer than MCQs even when MCQs are more difficult](lmq-oeq-response-times-longer-than-mcq.md) — related
- [Edhivo's automated evaluation is projected to save over 8 hours of open-ended grading for a 200-student assessment, assuming 5 minutes per student by hand](edhivo-grading-latency-reduction.md) — related
