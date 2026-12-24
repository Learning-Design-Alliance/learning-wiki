---
type: claim
title: "At the median cutoff, proactive and reactive tutoring show no significant difference in MAP growth, and the larger proactive benefit estimated for students farther below the cutoff was not statistically significant"
description: "At the median cutoff, proactive and reactive tutoring show no significant difference in MAP growth, and the larger proactive benefit estimated for students farther below the cutoff was not statistically significant"
id: didc-cutoff-null-proactive-benefit-increases-below-cutoff
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: weak
newest_evidence: 2026
sources:
  - id: ashish-gurung-2026
    resource: "https://doi.org/10.48550/arxiv.2605.11155"
    title: "Ashish Gurung, Ge Gao, Jordan Gutterman, Danielle R. Thomas, Shivang Gupta, Lee Branstetter, Emma Brunskill, Vincent Aleven, Kenneth R. Koedinger. (2026). Improving Hybrid Human-AI Tutoring by Differentiating Human Tutor Roles Based on Student Needs. arXiv preprint. https://arxiv.org/abs/2605.11155 [doi:10.48550/arxiv.2605.11155](https://doi.org/10.48550/arxiv.2605.11155)"
    author: Ashish Gurung, Ge Gao, Jordan Gutterman, Danielle R. Thomas, Shivang Gupta, Lee Branstetter, Emma Brunskill, Vincent Aleven, Kenneth R. Koedinger
    q: 2
    i: "?"
    kind: causal
    rigour: 2
  - id: ashish-gurung-2026-2
    resource: "https://arxiv.org/abs/2605.11155"
    title: "Ashish Gurung, Ge Gao, Jordan Gutterman, Danielle R. Thomas, Shivang Gupta, Lee Branstetter, Emma Brunskill, Vincent Aleven, Kenneth R. Koedinger. (2026). Improving Hybrid Human-AI Tutoring by Differentiating Human Tutor Roles Based on Student Needs. arXiv preprint. https://arxiv.org/abs/2605.11155"
    author: Ashish Gurung, Ge Gao, Jordan Gutterman, Danielle R. Thomas, Shivang Gupta, Lee Branstetter, Emma Brunskill, Vincent Aleven, Kenneth R. Koedinger
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# At the median cutoff, proactive and reactive tutoring show no significant difference in MAP growth, and the larger proactive benefit estimated for students farther below the cutoff was not statistically significant

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person
> **Design limits** · Ashish Gurung 2026 (2): the intervention came bundled with another change (read from the study by two models, 2026-10-25)

## Subclaims
`q2 i?` At the cutoff, the difference between proactive and reactive tutoring on relative MAP growth was not statistically significant (-0.33, p = .579), while reactive students at the cutoff achieved 1.74x expected growth. [→ Ashish Gurung 2026](#ashish-gurung-2026)
`q2 i?` The proactive-by-prior-performance interaction was not statistically significant (-1.61, p = .247), but its magnitude suggests the proactive benefit increased by approximately 1.6x per SD below the cutoff. [→ Ashish Gurung 2026 (2)](#ashish-gurung-2026-2)

## Evidence

### Ashish Gurung 2026

Ashish Gurung, Ge Gao, Jordan Gutterman, Danielle R. Thomas, Shivang Gupta, Lee Branstetter, Emma Brunskill, Vincent Aleven, Kenneth R. Koedinger. (2026). Improving Hybrid Human-AI Tutoring by Differentiating Human Tutor Roles Based on Student Needs. arXiv preprint. https://arxiv.org/abs/2605.11155 [doi:10.48550/arxiv.2605.11155](https://doi.org/10.48550/arxiv.2605.11155)

`q2 · i?` · `causal · r2`

DiDC analysis (Equation 4) on the IK-bandwidth subsample estimating the treatment effect at the median cutoff, with prior performance standardized within grades. The proactive-reactive difference at the cutoff was "not statistically significant (-0.33, p = .579)"; equivalence was not tested.

> "At the cutoff, students in the reactive group achieved 1.74×expected MAP growth (+74%, p = .007). Although proactive students at the cutoff showed numerically lower growth, this difference was not statistically significant (-0.33, p = .579)."

### Ashish Gurung 2026 (2)

Ashish Gurung, Ge Gao, Jordan Gutterman, Danielle R. Thomas, Shivang Gupta, Lee Branstetter, Emma Brunskill, Vincent Aleven, Kenneth R. Koedinger. (2026). Improving Hybrid Human-AI Tutoring by Differentiating Human Tutor Roles Based on Student Needs. arXiv preprint. https://arxiv.org/abs/2605.11155

`q2 · i?` · `causal · r2`

DiDC heterogeneity estimate (Equation 4) on the IK-bandwidth subsample. The interaction was "not statistically significant (-1.61, p = .247)"; the authors interpret the point estimate as indicating the proactive benefit increased by approximately 1.6x per SD below the cutoff.

> "The in- teraction between proactive tutoring and prior performance was also not statistically significant (-1.61, p = .247); how- ever, the magnitude of this estimate suggests a meaningful pattern."

## Discussion
Problems in the article itself, found on checking this page against it: The text says the skill-proficiency gap widened by 3.69 skills, but Table 6 gives an interaction of -1.52 (not significant); 3.69 is the baseline gap (2.17) plus that estimate.

## Related Claims

- [Learners in all three assistance conditions improved significantly from pre-test to post-test, with no detectable difference in adjusted post-test scores between conditions](equal-learning-gains-across-visual-proactive-tutoring-conditions.md) — the general claim this finding bears on, with the studies behind it
- [Below-median students given proactive tutoring gained more in relative MAP growth than higher-scoring students given reactive tutoring, significantly in the full sample but only marginally near the cutoff (p = .065)](proactive-tutoring-larger-relative-map-growth.md) — related
- [Students near the placement cutoff showed 61% more relative MAP growth in the human-AI tutoring period than in the earlier AI-only period, with no concurrent comparison group and no significant rise in the full sample](human-ai-tutoring-improves-map-growth-over-ai-only.md) — related
- [IXL time on task was 25% higher in the human-AI tutoring period than in the earlier AI-only period, with no significant difference between proactive and reactive groups](human-ai-tutoring-increases-time-on-task.md) — related
- [IXL skill proficiency was 36% higher in the human-AI tutoring period than in the earlier AI-only period, and the lead of reactively tutored students grew significantly only in the full sample](human-ai-tutoring-skill-proficiency-gap-widens.md) — reports the opposite
- [Proactive tutoring increases learners' use of metacognitive help tools compared with reactive tutoring](proactive-tutoring-increases-metacognitive-help-use.md) — related
- [Proactive tutoring increases learners' use of lexical help tools compared with reactive tutoring](proactive-tutoring-increases-lexical-help-use.md) — related
- [High dosage tutoring can raise test scores for academically at-risk students, but its effectiveness when run at scale is not yet known](high-dosage-tutoring-accelerated-growth-at-risk.md) — a broader claim this one bears on
- [Grade cutoffs are arbitrary because adjacent scores receiving different grades are not significantly different, per the author's statistical argument](grade-cutoffs-arbitrary-adjacent-scores.md) — related
- [At Site 2, in one group with no comparison group, below-grade-level students passed more lessons during tutoring than before, while at-or-above-grade-level students passed fewer lessons](site2-needy-students-pass-more-lessons.md) — related
