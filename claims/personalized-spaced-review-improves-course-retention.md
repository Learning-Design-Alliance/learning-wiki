---
type: claim
title: Review scheduled by a model of each student's memory improved end-of-semester retention in a middle-school language course more than massed or uniformly spaced review of the same duration
description: In a semester-long middle-school foreign-language course, personalized review chosen by a model combining memory theory with estimates of individual differences raised retention on a cumulative exam by 16.5% over massed study and 10.0% over one-size-fits-all spaced review, with review time matched.
id: personalized-spaced-review-improves-course-retention
status: review
generated:
  by: "process:article-ingest"
  at: 2026-11-05
evidence_strength: moderate
newest_evidence: 2014
source_checked: 2026-12-10
sources:
  - id: lindsey-et-al-2014
    resource: "https://doi.org/10.1177/0956797613504302"
    title: "Lindsey, R. V., Shroyer, J. D., Pashler, H., & Mozer, M. C. (2014). Improving students' long-term knowledge retention through personalized review. *Psychological Science, 25*(3), 639–647. [doi:10.1177/0956797613504302](https://doi.org/10.1177/0956797613504302)"
    author: "Lindsey, R. V., Shroyer, J. D., Pashler, H., & Mozer, M. C."
    q: 2
    i: "?"
    n: not stated in the abstract
    kind: causal
    rigour: "?"
---

# Review scheduled by a model of each student's memory improved end-of-semester retention in a middle-school language course more than massed or uniformly spaced review of the same duration

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r?` · `q2` · n=not stated in the abstract
> **Currency** · newest study 2014 · checked against its sources 2026-12-10 (automated, 1 of 1 entry) · not reviewed by a person

The personalized method decides which material each student should review and when, by combining a psychological theory of memory with statistical estimates of how individual students and items differ. It ran inside retrieval-practice software used in the course.

## Subclaims
`q2 i?` On a cumulative exam given after the end of the semester, time-matched personalized review yielded a 16.5% boost in course retention over massed study (described by the authors as current educational practice) and a 10.0% improvement over a one-size-fits-all spaced review schedule. [→ Lindsey et al. 2014](#lindsey-et-al-2014)

## Evidence

### Lindsey et al. 2014

Lindsey, R. V., Shroyer, J. D., Pashler, H., & Mozer, M. C. (2014). Improving students' long-term knowledge retention through personalized review. *Psychological Science, 25*(3), 639–647. [doi:10.1177/0956797613504302](https://doi.org/10.1177/0956797613504302)

`q2 · comparison of time-matched review strategies within one course; the abstract does not describe how strategies were assigned` · `i? · results reported as percentage improvements in retention, not as a standardised effect size` · `n=not stated in the abstract` · `causal · r?`

The authors developed a method for systematic, personalized [spaced review](../elements/spaced-repetition.md) that combines statistical techniques for inferring individual differences with a psychological theory of memory, and built it into [retrieval-practice](../elements/retrieval-practice.md) software used throughout a semester-long middle-school foreign-language course. A cumulative exam given after the semester's end compared three review strategies matched for time: massed study, a one-size-fits-all spaced schedule, and personalized review. This entry was written from the published abstract: the full text was not available to this ingest, so the number of students, how strategies were assigned to students and material, the delay to the exam, the exact meaning of the percentage improvements and the authors' stated limitations are not recorded here.

## Studies bearing on this claim

<!-- synthesis:start -->
*Does letting a memory model or the learner's own answers set the review times beat a fixed schedule?* This table gathers the studies behind this claim and the 5 narrower claims that bear on it: **6 distinct studies** (6 causal), `q2`–`q3`, 2 of 6 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Lindsey et al. 2014](https://doi.org/10.1177/0956797613504302) | q2 · causal · r? | i? | this claim |
| [Pavlik 2008](https://doi.org/10.1037/1076-898x.14.2.101) | q3 · causal · r2 | i2 | [Scheduling each vocabulary pair when its expected long-term gain per second of practice pe](model-optimized-practice-schedule-higher-one-week-recall.md) (supports) |
| [Utkarsh Upadhyay 2021](https://doi.org/10.1038/s41539-021-00105-8) | q3 · causal · r2 | i? | [ML-optimized item selection helps learners retain content 67% longer than a difficulty-bas](select-ml-item-selection-67-percent-longer-retention.md) (supports) |
| [Luke G. Eglington and Philip I. Pavlik Jr 2020](https://doi.org/10.1038/s41539-020-00074-4) | q3 · causal · r? | i? | [Experimentally, adaptive scheduling at OET 0.86 and 0.94 produced significantly higher fin](experiment-oet-86-94-significantly-higher-recall.md) (supports) |
| Mettler et al. 2011 | q3 · causal · r2 | i? | [ARTS yields higher post-test accuracy than the Atkinson algorithm apart from trials invest](arts-higher-posttest-accuracy-than-atkinson.md) (qualifies) |
| [Mahir Akgun and Sacip Toker 2026](https://doi.org/10.48550/arxiv.2606.22328) | q3 · causal · r2 | i3 | [Adaptive spaced retrieval practice produced higher end-of-semester posttest performance th](adaptive-retrieval-posttest-retention-advantage.md) (qualifies) |
<!-- synthesis:end -->

## Discussion

The result supports scheduling review by a learner model rather than a fixed schedule, in one course and one subject. Whether "16.5%" is a relative or a percentage-point improvement should be read from the full article before the number is used to size a design decision.

## Related Claims

- [Weekly spaced recall quizzes on fundamental concepts significantly improve 6-month retention of those concepts in a precalculus course](spaced-recall-quizzes-improve-long-term-retention-fundamental-math-concepts.md) — the general claim this finding bears on, with the studies behind it
- [Spaced Practice Improves Retention](spaced-practice-improves-retention.md) — a broader claim this one bears on
- [Classroom quizzing delivered by clickers, computer software, or paper improves student performance on classroom exams in middle school and college courses](classroom-quizzing-improves-exam-performance-across-grades-and-content.md) — cites this study at second hand
