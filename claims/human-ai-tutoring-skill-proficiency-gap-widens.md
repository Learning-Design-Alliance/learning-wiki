---
type: claim
title: "IXL skill proficiency was 36% higher in the human-AI tutoring period than in the earlier AI-only period, and the lead of reactively tutored students grew significantly only in the full sample"
description: "IXL skill proficiency was 36% higher in the human-AI tutoring period than in the earlier AI-only period, and the lead of reactively tutored students grew significantly only in the full sample"
id: human-ai-tutoring-skill-proficiency-gap-widens
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: mixed
newest_evidence: 2026
source_checked: 2026-10-20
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

# IXL skill proficiency was 36% higher in the human-AI tutoring period than in the earlier AI-only period, and the lead of reactively tutored students grew significantly only in the full sample

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q2`
> **Currency** · newest study 2026 · checked against its sources 2026-10-20 (automated, 2 of 2 entries) · not reviewed by a person
<!-- title before 2026-10-15: Human-AI tutoring increases IXL skill proficiency by 36%, but the proficiency gap widens in favor of reactively tutored students -->

## Subclaims
`q2 i?` Student skill proficiency in IXL was significantly higher in the human-AI tutoring period than in the earlier AI-only period (36% in the IK bandwidth; +6.10 skills, p<.001). [→ Ashish Gurung 2026](#ashish-gurung-2026)
`q2 i?` Both groups rose and the reactive group stayed ahead; the authors print a widening of 3.69 skills (14.79%), but the group-by-period estimate was -1.52 skills and not significant in the IK bandwidth, and -2.56 and significant in the full sample. [→ Ashish Gurung 2026 (2)](#ashish-gurung-2026-2)

## Evidence

### Ashish Gurung 2026

Ashish Gurung, Ge Gao, Jordan Gutterman, Danielle R. Thomas, Shivang Gupta, Lee Branstetter, Emma Brunskill, Vincent Aleven, Kenneth R. Koedinger. (2026). Improving Hybrid Human-AI Tutoring by Differentiating Human Tutor Roles Based on Student Needs. arXiv preprint. https://arxiv.org/abs/2605.11155 [doi:10.48550/arxiv.2605.11155](https://doi.org/10.48550/arxiv.2605.11155)

`q2 · i?` · `causal · r2`

Within-subject DiD analysis of IXL skill proficiency (SmartScore-based skills mastered) over the 10 weeks before each MAP test. Improvement was "significant improvement in student skill proficiency in both the IK bandwidth subsample (36%; +6.10 skills, p<.001)" and the full sample.

> "human-AI tutoring was associated with significant improvement in student skill proficiency in both the IK bandwidth subsample (36%; +6.10 skills, p<.001) and the full sample (42%; +6.75 skills, p <.001)."

### Ashish Gurung 2026 (2)

Ashish Gurung, Ge Gao, Jordan Gutterman, Danielle R. Thomas, Shivang Gupta, Lee Branstetter, Emma Brunskill, Vincent Aleven, Kenneth R. Koedinger. (2026). Improving Hybrid Human-AI Tutoring by Differentiating Human Tutor Roles Based on Student Needs. arXiv preprint. https://arxiv.org/abs/2605.11155

`q2 · i?` · `causal · r2`

DiD comparison of proactive versus reactive groups on IXL skill proficiency (Table 6). The article reports the "proficiency gap widened by 3.69 skills (14.79%)" favoring the reactive group; the proactive group had lower baseline proficiency (-2.17, p=.067 in the IK bandwidth). The 3.69 equals that baseline gap plus Table 6's interaction (-1.52, not significant), so it is the later gap rather than the widening.

> "Following the introduction of human support, despite improvements for both groups, the proficiency gap widened by 3.69 skills (14.79%), with the reactive group demonstrating greater proficiency than their proactive peers."

## Discussion
Problems in the article itself, found on checking this page against it: The text says the skill-proficiency gap widened by 3.69 skills, but Table 6 gives an interaction of -1.52 (not significant); 3.69 is the baseline gap (2.17) plus that estimate.

## Related Claims
- [Students near the placement cutoff showed 61% more relative MAP growth in the human-AI tutoring period than in the earlier AI-only period, with no concurrent comparison group and no significant rise in the full sample](human-ai-tutoring-improves-map-growth-over-ai-only.md) — related
- [IXL time on task was 25% higher in the human-AI tutoring period than in the earlier AI-only period, with no significant difference between proactive and reactive groups](human-ai-tutoring-increases-time-on-task.md) — related
- [Below-median students given proactive tutoring gained more in relative MAP growth than higher-scoring students given reactive tutoring, significantly in the full sample but only marginally near the cutoff (p = .065)](proactive-tutoring-larger-relative-map-growth.md) — reports the opposite
- [At the median cutoff, proactive and reactive tutoring show no significant difference in MAP growth, and the larger proactive benefit estimated for students farther below the cutoff was not statistically significant](didc-cutoff-null-proactive-benefit-increases-below-cutoff.md) — reports the opposite
