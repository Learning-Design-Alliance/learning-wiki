---
type: claim
title: Spacing out retrieval practice produces better long-term retention than massing it
status: review
generated:
  by: claude/unspecified
  at: 2026-12-24
id: spaced-retrieval-outperforms-restudy
evidence_strength: pending
newest_evidence: 2021
sources:
  - id: latimier-et-al-2021
    resource: "https://doi.org/10.1007/s10648-020-09572-8"
    title: "Latimier, A., Peyre, H., & Ramus, F. (2021). A Meta-Analytic Review of the Benefit of Spacing out Retrieval Practice Episodes on Retention. *Educational Psychology Review, 33*(3), 959–987. [doi:10.1007/s10648-020-09572-8](https://doi.org/10.1007/s10648-020-09572-8)"
    author: "Latimier, A., Peyre, H., & Ramus, F."
    q: 4
    i: 2
    n: 39 effect sizes (subset 1)
    kind: quant-synthesis
    rigour: "?"
---

# Spacing out retrieval practice produces better long-term retention than massing it

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · quant-synthesis `r?` · `q4` · `i2` medium · n=39 effect sizes (subset 1)
> **Currency** · newest study 2021 · not yet checked against its sources · not reviewed by a person

<!-- title before 2026-10-15: Spaced Retrieval Outperforms Restudy -->

Retrieving information from memory at spaced intervals produces stronger, longer-lasting retention than re-reading or restudying the same material. The claim concerns the *interaction* of spacing and retrieval — not either effect alone.

## Subclaims

`q4 i2` A meta-analysis of 29 studies finds that spacing out retrieval-practice episodes produces meaningfully better long-term retention than massing them, but the underlying studies compare spaced vs. massed retrieval practice rather than retrieval practice vs. restudy, so this evidence supports the spacing half of the claim more directly than the retrieval-vs-restudy half. [→ Latimier et al. 2021](#latimier-et-al-2021)
`q3 i1` In a calculus course with 180 students, spreading three quiz questions per objective over three quizzes gave higher end-of-course scores than putting them on one quiz (0.77 against 0.71, g = 0.32). [→ Lyle et al. 2022](#lyle-et-al-2022)
`q3 i?` Across eight introductory science, engineering and psychology courses (578 students), spreading quiz questions over three quizzes gave no reliable gain over one quiz (1.50 points, 95% interval -0.18 to 3.26). [→ Bego et al. 2024](#bego-et-al-2024)

## Evidence

### Latimier et al. 2021

Latimier, A., Peyre, H., & Ramus, F. (2021). A Meta-Analytic Review of the Benefit of Spacing out Retrieval Practice Episodes on Retention. *Educational Psychology Review, 33*(3), 959–987. [doi:10.1007/s10648-020-09572-8](https://doi.org/10.1007/s10648-020-09572-8)

`q4 · meta-analysis (robust variance estimation over 29 studies)` · `i2 · medium effect, g=0.74` · `n=39 effect sizes (subset 1)` · `quant-synthesis · r?`

Meta-analysis of 29 studies on spaced retrieval practice, split into two subsets to answer two questions. Subset 1 (39 aggregated effect sizes) tested whether spaced retrieval practice produces better final-retention memory than massed retrieval practice, and found a benefit for spacing (Hedges' g = 0.74). Subset 2 (54 effect sizes) tested whether an expanding spacing schedule beats a uniform one during retrieval practice and found no reliable difference (g = 0.034); the number of retrieval exposures per item moderated this null result. Note the comparator in subset 1 is *massed* retrieval practice, not passive restudy/re-reading — the meta-analysis establishes that spacing matters within retrieval practice, and does not itself contrast retrieval practice against restudy.

### Lyle et al. 2022

Lyle, K. B., Bego, C. R., Ralston, P. A. S., & Immekus, J. C. (2022). Spaced Retrieval Practice Imposes Desirable Difficulty in Calculus Learning. *Educational Psychology Review, 34*(3), 1799–1812. [https://doi.org/10.1007/s10648-022-09677-2](https://doi.org/10.1007/s10648-022-09677-2)

`q3 · within-subject field experiment` · `i1 · small effect, g = 0.32` · `n=180 engineering undergraduates` · `causal · r2`

180 engineering undergraduates in a calculus course answered three quiz questions on each of 24 learning objectives. For half the objectives all three came on one quiz, for the other half they were spread over three quizzes two weeks apart; which objectives were spaced was swapped between two randomly formed groups. On a test on the last day of the course, scores were higher for spaced objectives (0.77 against 0.71, g = 0.32). The last practice on a topic came later in the spaced condition, so the gap between practice and test was shorter there.

> "This difference was statistically significant, t(179) = 4.64, p < 0.001, Hedges’ gav = 0.32."

### Bego et al. 2024

Bego, C. R., Lyle, K. B., Ralston, P. A. S., Immekus, J. C., Chastain, R. J., Haynes, L. D., Hoyt, L. K., Pigg, R. M., Rabin, S. D., Scobee, M. W., & Starr, T. L. (2024). Single-paper meta-analyses of the effects of spaced retrieval practice in nine introductory STEM courses: is the glass half full or half empty? *International Journal of STEM Education, 11*(1), 9. [https://doi.org/10.1186/s40594-024-00468-5](https://doi.org/10.1186/s40594-024-00468-5)

`q3 · within-subject field experiments in eight courses` · `i? · no effect size reported` · `n=578 undergraduates in eight courses` · `causal · r2`

The same quiz design was run in eight other introductory science, engineering and psychology courses with 578 undergraduates. Three practice questions per objective came on one quiz or were spread over three quizzes two weeks apart, with a test on the last day of class. In no course was the difference reliable, and scores favoured spacing in only five of the eight. Pooled over the eight courses, spacing raised scores by 1.50 percentage points (95% interval -0.18 to 3.26), which is not reliable. Adding the calculus course made the pooled gain 2.06 points (0.16 to 3.97). Results varied widely between courses.

> "The eight-course meta-analysis using the full dataset (Meta-Analysis 1) revealed a mean improvement of 1.50% (SE = 0.91%), with a 95% confidence interval of − 0.18 to 3.26%, which indicated that the effect was not significant."

## Discussion

**Why the combination matters.** Spacing and retrieval are each powerful individually, but the claim here concerns their interaction: retrieval attempts spaced over time force effortful reconstruction of memory at successive points, which is theorized to strengthen retrieval routes more than passive restudy at either spaced or massed intervals. The mechanism is usually framed in terms of [information processing theory](../theories/information-processing-theory.md) — successful retrieval modifies the memory trace in ways restudy does not — and relates to working-memory constraints described in [chunking reduces working memory load](chunking-reduces-working-memory-load.md).

**Boundary conditions to expect.** The literature on this claim generally indicates the advantage depends on successful or near-successful retrieval: if learners cannot retrieve anything, a retrieval attempt may add little or even entrench errors [-M], and very long spacing intervals can make retrieval so difficult that it fails [-M]. Feedback after retrieval attempts is typically treated as a moderator — see [feedback improves learning](../claims/feedback-improves-learning.md) for the general case. The one entry on this page does not test these conditions.

**Open questions.** Optimal spacing intervals relative to the retention interval, durability of the effect beyond laboratory materials, and how the effect interacts with learner expertise all remain to be specified with cited evidence on this page. The expertise question parallels the [expertise reversal effect](../theories/expertise-reversal-effect.md): retrieval demands that benefit novices may impose unnecessary load on advanced learners [~M], and the [cognitive overload degrades learning](cognitive-overload-degrades-learning.md) page describes the general failure mode when task difficulty exceeds available capacity.

**Design implication.** The one meta-analysis recorded above compares spaced with massed retrieval, not retrieval with restudy, so the "outperforms restudy" half of this claim still rests on the separate testing-effect literature. Practitioners should pair spaced retrieval with feedback and success rates high enough that retrieval attempts are effortful but achievable. In practice this means scheduling retrieval attempts at expanding or fixed intervals across sessions rather than within one sitting, keeping initial retrieval success rates moderate (learners should sometimes struggle but usually succeed), and correcting errors immediately after each attempt.

The meta-analysis found a clear advantage for spaced over massed retrieval practice. In real college courses the picture is weaker. One team found a small gain in calculus (g = 0.32) and, with the same design, no reliable gain across eight other introductory courses. In those courses students also met the material in homework and examinations, and many test items were near the ceiling, either of which could hide an effect. The result does not show that spacing makes no difference there.

## Learner Variables
- [Long-Term Memory](../learner-variables/long-term-memory.md) — outcome: instruction changes it

## Related Claims

- [Chunking reduces working memory load](chunking-reduces-working-memory-load.md) — working-memory constraints shape how much can be successfully retrieved in one attempt
- [Cognitive overload degrades learning](cognitive-overload-degrades-learning.md) — overly difficult retrieval attempts can exceed available capacity
- [Active learning improves exam performance](active-learning-improves-exam-performance.md) — retrieval practice is a form of active learning with direct assessment consequences
- [Feedback improves learning](../claims/feedback-improves-learning.md) — feedback after retrieval attempts is a key moderator of whether errors are corrected or entrenched
- [Expertise reversal effect](../theories/expertise-reversal-effect.md) — retrieval demands that help novices may become counterproductive for advanced learners
- [Spaced Retrieval Improves Retention](spaced-retrieval-improves-retention.md) — related
- [Retrieval practice and spaced retrieval improve achievement and retention by medium amounts, while interleaving helps category learning only for some materials and blocking beats it for words](desirable-difficulties-enhance-learning.md) — related
- [Spaced Practice Improves Retention](spaced-practice-improves-retention.md) — related
- [Spacing content over time and interweaving different content strengthens learning and retention](spacing-interleaving-improve-retention.md) — related
- [Performance on final tests of learning is improved when multiple study sessions are spaced apart in time rather than massed in immediate succession](spacing-improves-final-test-performance.md) — related
- [Spaced retrieval practice outperformed both massed retrieval practice and no-practice control on delayed financial knowledge, while massed and control did not differ](spaced-beats-massed-and-control-financial-knowledge.md) — a narrower finding that bears on this claim
- [Recent research identifies time intervals during which spaced study should occur to maximize memory retention](optimal-spacing-intervals-maximize-retention.md) — related
- [Retrieval practice improves long-term retention](retrieval-practice-improves-retention.md) — related
- [Spaced retrieval practice produces better final retention than massed retrieval even though spacing lowers initial retrieval success, and more absolute spacing enhances long-term retention](spaced-retrieval-outperforms-massed-retrieval-despite-lower-initial-recall.md) — possibly the same claim (merge candidate)
- [Learners Misjudge Spacing Benefits](learners-misjudge-spacing-benefits.md) — related
- [The spacing benefit holds even at very short retention intervals, contradicting the Peterson paradox](spacing-benefit-short-retention-no-peterson-paradox.md) — related
- [Structured CAI with spaced practice and spaced review produced better recall and retention than unstructured CAI](structured-cai-spacing-improves-recall-and-retention.md) — related
- [Distributed practice outperforms massed practice for long-term learning, with a possible foreign-language exception](distributed-practice-beats-massed-with-exception.md) — a broader claim this one bears on
- [Distributed (spaced) learning is reported to work best compared with massed study in one long session](distributed-practice-beats-cramming-principle.md) — related
- [LTP exhibits electrophysiological properties that make it an attractive candidate memory mechanism, including rapid induction, persistence up to at least a year, and greater persistence with spaced than massed induction protocols](ltp-properties-attractive-memory-mechanism.md) — related
- [Massed review at end of film produced significantly greater learning than no review or spaced review](massed-review-greater-learning-than-spaced-or-none.md) — reports the opposite
- [Massed instruction may potentiate learning in certain circumstances, particularly those involving motor learning](massed-learning-motor-learning-circumstances.md) — related
- [Spaced and massed anatomy instruction produced no significant difference in long-term knowledge retention among DPT students](spaced-massed-anatomy-retention-null-dpt.md) — a narrower finding that bears on this claim
- [Spaced (distributed) practice sessions produced better retention of technical skills than massed practice for novice learners](spaced-practice-better-retention-than-massed.md) — related
- [Spacing material at regular separated intervals beats cramming, and multitasking harms learning, according to cognitive psychology research cited by the article](spacing-beats-cramming-multitasking-harms-learning.md) — related
- [Spacing study sessions supports long-term retention whereas massing supports only short-term performance (the spacing effect)](spacing-effect-spacing-versus-massing.md) — related
- [Question type and feedback availability may moderate the spacing effect in classroom settings, forming a three-way boundary condition](question-type-feedback-moderate-classroom-spacing-effect.md) — a narrower finding that bears on this claim
- [Instructional techniques map onto specific learning functions: spacing to memory, worked examples to induction, self-explanation to sense-making](instructional-techniques-map-to-learning-functions.md) — a narrower finding that bears on this claim
- [Practice spacing optimization: high-probability scheduling under high failure costs, but some spacing is always preferred](pso-some-spacing-always-preferred.md) — a narrower finding that bears on this claim
- [Spaced quizzing reduces overall performance on calculus practice quizzes relative to massed quizzing](spacing-reduces-quiz-practice-performance.md) — the cost during practice in the same calculus course
- [Total retrieval spacing improved one-week vocabulary recall while relative schedules were not distinguished](total-retrieval-spacing-beats-massed-but-relative-schedule-not-distinguished.md) — one-week vocabulary recall, same direction
- [Increasing the spacing of retrieval practice improves within-semester retention of precalculus knowledge on the final exam](spacing-retrieval-practice-within-semester-precalc.md) — an earlier course study by the team behind the calculus result
