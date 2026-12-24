---
type: claim
title: "Pairs of programmers made more code changes in response to proactive AI feedback than in a no-feedback control condition"
description: "Pairs of programmers made more code changes in response to proactive AI feedback than in a no-feedback control condition"
id: propact-feedback-increases-feedback-uptake
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-10-20
sources:
  - id: anahita-golrang-2026
    resource: "https://doi.org/10.48550/arxiv.2605.02703"
    title: "Anahita Golrang, Kshitij Sharma, Simon Dehaen, Olga Viberg. (2026). ProPACT: A Proactive AI-Driven Adaptive Collaborative Tutor for Pair Programming. https://arxiv.org/abs/2605.02703 [doi:10.48550/arxiv.2605.02703](https://doi.org/10.48550/arxiv.2605.02703)"
    author: Anahita Golrang, Kshitij Sharma, Simon Dehaen, Olga Viberg
    q: 3
    i: "?"
    kind: causal
    rigour: 2
---

# Pairs of programmers made more code changes in response to proactive AI feedback than in a no-feedback control condition

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q3`
> **Currency** · newest study 2026 · checked against its sources 2026-10-20 (automated, 1 of 1 entry) · not reviewed by a person

## Subclaims
`q3 i?` Feedback uptake, measured as code changes made after a piece of feedback and before the next trigger, was significantly higher in the feedback condition than in a control condition without feedback. [→ Anahita Golrang 2026](#anahita-golrang-2026)

## Evidence

### Anahita Golrang 2026

Anahita Golrang, Kshitij Sharma, Simon Dehaen, Olga Viberg. (2026). ProPACT: A Proactive AI-Driven Adaptive Collaborative Tutor for Pair Programming. https://arxiv.org/abs/2605.02703 [doi:10.48550/arxiv.2605.02703](https://doi.org/10.48550/arxiv.2605.02703)

`q3 · i?` · `causal · r2`

Within-subjects experiment (26 pairs of computing students, order of conditions balanced) comparing ProPACT feedback with no feedback; t-test on feedback uptake, operationalized via code snippets as changes made after receiving feedback, showed significantly higher uptake in the feedback condition. No effect size printed.

> "the last t-test with the 'feedback category' as the independent variable and 'feedback uptake' as the dependent variable shows a clear difference in the feedback uptake among the feedback categories (F[49.81] = -17.69, p<.0001, figure 3c). The feedback uptake on task is significantly higher in the feedback condition than the control condition."

## Discussion
Problems in the article itself, found on checking this page against it: The uptake result is printed as F[49.81] = -17.69; an F cannot be negative, so this is presumably a t. The methods promise paired t-tests on 26 pairs, but the reported degrees of freedom (44.7 to 50.0) are those of unpaired tests. The article does not say how uptake was counted in a condition with no feedback.

## Related Claims
- [Proactive multimodal feedback significantly increases debugging success in pair programming compared to no-feedback control](propact-proactive-feedback-improves-debugging-success.md) — related
- [Proactive multimodal feedback significantly reduces debugging time on task compared to control](propact-feedback-reduces-debugging-time.md) — related
- [Proactive feedback produces significant post-intervention increases in Joint Mental Effort of dyads](propact-feedback-increases-jme-post-intervention.md) — related
- [When EFL learners revised their writing after chatbot feedback, the revision repaired at least one error about 69% of the time](penny-feedback-successful-uptake.md) — related
- [Proactive feedback produces significant post-intervention increases in Joint Visual Attention of dyads](propact-feedback-increases-jva-post-intervention.md) — related
- [Feedback containing concrete suggestions is significantly related to successful uptake of peer feedback in higher education](concrete-suggestions-linked-successful-uptake-peer-feedback.md) — related
