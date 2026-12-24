---
type: claim
title: AutoTutor yields average learning gains of 0.3 to 0.8 sigma compared to reading text for an equivalent amount of time
description: AutoTutor yields average learning gains of 0.3 to 0.8 sigma compared to reading text for an equivalent amount of time
id: autotutor-learning-gains-0-3-to-0-8-sigma-vs-reading
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-17
evidence_strength: moderate
newest_evidence: 2016
source_checked: 2026-12-24
sources:
  - id: graesser-2016
    resource: "https://doi.org/10.1007/s40593-015-0086-4"
    title: "Graesser, A. C. (2016). Conversations with AutoTutor Help Students Learn. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-015-0086-4"
    author: Graesser, A. C.
    q: 3
    i: "?"
    kind: review
    rigour: 2
---

# AutoTutor yields average learning gains of 0.3 to 0.8 sigma compared to reading text for an equivalent amount of time

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · review `r2` · `q3`
> **Currency** · newest study 2016 · checked against its sources 2026-12-24 (automated, 1 of 1 entry) · not reviewed by a person

## Subclaims
`q3 i?` Across multiple studies, AutoTutor produced average learning gains between 0.3 sigma and 0.8 sigma relative to reading text for an equivalent amount of time, with substantially higher effect sizes against pre-test and no-study controls. [→ Graesser 2016](#graesser-2016)

## Evidence

### Graesser 2016

Graesser, A. C. (2016). Conversations with AutoTutor Help Students Learn. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-015-0086-4

`q3 · i?` · `review · r2`

The article summarizes multiple AutoTutor studies comparing learning to reading text for equivalent time, reporting gains "between 0.3 sigma (Nye et al. 2014) and 0.8 (Graesser et al. 2008)". Effect sizes are described as substantially higher against pre-test and no-study controls.

> "reports covering multiple studies have reported average learning gains that vary between 0.3 sigma (Nye et al. 2014) and 0.8 (Graesser et al. 2008) when compared to reading text for an equivalent amount of time"

## Studies bearing on this claim

<!-- synthesis:start -->
*Do learners learn more by talking a topic through with a computer tutor than by reading about it?* This table gathers the studies behind this claim and the 6 narrower claims that bear on it: **5 distinct studies** (3 review, 2 causal), `q2`–`q3`, 1 of 5 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Graesser 2016](https://doi.org/10.1007/s40593-015-0086-4) | q3 · review · r2 | i? | this claim |
| [Nye 2014](https://doi.org/10.1007/s40593-014-0029-5) | q2 · review · r2 | i3; i?; i2 | [AutoTutor produces learning gains averaging about 0.8 standard deviations over static-text](autotutor-learning-gains-0-8-sigma.md) (supports); [In WHY2 physics studies, AutoTutor outperformed read-textbook and no-materials controls an](why2-autotutor-physics-gains.md) (supports); [Early AutoTutor versions gained about 0.5 σ over textbook controls, with gains depending o](early-autotutor-gains-test-type-dependence.md) (qualifies) |
| [Nicole C. Krämer & Gary Bente 2010](https://doi.org/10.1007/s10648-010-9123-x) | q2 · review · r2 | i? | [The review reports that AutoTutor improves learning by nearly one letter grade compared wi](autotutor-improves-learning-one-letter-grade.md) (supports) |
| [Robin Schmucker 2024](https://doi.org/10.1007/978-3-031-64302-6_6) | q2 · causal · r2 | i? | [In Evaluation 2, Ruffle&Riley showed no significant learning gains over reading despite re](rr-eval2-no-gain-advantage-over-reading.md) (counts against); [Ruffle&Riley, teacher QA and LLM QA chatbots and reading show no significant post-test dif](rr-no-posttest-difference-four-conditions.md) (counts against) |
| [Robin Schmucker 2023](https://doi.org/10.48550/arxiv.2310.01420) | q2 · causal · r2 | i? | [Ruffle&Riley, teacher QA and LLM QA chatbots and reading show no significant post-test dif](rr-no-posttest-difference-four-conditions.md) (counts against) |
<!-- synthesis:end -->

## Discussion

## Related Claims

- [Intelligent tutoring raised test scores by a median of 0.66 standard deviations over conventional instruction across 50 controlled evaluations](its-meta-analysis-median-es-066-sd.md) — the general claim this finding bears on, with the studies behind it
- [The review reports that AutoTutor improves learning by nearly one letter grade compared with reading a textbook for an equivalent time or with a pretest](autotutor-improves-learning-one-letter-grade.md) — related
- [In one direct comparison on Newtonian physics, AutoTutor's learning gains were virtually equivalent to those of one-to-one computer-mediated tutoring by experienced human tutors](autotutor-gains-equivalent-to-human-tutoring.md) — related
- [AutoTutor achieved learning gains comparable to human tutors in physics and computer literacy](autotutor-learning-gains-comparable-human-tutors.md) — related
- [The talking head contributes little to AutoTutor's learning gains; the content of the conversation matters](autotutor-content-matters-not-talking-head.md) — related
- [AutoTutor cannot handle most student questions, so student question frequency extinguishes quickly in tutoring sessions](autotutor-student-questions-extinguish.md) — related
- [AutoTutor produces learning gains averaging about 0.8 standard deviations over static-textbook controls, and bystanders cannot distinguish its tutoring turns from a human tutor's](autotutor-learning-gains-0-8-sigma.md) — related
- [Early AutoTutor versions gained about 0.5 σ over textbook controls, with gains depending on test type (cloze 0.64 σ, deep 0.28 σ, shallow 0.15 σ)](early-autotutor-gains-test-type-dependence.md) — a narrower finding that bears on this claim
- [Reinforcement learning used for micro-adaptation showed potential learning gains of up to 1 sigma over poorly-optimized dialog or no dialog (per the article, citing Chi et al. 2014)](reinforcement-learning-micro-adaptation-gains.md) — related
- [In WHY2 physics studies, AutoTutor outperformed read-textbook and no-materials controls and performed comparably to WHY2/Atlas and non-expert human tutors](why2-autotutor-physics-gains.md) — a narrower finding that bears on this claim
- [Reanalysis suggests the 2-sigma tutoring effect was confounded with mastery learning, yielding a net tutoring effect of about .85 ES](two-sigma-confound-mastery-learning-net-85.md) — related
- [A deep-level reasoning questions condition outperformed interactive AutoTutor in computer literacy, with preliminary physics results showing comparable gains](deep-level-questions-vicarious-beats-interactive-computer-literacy.md) — related
