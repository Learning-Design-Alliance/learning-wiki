---
type: claim
title: Replacing Leitner with HLR in production slightly increased overall activity and lessons but significantly decreased practice-session retention
description: Replacing Leitner with HLR in production slightly increased overall activity and lessons but significantly decreased practice-session retention
id: hlr-vs-leitner-experiment-practice-decrease
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-04
evidence_strength: moderate
newest_evidence: 2016
sources:
  - id: settles-and-meeder-2016
    resource: "https://github.com/duolingo/halflife-regression"
    title: "Burr Settles and Brendan Meeder. (2016). A Trainable Spaced Repetition Model for Language Learning. Proceedings of the 54th Annual Meeting of the Association for Computational Linguistics. https://github.com/duolingo/halflife-regression"
    author: Burr Settles and Brendan Meeder
    q: 3
    i: "?"
    kind: causal
    rigour: 2
---

# Replacing Leitner with HLR in production slightly increased overall activity and lessons but significantly decreased practice-session retention

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q3`
> **Currency** · newest study 2016 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i?` In a six-week randomized experiment with just under 1 million students, the HLR group showed a slight increase in overall activity and new lessons but a statistically significant decrease in practice retention (Table 4: -7.3%, p < 0.001). [→ Settles and & Meeder 2016](#settles-and-meeder-2016)

## Evidence

### Settles and & Meeder 2016

Burr Settles and Brendan Meeder. (2016). A Trainable Spaced Repetition Model for Language Learning. Proceedings of the 54th Annual Meeting of the Association for Computational Linguistics. https://github.com/duolingo/halflife-regression

`q3 · i?` · `causal · r2`

Controlled user experiment I in the Duolingo production system: students randomly assigned to HLR (experiment) or Leitner (control) for six weeks, just under 1 million students. Table 4 reports practice retention change of -7.3%, marked significant at p < 0.001.

> "The HLR group showed a slight increase in overall activity and new lessons, but a significant decrease in practice."

## Discussion


## Related Claims
- [Dropping lexeme tag features (HLR-lex) significantly increased all three daily retention metrics in a 3.3-million-student experiment](hlr-lex-retention-increase-experiment.md) — related
- [Half-life regression reduces mean absolute error of recall prediction by at least 45% compared to the Leitner algorithm on Duolingo log data](hlr-reduces-mae-45-percent-vs-leitner.md) — related
