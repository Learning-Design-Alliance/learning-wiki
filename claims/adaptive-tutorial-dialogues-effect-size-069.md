---
type: claim
title: Students receiving adaptive tutorial dialogues in EER-Tutor outperformed peers receiving non-adaptive dialogues, with effect size 0.69 on learning gains
description: Students receiving adaptive tutorial dialogues in EER-Tutor outperformed peers receiving non-adaptive dialogues, with effect size 0.69 on learning gains
id: adaptive-tutorial-dialogues-effect-size-069
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-28
evidence_strength: moderate
newest_evidence: 2016
source_checked: 2026-12-05
sources:
  - id: antonija-mitrovic-pramuditha-suraweera-2016
    resource: "https://doi.org/10.1007/s40593-015-0084-6"
    title: "Antonija Mitrovic & Pramuditha Suraweera. (2016). Teaching Database Design with Constraint-Based Tutors. Int J Artif Intell Educ 26:448–456. https://doi.org/10.1007/s40593-015-0084-6"
    author: "Antonija Mitrovic & Pramuditha Suraweera"
    q: 2
    i: 2
    kind: causal
    rigour: "?"
---

# Students receiving adaptive tutorial dialogues in EER-Tutor outperformed peers receiving non-adaptive dialogues, with effect size 0.69 on learning gains

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r?` · `q2` · `i2` medium
> **Currency** · newest study 2016 · checked against its sources 2026-12-05 (automated, 1 of 1 entry) · not reviewed by a person

## Subclaims
`q2 i2` In a March 2010 study, students with adaptive dialogues outperformed peers with non-adaptive dialogs, effect size 0.69 on learning gains after approximately 100 minutes of interaction. [→ Antonija Mitrovic & Pramuditha Suraweera 2016](#antonija-mitrovic-pramuditha-suraweera-2016)

## Evidence

### Antonija Mitrovic & Pramuditha Suraweera 2016

Antonija Mitrovic & Pramuditha Suraweera. (2016). Teaching Database Design with Constraint-Based Tutors. Int J Artif Intell Educ 26:448–456. https://doi.org/10.1007/s40593-015-0084-6

`q2 · i2` · `causal · r?`

A study of adaptive tutorial dialogues in EER-Tutor where dialogs are selected based on the student model and individualized by adaptation rules. The article reports "the effect size 0.69 on learning gains" and notes the only difference between groups was dialogue adaptivity.

> "In a study conducted in March 2010, the students who had adaptive dialogs outperformed their peers who only received non-adaptive dialogs, with the effect size 0.69 on learning gains after approximately 100 min of interaction with the system (Weerasinghe et al. 2010)."

## Studies bearing on this claim

<!-- synthesis:start -->
*Does adapting a tutor's dialogue, hints or prompts to the learner beat giving everyone the same ones?* This table gathers the studies behind this claim and the 3 narrower claims that bear on it: **4 distinct studies** (2 causal, 1 review, 1 theoretical), `q2`, 2 of 4 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Antonija Mitrovic & Pramuditha Suraweera 2016](https://doi.org/10.1007/s40593-015-0084-6) | q2 · causal · r? | i2 | this claim |
| [Nye 2014](https://doi.org/10.1007/s40593-014-0029-5) | q2 · review · r2 | i2 | [DeepTutor's macro-adaptive learning-progressions selection produced 0.79 σ pretest-posttes](deeptutor-macro-adaptivity-gains.md) (supports) |
| [Nye 2016](https://doi.org/10.1007/s40593-016-0098-8) | q2 · theoretical · r3 | i? | [Reinforcement learning used for micro-adaptation showed potential learning gains of up to ](reinforcement-learning-micro-adaptation-gains.md) (qualifies) |
| [Kochmar 2020](https://doi.org/10.1007/978-3-030-52240-7_26) | q2 · causal · r2 | i? | [Deep personalization feedback selection yields higher student learning gains than a non-pe](deep-personalization-feedback-higher-learning-gains.md) (supports) |
<!-- synthesis:end -->

## Discussion

## Related Claims

- [Intelligent tutoring systems improve achievement over non-individualised instruction](adaptive-learning-improves-outcomes.md) — the general claim this finding bears on, with the studies behind it
- [Human-tutoring transcript analysis informed BEETLE II tactics, including defaulting to the full answer after three unsuccessful elicitation attempts](tutor-tactics-three-attempt-bottom-out.md) — related
- [An approximately hour-long interactive computer tutorial on orthographic projection produced significant pre–post performance gains for most students](orthographic-projection-tutorial-gains.md) — related
- [In one single-group pretest-posttest study with no comparison group, tutors' pooled scores rose by a significant 7.4% after scenario-based tutor lessons; three lessons with established construct validity showed gains, while three newer lessons showed no significant gains](scenario-lessons-pooled-74-percent-gain.md) — related
- [Theory-based feedback in EER-Tutor was more effective in supporting learning than the original designer-intuition feedback](theory-based-feedback-more-effective-eer-tutor.md) — related
- [Interactive CAL tutorials produced significant learning outcomes compared to non-CAL users but were not superior to noninteractive CAL](interactive-cal-not-superior-to-noninteractive-cal.md) — related
- [Deep personalization feedback selection yields higher student learning gains than a non-personalized baseline in a dialogue-based ITS](deep-personalization-feedback-higher-learning-gains.md) — a narrower finding that bears on this claim
