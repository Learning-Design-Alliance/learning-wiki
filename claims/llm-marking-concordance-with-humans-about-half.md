---
type: claim
title: LLM marking agrees with human markers on only about half of graded Physics answers, and assigns higher, less variable normalized scores than humans
description: LLM marking agrees with human markers on only about half of graded Physics answers, and assigns higher, less variable normalized scores than humans
id: llm-marking-concordance-with-humans-about-half
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-19
evidence_strength: moderate
newest_evidence: 2024
recheck_by: 2027
sources:
  - id: will-yeadon-2024
    resource: "https://doi.org/10.1088/1361-6552/ad1fa2"
    title: "Will Yeadon, Tom Hardy. (2024). The Impact of AI in Physics Education: A Comprehensive Review from GCSE to University Levels. Originally published 2023. [doi:10.1088/1361-6552/ad1fa2](https://doi.org/10.1088/1361-6552/ad1fa2)"
    author: Will Yeadon, Tom Hardy
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: will-yeadon-2024-2
    resource: "https://doi.org/10.1088/1361-6552/ad1fa2"
    title: "Will Yeadon, Tom Hardy. (2024). The Impact of AI in Physics Education: A Comprehensive Review from GCSE to University Levels. Originally published 2023. [doi:10.1088/1361-6552/ad1fa2](https://doi.org/10.1088/1361-6552/ad1fa2)"
    author: Will Yeadon, Tom Hardy
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# LLM marking agrees with human markers on only about half of graded Physics answers, and assigns higher, less variable normalized scores than humans

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Concordance between LLM-assigned and human-assigned scores was 49.82% (Zero-shot), 51.96% (In Context Learning), and 50.54% (Confirmatory Check). [→ Will Yeadon 2024](#will-yeadon-2024)
`q2 i?` Human markers' average normalized score was 0.515 (SD 0.448) while the LLM's was 0.952 (SD 0.167), and human-human correlation across methods (0.913) exceeded human-LLM correlations (0.102-0.257). [→ Will Yeadon 2024 (2)](#will-yeadon-2024-2)

## Evidence

### Will Yeadon 2024

Will Yeadon, Tom Hardy. (2024). The Impact of AI in Physics Education: A Comprehensive Review from GCSE to University Levels. Originally published 2023. [doi:10.1088/1361-6552/ad1fa2](https://doi.org/10.1088/1361-6552/ad1fa2)

`q2 · i?` · `design · r2`

Automated grading evaluation in which the LLM marked its own 3486 answers to 1162 questions with solution and guidance supplied; only 2209 instances were successfully graded. The article reports concordance rates of "49.82%, 51.96%, and 50.54%".

> "Human and LLM evaluation showed a concordance in scores for Zero- shot, In Context Learning, and Confirmatory Checking with rates of 49.82%, 51.96%, and 50.54%, respectively."

### Will Yeadon 2024 (2)

Will Yeadon, Tom Hardy. (2024). The Impact of AI in Physics Education: A Comprehensive Review from GCSE to University Levels. Originally published 2023. [doi:10.1088/1361-6552/ad1fa2](https://doi.org/10.1088/1361-6552/ad1fa2)

`q2 · i?` · `design · r2`

Score distribution comparison across the 2209 graded instances in the AI marking evaluation. The article prints the human mean of 0.515 versus the LLM mean of 0.952 and the correlation matrix in Table 3.

> "human markers assigned an average normalized score of 0.515, with a standard deviation of 0.448. The LLM’s average normalized score was a lot higher at 0.952 but had a lower standard deviation of 0.167."

## Discussion


## Related Claims
- [LLM grading performance relative to human graders is mixed: comparable in 12 reviewed cases, worse in 11, with the strongest alignment on short, straightforward tasks](llm-grading-mixed-against-human-raters.md) — a broader claim this one bears on
- [Kappa agreement with human experts shows a system is neither much worse nor much better than experts, but not that experts are a desirable comparison basis](kappa-expert-agreement-limits.md) — related
- [Human Graders of Open-Ended Work Agree With Each Other Less Than Treating One Grade as Ground Truth Implies](human-graders-agree-less-than-single-grade-ground-truth-implies.md) — related
- [LLM-based scoring of Spanish argumentative writing achieves 60–80% per-item accuracy, slightly below human inter-rater agreement](llm-scoring-spanish-writing-60-80-accuracy-below-human-agreement.md) — related
- [AI-generated short-form physics essays marked by five independent markers averaged 71 ± 2%, in strong agreement with the module average of 71 ± 5%](ai-essays-first-class-physics-essay-marks.md) — related
- [GPT-4-based grading of open answers aligns moderately with expert human graders, with an average grade difference of 2.75%](gpt4-grading-aligns-with-human-graders.md) — related
- [AAG system scores align closely with human TA scores on open-ended statistics questions, with Pearson correlations of 0.75 and 0.82](aag-ta-score-correlation-open-ended.md) — related
- [The LLM was less likely than the human grader to mark a student as completely correct](llm-less-likely-to-mark-completely-correct.md) — related
- [Anchored exemplars shift AI essay means close to the human mean and compress variance below the human standard deviation, but rank-order agreement remains near-zero](anchored-exemplars-fix-distribution-not-ranking.md) — related
- [Blind AI essay marking is harsher and more variable than human marking, and adding a marking scheme does not improve rank-order agreement](llm-essay-marking-harsh-low-rank-agreement.md) — related
- [LLM markers show robust rank-order agreement with human markers on blind university exam questions and structured curriculum questions](llm-rank-order-agreement-structured-physics-questions.md) — related
- [AI-generated scores show weak agreement with instructor grading of physics lab reports (ρ = 0.38, MAE = 1.01), with the AI assigning lower scores on average](ai-batch-grading-weak-agreement-instructor-scores.md) — related
- [When six earlier LLMs graded university physics solutions with a mark scheme, most over-marked weak answers, and only ChatGPT-o3 scaled its marks closely with human marks](pb1-ai-grading-over-marking-o3-alignment.md) — related
- [Both LLMs correlate only weakly with human ground-truth scores overall, with agreement strongest for Programming and near-zero for Mathematics](weak-human-llm-grading-agreement.md) — related
- [On average 64.1% of self-assessors' grades agree with faculty marks](self-teacher-agreement-averages-64-percent.md) — related
- [LLM prediction and generation performance is reliable for essay scoring, short-answer grading, and content generation](llm-prediction-generation-performance-reliable.md) — reports the opposite
- A ResNet-50 surrogate fitted to grader scores showed limited agreement, constraining interpretation of its attribution maps — related
- [Chatbots' simulated survey answers correlated .5 to .73 with 19 adults' own answers, and more closely when the prompt included each person's interview](claude-highest-human-alignment-interview-prompts.md) — related
