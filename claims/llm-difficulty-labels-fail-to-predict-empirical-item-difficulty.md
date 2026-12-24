---
type: claim
title: LLM-assigned difficulty labels fail to predict empirical item difficulty in classroom retrieval practice (ρ=0.06), as do co-generated Bloom levels (ρ=0.02)
description: LLM-assigned difficulty labels fail to predict empirical item difficulty in classroom retrieval practice (ρ=0.06), as do co-generated Bloom levels (ρ=0.02)
id: llm-difficulty-labels-fail-to-predict-empirical-item-difficulty
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: yuan-an-2026
    resource: "https://doi.org/10.48550/arxiv.2609.27063"
    title: "Yuan An, Lei Wang. (2026). Student Use of LLMs and the Limits of AI-Generated Question Difficulty in Data Science Courses. https://arxiv.org/abs/2609.27063 [doi:10.48550/arxiv.2609.27063](https://doi.org/10.48550/arxiv.2609.27063)"
    author: Yuan An, Lei Wang
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# LLM-assigned difficulty labels fail to predict empirical item difficulty in classroom retrieval practice (ρ=0.06), as do co-generated Bloom levels (ρ=0.02)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The LLM-assigned difficulty label showed no meaningful correlation with empirical item difficulty measured from 7,888 student responses, and assigned Bloom levels performed similarly. [→ Yuan An 2026](#yuan-an-2026)

## Evidence

### Yuan An 2026

Yuan An, Lei Wang. (2026). Student Use of LLMs and the Limits of AI-Generated Question Difficulty in Data Science Courses. https://arxiv.org/abs/2609.27063 [doi:10.48550/arxiv.2609.27063](https://doi.org/10.48550/arxiv.2609.27063)

`q2 · i?` · `associational · r2`

Construct-validity audit (Stage 2) of 311 deployed LLM-generated MCQs in two data science courses, correlating features and labels with empirical difficulty (1−p) from student responses. The audit found "no meaningful correlation with empirical difficulty (ρ= 0.06)" for labels and ρ= 0.02 for Bloom levels.

> "The LLM-assigned difficulty label showed no meaningful correlation with empirical difficulty (ρ= 0.06), and assigned Bloom levels showed similar results (ρ= 0.02)."

## Discussion

## Related Claims

- [AI-generated assessment items frequently need faculty correction, supporting AI as a draft generator within quality assurance](genai-assessment-items-draft-generator-quality-assurance.md) — the general claim this finding bears on, with the studies behind it

- [Students perform better overall on LOCS exam questions than on HOCS exam questions](locs-exam-questions-outperform-hocs.md) — the general claim this finding bears on, with the studies behind it
- [LLM-generated difficulty ratings show only moderate rank alignment with empirical student performance on basic arithmetic items](llm-difficulty-moderate-rank-alignment-arithmetic.md) — reports the opposite
- [Model and prompt choice account for only a small share of misalignment error, which concentrates in transcript-conditioned higher-order interactions](variance-decomposition-model-prompt-weak-levers.md) — related
- [LLM difficulty labels track structural question features: stem length, option length, and digits in stems rise monotonically across Easy, Medium, and Hard labels](llm-difficulty-labels-track-structural-item-features.md) — related
- [Feature-based ML Bloom classifiers trained on IID data degrade sharply on out-of-distribution AI-assisted questions](ml-bloom-classifiers-degrade-ood-aeq.md) — related
- [LLM-written quiz questions were practical to use in data science lectures but mostly too easy to tell students apart, with about 70% of items answered correctly by everyone](llm-generated-retrieval-practice-deployable-but-high-accuracy-limits-variance.md) — related
- [A 50-disposable-account staging rehearsal produced 56 evidence rows, with 46 (82.1%) assigned to higher-order Bloom categories](fifty-account-rehearsal-56-rows-82-percent-higher-order.md) — related
- [Deep learning models empirically outperform rule-based approaches on automatic question-generation evaluation](nqg-outperforms-rule-based-automatic-eval.md) — related
- [Existing AQG approaches concentrate on non-technical domains, and technical-domain Wh-type generation has been limited to Bloom's cognitive Level I](existing-aqg-technical-domain-limited-non-technical.md) — related
- [Little post-2014 progress on generating questions of controlled difficulty, feedback generation, and verbalisation](aqg-little-progress-difficulty-feedback-verbalisation.md) — reports the opposite
- [A flipped section with active learning answered more questions correctly than a flipped section with minimal discussion at all three Bloom difficulty levels, with the widest gaps on medium and difficult questions](active-learning-gains-across-bloom-difficulty-levels.md) — related
- [Teachers' trial-by-trial predictions about learners' performance track the actual performance of an independent sample of learners](teacher-predictions-track-independent-learner-performance.md) — related
- [Exam cognitive level, question type, and content coverage were similar across control and reading-quiz terms, ruling out reduced exam rigor](exam-rigor-similar-across-quiz-and-control-terms.md) — related
- [After controlling for Bloom’s level, question familiarity had no effect on MLab exam performance, while Bloom’s level was a significant predictor](bloom-level-predicts-familiarity-does-not.md) — related
- [Weeks with LLM-generated multiple-choice retrieval practice produced significantly higher quiz scores than weeks without retrieval practice in college data science courses (r = 0.5860)](llm-generated-retrieval-practice-higher-quiz-accuracy.md) — related
- [SEC remains effective when curriculum categories are automatically inferred from empirical success rates rather than manual difficulty labels](sec-works-with-inferred-curriculum-categories.md) — related
- [Bloom's taxonomy cognitive level of multiple-choice items shows no significant relationship to actual item difficulty or item discrimination](cognitive-level-no-relation-difficulty.md) — related
- [Faculty members differ significantly in their individual ability to predict item difficulty, with success rates ranging from 27% to 75%](individual-variation-difficulty-prediction.md) — related
- [Prior question-difficulty prediction approaches require large amounts of student question-solving records and ignore subjective difficulties perceived by different student groups](prior-difficulty-prediction-requires-records-ignores-group-subjectivity.md) — related
- [A review of experiential learning, design thinking and AI in science teacher education finds limited empirical validation and little evidence of lasting effects on teaching practice](design-thinking-experiential-science-teacher-education-evidence-gap.md) — related
