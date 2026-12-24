---
type: claim
title: Dialogue quality, indexed by Type-Token Ratio, increases with the number of AI interaction rounds
description: Dialogue quality, indexed by Type-Token Ratio, increases with the number of AI interaction rounds
id: ttr-increases-with-interaction-rounds
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: jiangbo-guo-2026
    resource: "https://doi.org/10.7716/aem.v15i3.4087"
    title: "Jiangbo Guo, Dong Wang, Min Cui, Xiaonong Yan, Lifang Ma, Xin Wang, Jianmin Wang, Zhang Zhao. (2026). Improving Teaching Engagement and Professional Core Competencies in Higher Vocational Humanities Courses Based on AI Chatbots. https://doi.org/10.7716/aem.v15i3.4087"
    author: Jiangbo Guo, Dong Wang, Min Cui, Xiaonong Yan, Lifang Ma, Xin Wang, Jianmin Wang, Zhang Zhao
    q: 2
    i: 3
    kind: causal
    rigour: 2
---

# Dialogue quality, indexed by Type-Token Ratio, increases with the number of AI interaction rounds

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2` · `i3` large
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person
> **Design limits** · Jiangbo Guo 2026: no comparison group; groups were assigned but students were analysed as independent (read from the study by two models, 2026-12-23)

## Subclaims
`q2 i3` The Type-Token Ratio increased with the number of interaction rounds (r=0.43, p < 0.001). [→ Jiangbo Guo 2026](#jiangbo-guo-2026)

## Evidence

### Jiangbo Guo 2026

Jiangbo Guo, Dong Wang, Min Cui, Xiaonong Yan, Lifang Ma, Xin Wang, Jianmin Wang, Zhang Zhao. (2026). Improving Teaching Engagement and Professional Core Competencies in Higher Vocational Humanities Courses Based on AI Chatbots. https://doi.org/10.7716/aem.v15i3.4087

`q2 · i3` · `causal · r2`

Correlational analysis of behavior-log dialogue data from the quasi-experiment, using the Type-Token Ratio as a supplementary indicator of dialogue quality; the article reports "r=0.43, p < 0.001". This is a correlation, not a manipulation.

> "The increase of TTR index with the number of interaction rounds (r=0.43, p < 0.001) confirms the improvement effect of dialogue on the complexity of language thinking"

## Discussion
Problems in the article itself, found on checking this page against it: The printed effect sizes do not match the printed means: behavioral engagement 4.82 (0.71) vs 4.12 (0.79) gives d of about 0.93, not 0.68, and cognitive engagement about 1.12, not 0.82. The article also gives two values each for the instant-feedback differences (0.62/0.58 and 0.87/0.93), the delay (60s and 30s), the indirect-effect interval, and the critical-thinking dose effect (6.8 and 9.74).

## Related Claims
- [Chatbot-assisted students showed larger gains or engagement with more frequent interaction, instant feedback and more professional task contexts](three-moderators-chatbot-intervention-effect.md) — related
- [Pseudo-interactive responses showed significantly more repetition: a lower type-token ratio than interactive responses (t = 3.371, p = .001)](pseudo-interactive-repetition-type-token.md) — related
- [With LLM-simulated students, normalized learning gain from an LLM maths tutor rose from 4 to 20 dialogue rounds and levelled off thereafter](learning-gain-saturates-twenty-rounds.md) — a broader claim this one bears on
- [Type-token ratio showed a non-monotonic relationship with predicted difficulty, with both very low and very high lexical diversity increasing predicted text difficulty](ttr-nonmonotonic-difficulty-pattern.md) — reports the opposite
- [GPT-assisted writing shows higher lexical diversity, richness, and noun/non-stopword ratios, while independently authored writing shows higher adverb ratio and sentence-length variability](stylometric-feature-differences-gpt-vs-human.md) — related
