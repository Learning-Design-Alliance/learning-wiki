---
type: claim
title: GenAI users showed higher RMSSD during writing, indicating lower stress-related physiological arousal than search-engine users
description: GenAI users showed higher RMSSD during writing, indicating lower stress-related physiological arousal than search-engine users
id: genai-lower-stress-arousal-rmssd
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: fangzhou-jin-2026
    resource: "https://doi.org/10.1007/s11145-026-10930-1"
    title: "Fangzhou Jin, Zicong Song, Rui Ren, Chin-Hsi Lin. (2026). Reducing stress, but limiting novelty and diversity: exploring generative AI's roles in writing. Reading and Writing. https://doi.org/10.1007/s11145-026-10930-1"
    author: Fangzhou Jin, Zicong Song, Rui Ren, Chin-Hsi Lin
    q: 2
    i: 3
    kind: causal
    rigour: 1
---

# GenAI users showed higher RMSSD during writing, indicating lower stress-related physiological arousal than search-engine users

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2` · `i3` large
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person
> **Design limits** · Fangzhou Jin 2026: the intervention came bundled with another change; groups were assigned but students were analysed as independent (read from the study by two models, 2026-12-23)

## Subclaims
`q2 i3` The GenAI group's total RMSSD was higher than the search-engine group's (t(71) = 3.76, p < 0.001; d = 0.88). [→ Fangzhou Jin 2026](#fangzhou-jin-2026)

## Evidence

### Fangzhou Jin 2026

Fangzhou Jin, Zicong Song, Rui Ren, Chin-Hsi Lin. (2026). Reducing stress, but limiting novelty and diversity: exploring generative AI's roles in writing. Reading and Writing. https://doi.org/10.1007/s11145-026-10930-1

`q2 · i3` · `causal · r1`

Between-group t-test of RMSSD recorded via ear-clip PPG during the post-test writing session: "Total RMSSD 61.77 (13.16) 49.78 (14.05) < 0.001 0.88"; d = 0.88 indicates higher RMSSD, i.e., lower stress-related physiological arousal, in the GenAI group.

> "Table 3 Heart-rate variability, by group Mean (SD) p d ChatGPT group (n = 36) Search-engine group (n = 37) Total RMSSD 61.77 (13.16) 49.78 (14.05) < 0.001 0.88"

## Discussion
Problems in the article itself, found on checking this page against it: Some printed statistics cannot be right: sentence length is given p = 0.09 with d = -0.09 (means 30.47 and 32.00, SDs 15.77 and 19.54), which implies p of about 0.7; and the single-predictor PLS-SEM path from GenAI use to HRV (0.511) should equal their correlation, printed as 0.41. The novelty-gain path (-0.742) also sits beside a zero-order correlation of -0.07, so it appears only after adjusting for the other gains.

## Related Claims
- [Eighth graders writing with GenAI support scored higher than search-engine peers on focus, structure, content and language](genai-higher-expository-writing-dimensions.md) — related
- [GenAI support showed no significant differences from search-engine support in lexical diversity, sentence complexity, or sentence length](genai-lexical-diversity-complexity-no-difference.md) — related
- [Positive performance changes during VR buzzwire training are linked to higher physiological arousal](arousal-performance-link-vr-motor-training.md) — related
- [HRV time-domain metrics (SDNN, RMSSD, AVNN) decrease significantly during surgical procedures under stress](hrv-time-metrics-decrease-under-surgical-stress.md) — a broader claim this one bears on
- [The search-engine group significantly outperformed the GenAI group on writing novelty](genai-novelty-gain-smaller.md) — related
- [Within writing sessions, intervals of GenAI use coincided with higher RMSSD bands and lower coded stress (exploratory)](genai-use-intervals-lower-stress.md) — possibly the same claim (merge candidate)
- [An adaptive COVID-19 simulation intervention increased heart rate variability (reduced physiologic stress) in emergency physicians during clinical shifts immediately following the intervention](adaptive-simulation-reduced-physiologic-stress-hrv.md) — related
- [In an exploratory PLS-SEM, GenAI use was positively associated with HRV and with focus, structure, content and language gains, negatively with novelty gain](plssem-genai-hrv-writing-gains.md) — related
