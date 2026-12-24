---
type: claim
title: "In one meta-analysis of U.S. K-12 studies, tutoring systems that offer worked examples or on-demand hints outperform classroom instruction"
description: "In one meta-analysis of U.S. K-12 studies, tutoring systems that offer worked examples or on-demand hints outperform classroom instruction"
id: its-on-demand-features-significant-effects
status: review
generated:
  by: claude/unspecified
  at: 2026-12-24
evidence_strength: moderate
newest_evidence: 2025
sources:
  - id: walter-l-leite-2025
    resource: "https://arxiv.org/abs/2511.04997"
    title: "Walter L. Leite, Huibin Zhang, Shibani Rana, Yide Hao, Amber D. Hatch, Lingchen Kong, Huan Kuang. (2025). Do intelligent tutoring systems benefit K-12 students? A meta-analysis and evaluation of heterogeneity of treatment effects in the U.S. https://arxiv.org/abs/2511.04997"
    author: Walter L. Leite, Huibin Zhang, Shibani Rana, Yide Hao, Amber D. Hatch, Lingchen Kong, Huan Kuang
    q: 3
    i: "?"
    kind: quant-synthesis
    rigour: 3
  - id: mclaren-et-al-2008
    resource: "https://doi.org/10.1007/978-3-540-69132-7_75"
    title: "McLaren, B. M., Lim, S.-J., & Koedinger, K. R. (2008). When Is Assistance Helpful to Learning? Results in Combining Worked Examples and Intelligent Tutoring. *Intelligent Tutoring Systems, Lecture Notes in Computer Science*, 677-680. [https://doi.org/10.1007/978-3-540-69132-7_75](https://doi.org/10.1007/978-3-540-69132-7_75)"
    author: "McLaren, B. M., Lim, S.-J., & Koedinger, K. R."
    q: 3
    i: "?"
    n: 204 chemistry learners across three studies
    kind: causal
    rigour: 2
  - id: long-2015
    resource: "https://doi.org/10.1184/r1/6723413"
    title: "Long, Y. (2015). *Supporting Learner-Controlled Problem Selection in Intelligent Tutoring Systems* [Doctoral dissertation, Carnegie Mellon University]. [https://doi.org/10.1184/r1/6723413](https://doi.org/10.1184/r1/6723413)"
    author: Long, Y.
    q: 3
    i: 1
    n: 200 students in grades 6 to 8
    kind: causal
    rigour: 2
---

# In one meta-analysis of U.S. K-12 studies, tutoring systems that offer worked examples or on-demand hints outperform classroom instruction

> **Claim** · [All claims](index.md)
> **Evidence** · 3 studies · 2 causal `r2`, 1 quant-synthesis `r3` · `q3` · `i1` small
> **Currency** · newest study 2025 · 1 of 3 entries checked against their sources (automated) · not reviewed by a person

## Subclaims
`q3 i?` ITS providing worked-out examples (g=0.324) and on-demand hints (g=0.316) showed statistically significant effect sizes; just-in-time hints (g=0.337) did not. [→ Walter L. Leite 2025](#walter-l-leite-2025)
`q3 i?` Adding worked examples to a chemistry tutor did not raise learning gains over tutored problems alone in three experiments, though it saved time. [→ McLaren et al. 2008](#mclaren-et-al-2008)
`q3 i1` In an equation-solving tutor, letting students choose practice levels with coaching on how to choose gave larger gains than system-chosen problems (d = .30), but no lasting advantage. [→ Long 2015](#long-2015)

## Evidence

### Walter L. Leite 2025

Walter L. Leite, Huibin Zhang, Shibani Rana, Yide Hao, Amber D. Hatch, Lingchen Kong, Huan Kuang. (2025). Do intelligent tutoring systems benefit K-12 students? A meta-analysis and evaluation of heterogeneity of treatment effects in the U.S. https://arxiv.org/abs/2511.04997

`q3 · i?` · `quant-synthesis · r3`

Subgroup meta-regression across six ITS support types (Table 6). Worked-out examples (K=59), on-demand hints (K=37), motivation support (K=23), and reading materials (K=40) were significant; just-in-time hints (K=18) and video sequences (K=2) were not.

> "The effect sizes were similar for g=0.337 for just-in-time hints, worked-out examples (g=0.324), and on-demand hints (g=0.316). In contrast, effect sizes were lower for motivation support (g=0.265), reading materials (g=0.247), and video sequences (g=0.243)."

### McLaren et al. 2008

McLaren, B. M., Lim, S.-J., & Koedinger, K. R. (2008). When Is Assistance Helpful to Learning? Results in Combining Worked Examples and Intelligent Tutoring. *Intelligent Tutoring Systems, Lecture Notes in Computer Science*, 677-680. [https://doi.org/10.1007/978-3-540-69132-7_75](https://doi.org/10.1007/978-3-540-69132-7_75)

`q3 · three between-subjects experiments, short conference paper` · `i? · no effect size reported` · `n=204 chemistry learners across three studies` · `causal · r2`

Three experiments with 63, 60 and 81 participants used a web-based intelligent tutor for high school chemistry. One group solved 10 tutored problems (15 in the first study); the other alternated between studying a worked example and solving a matching tutored problem. Both groups learned, but the group with examples did not learn more than the group with tutored problems alone. It took 21% less time over the same problems, and its learning efficiency was reliably higher in two of the three studies. The examples were assigned, not chosen, and the comparison was the same tutor without examples, not classroom teaching.

> "On the other hand, the students in the Examples Conditions did not learn more than those in the Problems Conditions, contrary to previous findings such as [7]."

### Long 2015

Long, Y. (2015). *Supporting Learner-Controlled Problem Selection in Intelligent Tutoring Systems* [Doctoral dissertation, Carnegie Mellon University]. [https://doi.org/10.1184/r1/6723413](https://doi.org/10.1184/r1/6723413)

`q3 · randomised classroom experiment, doctoral dissertation` · `i1 · small effect on equation-solving gains, d = .30` · `n=200 students in grades 6 to 8` · `causal · r2`

In a classroom experiment with 200 middle school students, an equation-solving tutor either let students pick the level to practise, with features that encouraged them to move on once a level was mastered, or chose every problem for them. Learning gains were larger with supported choice (F (1, 192) = 4.486, p = .035, d = .30). Pre-test scores were close to ceiling and overall scores did not rise. In a later unit without the supporting features, the conditions did not differ. The choice was of practice problems, not of hints or worked examples, and it was combined with coaching on how to choose.

> "variable revealed that the main effect of condition is significant (F (1, 192) = 4.486, p = .035, d = .30)."

## Discussion

The meta-analysis shows that tutors with these features beat classroom teaching; it does not isolate the features. Three experiments that did isolate worked examples found no extra learning over tutored problems, only a saving of time. One classroom experiment found a small benefit of letting students choose practice levels, but the choice came with coaching and the benefit did not carry over to the next unit.

## Related Claims

- [Worked examples benefit learning even compared to tutored problem solving with on-demand guidance, indicating the effect is not an artefact of weak control conditions](worked-examples-beat-tutored-problem-solving.md) — the general claim this finding bears on, with the studies behind it

- [Learners receiving ChatGPT-generated hints showed statistically significant learning gains compared to a no-hint control in an online mathematics tutoring experiment](chatgpt-hints-significant-gains-versus-control.md) — the general claim this finding bears on, with the studies behind it
- [Students rarely request on-demand hints in this tutor, with no significant differences between conditions or proficiency groups](on-demand-hint-requests-rare-and-equivalent.md) — related
- [Not requesting any hints in at least one problem is related to greater wheel-spinning, consistent with help avoidance](hint-avoidance-related-greater-wheel-spinning.md) — related
- [Time spent with bottom-out hints correlates positively with learning, consistent with spontaneous self-explanation](bottom-out-hint-time-positive-learning-relation.md) — related
- [Students frequently used on-demand help ineffectively, and raw help frequency correlated negatively with learning gains](ineffective-help-seeking-log-data-findings.md) — reports the opposite
- [Single log-file features per task show very small p-values but weak fit, with number of hints seen the strongest single predictor of perceived task-difficulty.](single-per-task-features-weak-fit.md) — related
- [Student choice correlates positively with solution-strategy hints and cognitive-depth metrics, and radio problem type is a negative hub against Cluster A](choice-correlates-with-strategy-and-depth.md) — related
