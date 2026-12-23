---
type: claim
title: "Retention trajectories diverged by centre: Centre 1 retained gains at 30 days while Centre 2 showed significant post-to-delayed decay"
description: "Retention trajectories diverged by centre: Centre 1 retained gains at 30 days while Centre 2 showed significant post-to-delayed decay"
id: podcast-retention-divergence-massed-vs-distributed
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-09-27
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: joshi-u-2026
    resource: "https://doi.org/10.1186/s12909-026-10080-6"
    title: "Joshi U, Sarkar A, Shukla A, Shrimali S, Bezbaruah NK, B Sanjay Kini, Baisil S, Sheth Z, Bhargava P, Shah S. (2026). Ears for examinations: a multicentre quasi-experimental evaluation of AI-generated revision podcasts on learning outcomes and retention among medical students. BMC Medical Education. https://doi.org/10.1186/s12909-026-10080-6"
    author: Joshi U, Sarkar A, Shukla A, Shrimali S, Bezbaruah NK, B Sanjay Kini, Baisil S, Sheth Z, Bhargava P, Shah S.
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# Retention trajectories diverged by centre: Centre 1 retained gains at 30 days while Centre 2 showed significant post-to-delayed decay

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: local conditions change quickly

## Subclaims
`q2 i?` In the LMM, post-to-delayed change was significant only at Centre 2 (Holm-adjusted p = 0.033), while Centre 1 remained above baseline at delayed follow-up. [→ Joshi U 2026](#joshi-u-2026)

## Evidence

### Joshi U 2026

Joshi U, Sarkar A, Shukla A, Shrimali S, Bezbaruah NK, B Sanjay Kini, Baisil S, Sheth Z, Bhargava P, Shah S. (2026). Ears for examinations: a multicentre quasi-experimental evaluation of AI-generated revision podcasts on learning outcomes and retention among medical students. BMC Medical Education. https://doi.org/10.1186/s12909-026-10080-6

`q2 · i?` · `causal · r1`

Primary linear mixed-effects model (TotalScore ~ Timepoint + Centre + Timepoint×Centre + (1|StudyID)) with Holm-adjusted planned contrasts; model-estimated means were 35.8 to 34.6 at Centre 1 versus 45.0 to 41.0 at Centre 2. No effect size printed for this contrast.

> "Immediate pre–post gains were statistically clear in both centers (Holm-adjusted p < 0.001), while post–delayed change was significant only at Centre 2 (Holm-adjusted p = 0.033)."

## Discussion
Problems in the article itself, found on checking this page against it: Table 7 prints the adjusted Centre 2 coefficient (5.22, SE 1.82, 95% CI 1.62 to 8.82) with p = 0.005, but the text and discussion give p = 0.485 for it and build the mediation finding on that; the text's p value cannot be right.

## Learner Variables
- [Long-Term Memory](../learner-variables/long-term-memory.md) — outcome: instruction changes it

## Related Claims
- [Medical students' MCQ scores rose significantly from pre-test to immediate post-test at both study centres after AI-generated revision podcasts, in a one-group pre-post study](ai-revision-podcasts-immediate-learning-gains-medical-students.md) — related
- [Medical students' scores on application and analysis items, as well as recall, rose from before to after AI revision podcasts at both centres, in a one-group pre-post study](podcast-gains-higher-order-domains.md) — related
- [Topic-wise gains were heterogeneous, with some topics showing no meaningful change](podcast-topic-wise-gain-heterogeneity.md) — related
- [Gains from a one-week intensive second-language course held at a three-week follow-up with no structured practice afterwards, in a single-group pilot.](l2-fluency-gains-persist-weeks-without-practice.md) — a broader claim this one bears on
- [Medical students who reported listening to more than half of six AI revision podcasts gained more from pre-test to post-test, after adjusting for baseline score and centre](podcast-dose-response-learning-gain.md) — related
- [Exploratory pre-post questionnaire comparisons showed descriptively higher post-program means but no statistically significant differences after Holm adjustment](exploratory-pre-post-null-holm-adjusted.md) — related
- [VeriForge's integrated workflow is associated with higher one-week delayed recall of domain terms and a higher retention rate (exploratory)](veriforge-delayed-recall-retention-rate.md) — related
- [AR training accelerates learning curves, with gains retained when AR is removed](ar-accelerates-learning-curve-retention.md) — related
- [Delayed post-test performance of feedback recipients still exceeds control group post-test performance](wcf-delayed-still-exceeds-control.md) — related
