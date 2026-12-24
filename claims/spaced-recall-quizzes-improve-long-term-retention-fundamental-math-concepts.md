---
type: claim
title: Weekly spaced recall quizzes on fundamental concepts significantly improve 6-month retention of those concepts in a precalculus course
description: Weekly spaced recall quizzes on fundamental concepts significantly improve 6-month retention of those concepts in a precalculus course
id: spaced-recall-quizzes-improve-long-term-retention-fundamental-math-concepts
status: review
generated:
  by: claude/unspecified
  at: 2026-12-24
evidence_strength: moderate
newest_evidence: 2024
source_checked: 2026-12-24
sources:
  - id: lindquist-2024
    resource: "https://doi.org/10.1007/s11251-024-09680-w"
    title: "Lindquist, D. S., Sparrow, B. E., & Lindquist, J. M. (2024). Spaced recall reduces forgetting of fundamental mathematical concepts in a post high school precalculus course. Instructional Science, 52, 859-878. https://doi.org/10.1007/s11251-024-09680-w"
    author: "Lindquist, D. S., Sparrow, B. E., & Lindquist, J. M."
    q: 3
    i: "?"
    kind: causal
    rigour: 2
  - id: bailey-et-al-2021
    resource: "https://doi.org/10.1371/journal.pone.0250143"
    title: "Bailey, E. G., Greenall, R. F., Tullis, M. M., & Williams, K. R. (2021). The retention benefits of cumulative versus non-cumulative midterms in introductory biology may depend on students’ reasoning skills. *PLOS ONE, 16*(4), e0250143. [https://doi.org/10.1371/journal.pone.0250143](https://doi.org/10.1371/journal.pone.0250143)"
    author: "Bailey, E. G., Greenall, R. F., Tullis, M. M., & Williams, K. R."
    q: 3
    i: "?"
    n: 62 undergraduates on the five-month retention exam
    kind: causal
    rigour: 2
---

# Weekly spaced recall quizzes on fundamental concepts significantly improve 6-month retention of those concepts in a precalculus course

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 2 causal `r2` · `q3` · n=62 undergraduates on the five-month retention exam
> **Currency** · newest study 2024 · checked against its sources 2026-12-24 (automated, 2 of 2 entries) · not reviewed by a person
> **Design limits** · Lindquist 2024: groups were assigned but students were analysed as independent (read from the study by two models, 2026-10-25)

## Subclaims
`q3 i?` Students who took weekly spaced recall quizzes on fundamental concepts scored significantly higher on a retention index of 10 fundamental concepts 6 months later than students quizzed on current material (81.6% vs 77.3%). [→ Lindquist 2024](#lindquist-2024)
`q3 i?` In a biology course, midterms that kept returning to earlier units did not reliably improve retention five months later compared with midterms on the current unit. [→ Bailey et al. 2021](#bailey-et-al-2021)

## Evidence

### Lindquist 2024

Lindquist, D. S., Sparrow, B. E., & Lindquist, J. M. (2024). Spaced recall reduces forgetting of fundamental mathematical concepts in a post high school precalculus course. Instructional Science, 52, 859-878. https://doi.org/10.1007/s11251-024-09680-w

`q3 · i?` · `causal · r2`

Randomized classroom experiment in 17 sections of a precalculus course at USMAPS with N=128 students (60 control, 68 treatment). Treatment took weekly quizzes on 12 fundamental concepts cycling every 28 days; control was quizzed on current material. The article reports "The p-value of 0.012" for the retention index difference; no effect size is printed.

> "the mean performance (retention index) of the treatment group (81.6%) is higher than that of the control group (77.3%) . The p-value of 0.012 provides statistically significant evidence that the control and treatment group did not perform the same on those 24 specific problems."

### Bailey et al. 2021

Bailey, E. G., Greenall, R. F., Tullis, M. M., & Williams, K. R. (2021). The retention benefits of cumulative versus non-cumulative midterms in introductory biology may depend on students’ reasoning skills. *PLOS ONE, 16*(4), e0250143. [https://doi.org/10.1371/journal.pone.0250143](https://doi.org/10.1371/journal.pone.0250143)

`q3 · quasi-experiment, one section per condition` · `i? · no effect size reported` · `n=62 undergraduates on the five-month retention exam` · `causal · r2`

Two sections of an introductory biology course for non-majors took seven short midterms. In one section about half of each midterm reviewed earlier units; in the other nearly all of it covered the current unit. The sections did not differ on the final exam, and among the 62 students who returned about five months later they did not differ on a retention exam either, t = 1.16, p = 0.25. Cumulative midterms appeared to help retention for students with weaker reasoning scores and to hurt it for those with stronger scores. The subject was biology, not mathematics, and few students returned.

> "Again, Fig 4A shows no statistical difference in retention between the section that had cumulative midterms and the section that had non-cumulative midterms (t(1, 60) = 1.16, p = 0.25; n = 62)."

## Studies bearing on this claim

<!-- synthesis:start -->
*Do quizzes and tests that bring back earlier material improve what students remember at the end of the course or later, over testing only the current material?* This table gathers the studies behind this claim and the 12 narrower claims that bear on it: **9 distinct studies** (7 causal, 2 associational), `q2`–`q3`, 2 of 9 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Lindquist 2024](https://doi.org/10.1007/s11251-024-09680-w) | q3 · causal · r2 | i? | this claim; [Spaced recall quizzing significantly improves overall post-test performance on fundamental](spaced-recall-improves-posttest-without-harming-new-learning.md) (supports) |
| [Bailey et al. 2021](https://doi.org/10.1371/journal.pone.0250143) | q3 · causal · r2 | i? | this claim; [In a course with frequent assessment, cumulative versus non-cumulative midterm format has ](cumulative-midterms-no-final-exam-effect-frequent-testing.md) (counts against); [Midterm format has no overall effect on retention exam scores five months after the course](midterm-format-no-overall-retention-effect.md) (counts against) |
| [Keith B. Lyle 2022](https://doi.org/10.1007/s10648-022-09677-2) | q3 · causal · r2 | i1 | [Spaced quizzing increases end-of-semester retention of calculus learning objectives relati](spacing-increases-calculus-retention.md) (supports) |
| [Lyle et al. 2020](https://doi.org/10.1007/s10648-019-09489-x) | q3 · causal · r2 | i3 | [Increasing the spacing of retrieval practice improves within-semester retention of precalc](spacing-retrieval-practice-within-semester-precalc.md) (supports); [Increasing the spacing of retrieval practice improves retention of precalculus knowledge a](spacing-retrieval-practice-across-semester-precalc.md) (supports) |
| [Walck-Shannon 2019](https://doi.org/10.1187/cbe.18-08-0163) | q2 · associational · r2 | i? | [Delayed re-quizzing predicts higher low-stakes cumulative posttest scores when controlling](delayed-requizzing-posttest-gain.md) (supports); [Delayed re-quizzing predicts higher high-stakes cumulative final exam scores when controll](delayed-requizzing-final-exam-gain.md) (supports) |
| [Lindsey et al. 2014](https://doi.org/10.1177/0956797613504302) | q2 · causal · r? | i? | [Review scheduled by a model of each student's memory improved end-of-semester retention in](personalized-spaced-review-improves-course-retention.md) (supports) |
| [Riggs C. Daniel 2020](https://doi.org/10.1187/cbe.19-09-0189) | q2 · associational · r2 | i? | [Reviewing early-term Quizzical questions in the weeks before the final is associated with ](early-topic-review-cumulative-final.md) (supports) |
| [Kerdijk 2015](https://doi.org/10.1111/medu.12756) | q3 · causal · r? | i? | [No evidence for a short-term effect of cumulative assessment on overall knowledge gain](no-short-term-effect-overall-knowledge-gain.md) (counts against) |
| [Bego 2024](https://doi.org/10.1186/s40594-024-00468-5) | q3 · causal · r2 | i? | [Spaced retrieval practice did not significantly improve criterial-test performance in any ](no-significant-spacing-effect-criterial-test-full-dataset.md) (counts against) |
<!-- synthesis:end -->

## Discussion

Lindquist et al. (2024) and Bailey et al. (2021) both compared tests that return to earlier content with tests on current content and measured retention about half a year later, but in different subjects and with different schedules. The precalculus quizzes cycled weekly through a fixed set of 12 fundamental concepts, while the biology midterms sampled earlier units. The precalculus study found a gain and the biology study found none overall, with few students returning for the last test. No independent study found so far repeats the precalculus design.

## Related Claims

- [Research findings show that various types of learning benefit from spaced study, with demonstrations of these benefits in educational settings](spacing-benefits-diverse-learning-educational-settings.md) — the general claim this finding bears on, with the studies behind it

- [Spaced Retrieval Improves Retention](spaced-retrieval-improves-retention.md) — the general claim this finding bears on, with the studies behind it
- [Retention scores showed no significant class-hour effect (p = 0.093) in a spaced recall quiz experiment, and the treatment effect stayed significant with hour in the model](spaced-recall-effective-regardless-class-hour.md) — related
- [Spaced recall quizzing significantly improves overall post-test performance on fundamental mathematics, with no significant difference on the exam covering current material](spaced-recall-improves-posttest-without-harming-new-learning.md) — related
- [Spaced recall quizzing improves long-term retention even when immediate feedback is not provided](testing-effect-persists-without-immediate-feedback.md) — related
- [Retention after spaced recall quizzes showed no detectable instructor effect across six instructors of differing experience](spaced-recall-effective-regardless-instructor-experience.md) — related
- [Classroom quizzing delivered by clickers, computer software, or paper improves student performance on classroom exams in middle school and college courses](classroom-quizzing-improves-exam-performance-across-grades-and-content.md) — related
- [Retrieval practice improves long-term retention](retrieval-practice-improves-retention.md) — a broader claim this one bears on
- [Spaced quizzing increases end-of-semester retention of calculus learning objectives relative to massed quizzing](spacing-increases-calculus-retention.md) — related
- [Full engagement with weekly Smartwork active-learning quizzes is associated with significantly higher marks on class test, exam, coursework and overall module performance](full-engagement-smartwork-higher-performance-all-assessments.md) — related
- [Benefits of testing extend to classroom settings, including daily exams, online quizzes, and end-of-lecture recall (review-reported)](testing-benefits-extend-to-classroom.md) — related
- [The testing effect replicates in actual classroom settings, with results generally favorable to retrieval practice regardless of feedback](testing-effect-replicates-classroom-settings.md) — a broader claim this one bears on
- [Among students who went on to calculus, extra retrieval practice improved within-semester but not across-semester retention of precalculus knowledge](practice-amount-effect-time-limited-precalc.md) — related
- [Increasing the spacing of retrieval practice improves retention of precalculus knowledge across the final exam and a test at the start of a calculus course four weeks later](spacing-retrieval-practice-across-semester-precalc.md) — related
- [Increasing the spacing of retrieval practice improves within-semester retention of precalculus knowledge on the final exam](spacing-retrieval-practice-within-semester-precalc.md) — related
- [Secondary classes with weekly quizzes scored better on final exams than classes with only one or two quizzes](rosenshine-weekly-quizzes-better-final-exams.md) — related
- [Long-term retention after five months depends on an interaction between midterm format and students' entry scientific reasoning skills](cumulative-midterms-reasoning-retention-interaction.md) — the biology result that depends on reasoning skill
