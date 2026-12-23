---
type: claim
title: "Adding emotion-matched teaching strategies to an LLM tutor's prompt raised automatic pedagogy scores for the largest model under a simple prompt, with small or inconsistent changes for smaller models and a complex prompt"
description: "Adding emotion-matched teaching strategies to an LLM tutor's prompt raised automatic pedagogy scores for the largest model under a simple prompt, with small or inconsistent changes for smaller models and a complex prompt"
id: emotion-aware-prompting-improves-pedagogical-quality
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2025
sources:
  - id: debanjana-kar-2025
    resource: "https://doi.org/10.48550/arxiv.2508.19993"
    title: "Debanjana Kar, Leopold Böss, Dacia Braca, Sebastian Dennerlein, Nina Hubig, Philipp Wintersberger, and Yufang Hou. (2025). MathBuddy: A Multimodal System for Affective Math Tutoring. https://arxiv.org/abs/2508.19993 [doi:10.48550/arxiv.2508.19993](https://doi.org/10.48550/arxiv.2508.19993)"
    author: Debanjana Kar, Leopold Böss, Dacia Braca, Sebastian Dennerlein, Nina Hubig, Philipp Wintersberger, and Yufang Hou
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Adding emotion-matched teaching strategies to an LLM tutor's prompt raised automatic pedagogy scores for the largest model under a simple prompt, with small or inconsistent changes for smaller models and a complex prompt

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Feature-enhanced (emotion-aware) versions of tutoring LLMs are reported to score better than their baselines on automatic pedagogical evaluation under a simple prompt (largest model: win rate 0.59 to 0.82, overall score 0.85 to 0.88), but one smaller model's overall score did not change, and under a complex prompt the largest model barely moved (0.73 to 0.74) and another fell (0.74 to 0.64). [→ Debanjana Kar 2025](#debanjana-kar-2025)

## Evidence

### Debanjana Kar 2025

Debanjana Kar, Leopold Böss, Dacia Braca, Sebastian Dennerlein, Nina Hubig, Philipp Wintersberger, and Yufang Hou. (2025). MathBuddy: A Multimodal System for Affective Math Tutoring. https://arxiv.org/abs/2508.19993 [doi:10.48550/arxiv.2508.19993](https://doi.org/10.48550/arxiv.2508.19993)

`q2 · i?` · `design · r2`

Automatic evaluation on the MathDial Bridge benchmark (327 human-annotated conversations) using Win Rate and DAMR with an ensemble LLM-as-judge, comparing emotion-enhanced models against baseline tutoring models. The authors say the enhanced versions "perform consistently better compared to their respective baseline versions", but their Tables 1 and 2 show ties and one decline. The scores rate tutor responses, not student learning.

> "with much larger models like LearnLM 2.0, we see that the feature enhanced version produces responses with more desirable pedagogical qualities in six out of the eight dimensions and is comparable for the rest of the dimensions"

## Discussion
Problems in the article itself, found on checking this page against it: The text says the enhanced LearnLM improves on six of eight dimensions, but Table 1 shows gains on five (ties on Mistake Location, Actionability and Tutor Tone); the claimed 'consistent results' with the complex prompt include a fall from 0.74 to 0.64 for LlemmaMM.

## Related Claims
- [Emotion features improve tutor performance only when grounded in education-theory-based pedagogical strategies; emotion information alone misguides a smaller model](emotion-plus-theory-prompting-ablation-gain.md) — related
- [MisconceptionTutor achieves higher pedagogical quality (DAMR) than BaselineTutor on nearly all dimensions, with small-to-moderate effect sizes](misconception-tutor-higher-damr-pedagogical-quality.md) — related
- [MathBuddy's multimodal emotion aggregation matched participant-reviewed emotions at 60% overall accuracy, with sharply reduced recall for the Neutral class](multimodal-emotion-aggregation-60-percent-accuracy.md) — related
