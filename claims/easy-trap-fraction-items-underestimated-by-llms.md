---
type: claim
title: "LLMs systematically underestimate fraction items whose difficulty is driven by misconceptions (the \"Easy Trap\")"
description: "LLMs systematically underestimate fraction items whose difficulty is driven by misconceptions (the \"Easy Trap\")"
id: easy-trap-fraction-items-underestimated-by-llms
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: la-hadi-2026
    resource: "https://doi.org/10.48550/arxiv.2607.26067"
    title: "La Hadi, A., Alibasa, M. J., Chen, G., & Asyhari, A. T. (2026). The “Easy Trap”: Why LLMs Underestimate Misconception-Driven Difficulty. https://arxiv.org/abs/2607.26067 Originally published 2025. [doi:10.48550/arxiv.2607.26067](https://doi.org/10.48550/arxiv.2607.26067)"
    author: "La Hadi, A., Alibasa, M. J., Chen, G., & Asyhari, A. T."
    q: 2
    i: "?"
    kind: associational
    rigour: 2
  - id: la-hadi-2025-2
    resource: "https://arxiv.org/abs/2607.26067"
    title: "La Hadi, A., Alibasa, M. J., Chen, G., & Asyhari, A. T. (2025). The “Easy Trap”: Why LLMs Underestimate Misconception-Driven Difficulty. https://arxiv.org/abs/2607.26067"
    author: "La Hadi, A., Alibasa, M. J., Chen, G., & Asyhari, A. T."
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# LLMs systematically underestimate fraction items whose difficulty is driven by misconceptions (the "Easy Trap")

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 2 associational `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Fraction items consistently rated as easy by LLMs were among the most difficult for students; in the most extreme case only 34.2% of students correctly solved 100 ÷ 1/2. [→ La Hadi 2026](#la-hadi-2026)
`q2 i?` As empirical difficulty increases (β > 0), fraction items become much harder for students while LLM-predicted difficulty increases less than expected, indicating a domain-specific bias rather than random error. [→ La Hadi 2026](#la-hadi-2026)

## Evidence

### La Hadi 2026

La Hadi, A., Alibasa, M. J., Chen, G., & Asyhari, A. T. (2026). The “Easy Trap”: Why LLMs Underestimate Misconception-Driven Difficulty. https://arxiv.org/abs/2607.26067 Originally published 2025. [doi:10.48550/arxiv.2607.26067](https://doi.org/10.48550/arxiv.2607.26067)

`q2 · i?` · `associational · r2`

Analysis of the five most underestimated fraction items (Table 2) shows all were "consistently rated as “easy” by LLMs despite empirical failure rates exceeding 66.8%"; the hardest item had only 34.2% correct.

> "In the most extreme case, only 34.2% of students correctly solved division between whole number and fraction (100 ÷ !" ), although it was consistently categorized as a basic procedural task."

### La Hadi 2025 (2)

La Hadi, A., Alibasa, M. J., Chen, G., & Asyhari, A. T. (2025). The “Easy Trap”: Why LLMs Underestimate Misconception-Driven Difficulty. https://arxiv.org/abs/2607.26067

`q2 · i?` · `associational · r2`

Figure 2 comparison of LLM-predicted versus empirical IRT difficulty shows non-fraction items follow the expected positive trend while "fraction items systematically deviate from this relationship," a repeated and directional deviation the authors call domain-specific bias.

> "As empirical difficulty increases (β > 0), fraction items become much harder for students, but the increase in LLM-predicted difficulty is smaller than expected."

## Discussion


## Related Claims
- [Student errors on underestimated fraction items reflect systematic misconception patterns rather than random error](fraction-errors-systematic-misconception-patterns.md) — a narrower finding that bears on this claim
- [LLM difficulty predictions for fraction items are less stable across repeated runs than for the overall item set](llm-fraction-predictions-run-to-run-instability.md) — related
- [LLM-generated difficulty ratings show only moderate rank alignment with empirical student performance on basic arithmetic items](llm-difficulty-moderate-rank-alignment-arithmetic.md) — a broader claim this one bears on
- [Models with similar rank correlations differ substantially in estimating difficulty magnitude (RMSE and MAE)](llm-difficulty-magnitude-error-varies-across-models.md) — related
- Fine-tuned classifiers detect only about 57% of correct-answer misconceptions despite near-perfect wrong-answer classification — related
- [On the PRM800K validation dataset, detection rates dropped by 10.5 percentage points when final answers were correct, consistent with the correct answer trap extending beyond the Eedi data](cat-extends-to-prm800k-validation.md) — related
- [Correct-answer-trap cases concentrate in specific question types where common flawed reasoning happens to produce the correct numerical answer, with the top two question types accounting for 71% of all TM cases](cat-failures-concentrate-in-two-question-types.md) — related
- Standard ML interventions do not improve hidden-misconception detection beyond the fine-tuned classifier baseline — related
- [The taxonomy decodes overlapping misconceptions behind a single observed loop-tracing error](taxonomy-decodes-overlapping-loop-misconceptions.md) — related
- Only 25% of US Grade 4 students identified the fraction closest to 1/2 on the 2009 NAEP test — related
- [LLMs show a systematic optimism bias in knowledge tracing, predicting far more accurately for students who answer correctly than for those who answer incorrectly](llm-optimism-bias-knowledge-tracing.md) — related
- [Direct LLM estimation accuracy varies by grade, performing worse for early grades; math grade K was worse than the dummy regressor and math grade 1 showed no significant prediction](direct-llm-accuracy-varies-by-grade-early-grades-worse.md) — related
- [Classification accuracy correlated with student performance: the classifier was more accurate on questions with more high-quality answers and less accurate where students struggled](classifier-accuracy-correlates-with-student-performance.md) — related
- [Curriculum graduates rated their expected performance worse than Master graduates while rating case difficulty similarly](self-assessment-performance-difference.md) — related
- [Accuracy on difficult questions is significantly lower than on easy questions for all four LLMs](difficulty-effect-attenuated-llms.md) — related
- [Honor-class students answered fewer rotational-inertia questions correctly than expected despite the computations being fairly easy](honor-class-underperform-rotational-inertia-questions.md) — a narrower finding that bears on this claim
- [Instructors report using in-class quizzes with misconception traps, prediction-based discussions, and demonstrations, judging them useful without measured outcomes](instructor-quantum-diagnostic-instructional-practices.md) — related
- [LLM grading bias relative to TAs varies with question difficulty: near-zero on trivial and easy questions, mildly stringent on medium, and more generous than TAs on hard questions](llm-grading-bias-varies-by-question-difficulty.md) — related
- [Students answer non-problems with numerical answers, and the tendency increases from kindergarten through 6th grade](students-answer-non-problems-numerically.md) — related
- [Generative and real students show overlapping hard and easy questions and considerable overlap in frequently picked wrong options](generative-students-hard-question-overlap.md) — related
