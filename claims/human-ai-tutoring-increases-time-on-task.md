---
type: claim
title: "IXL time on task was 25% higher in the human-AI tutoring period than in the earlier AI-only period, with no significant difference between proactive and reactive groups"
description: "IXL time on task was 25% higher in the human-AI tutoring period than in the earlier AI-only period, with no significant difference between proactive and reactive groups"
id: human-ai-tutoring-increases-time-on-task
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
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

# IXL time on task was 25% higher in the human-AI tutoring period than in the earlier AI-only period, with no significant difference between proactive and reactive groups

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q2`
> **Currency** · newest study 2026 · checked against its sources 2026-10-20 (automated, 2 of 2 entries) · not reviewed by a person
> **Design limits** · Ashish Gurung 2026 (2): the intervention came bundled with another change (read from the study by two models, 2026-10-25)

## Subclaims
`q2 i?` Student time on task in IXL was significantly higher in the human-AI tutoring period than in the earlier AI-only period (25% in the IK bandwidth), and time on task did not differ reliably between proactive and reactive tutoring. [→ Ashish Gurung 2026](#ashish-gurung-2026)
`q2 i?` No significant difference in time on task was found between proactive and reactive tutoring in either the IK bandwidth subsample or the full sample. [→ Ashish Gurung 2026 (2)](#ashish-gurung-2026-2)

## Evidence

### Ashish Gurung 2026

Ashish Gurung, Ge Gao, Jordan Gutterman, Danielle R. Thomas, Shivang Gupta, Lee Branstetter, Emma Brunskill, Vincent Aleven, Kenneth R. Koedinger. (2026). Improving Hybrid Human-AI Tutoring by Differentiating Human Tutor Roles Based on Student Needs. arXiv preprint. https://arxiv.org/abs/2605.11155 [doi:10.48550/arxiv.2605.11155](https://doi.org/10.48550/arxiv.2605.11155)

`q2 · i?` · `causal · r2`

Within-subject DiD analysis of IXL logs over the 10 school weeks preceding each MAP test. Human-AI tutoring was associated with higher "student time on task in both the IK bandwidth subsample (25%; +1.32 hours, p< .001)" and the full sample (31%; +1.61 hours, p<.001).

> "we find that human-AI tutoring associated with significant improvement in student time on task in both the IK bandwidth subsample (25%; +1.32 hours, p< .001) and the full sample (31%; +1.61 hours, p<.001)."

### Ashish Gurung 2026 (2)

Ashish Gurung, Ge Gao, Jordan Gutterman, Danielle R. Thomas, Shivang Gupta, Lee Branstetter, Emma Brunskill, Vincent Aleven, Kenneth R. Koedinger. (2026). Improving Hybrid Human-AI Tutoring by Differentiating Human Tutor Roles Based on Student Needs. arXiv preprint. https://arxiv.org/abs/2605.11155

`q2 · i?` · `causal · r2`

DiD comparison of proactive versus reactive groups on IXL time on task (Table 5). The article reports no "significant difference in time on task between proactive and reactive tutoring" in either sample; equivalence was not tested.

> "we did not find a significant difference in time on task between proactive and reactive tutoring in either the IK bandwidth subsample or the full sample, i.e., time on task did not differ reliably between the two tutoring approaches."

## Discussion
Problems in the article itself, found on checking this page against it: The text says the skill-proficiency gap widened by 3.69 skills, but Table 6 gives an interaction of -1.52 (not significant); 3.69 is the baseline gap (2.17) plus that estimate.

## Learner Variables
- [Time and Continuity](../learner-variables/time-and-continuity.md) — outcome: instruction changes it

## Related Claims
- [Students near the placement cutoff showed 61% more relative MAP growth in the human-AI tutoring period than in the earlier AI-only period, with no concurrent comparison group and no significant rise in the full sample](human-ai-tutoring-improves-map-growth-over-ai-only.md) — related
- [Both hint conditions took more time-on-task than control, but ChatGPT and human tutor conditions did not differ in session time](hint-conditions-time-on-task.md) — related
- [At the median cutoff, proactive and reactive tutoring show no significant difference in MAP growth, and the larger proactive benefit estimated for students farther below the cutoff was not statistically significant](didc-cutoff-null-proactive-benefit-increases-below-cutoff.md) — related
- [Below-median students given proactive tutoring gained more in relative MAP growth than higher-scoring students given reactive tutoring, significantly in the full sample but only marginally near the cutoff (p = .065)](proactive-tutoring-larger-relative-map-growth.md) — related
- [IXL skill proficiency was 36% higher in the human-AI tutoring period than in the earlier AI-only period, and the lead of reactively tutored students grew significantly only in the full sample](human-ai-tutoring-skill-proficiency-gap-widens.md) — related
- [Proactive AI agent dialogues showed stronger conceptual–adequate reasoning links while reactive dialogues showed stronger factual/off-task associations](proactive-agent-dialogues-integrated-epistemic-reasoning.md) — related
- [Proactive tutoring increases learners' use of metacognitive help tools compared with reactive tutoring](proactive-tutoring-increases-metacognitive-help-use.md) — related
- [Hybrid human-AI tutoring has a positive and statistically significant effect on students' time spent practicing with IXL math software at Site 1](hybrid-tutoring-increases-time-spent-site1.md) — related
- [Recruitment strategy, country, demographics, study quality, and comparison-group design do not significantly moderate tailored intervention effects](null-moderators-recruitment-demographics-quality.md) — related
