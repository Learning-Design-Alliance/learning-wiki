---
type: claim
title: Dropping lexeme tag features (HLR-lex) significantly increased all three daily retention metrics in a 3.3-million-student experiment
description: Dropping lexeme tag features (HLR-lex) significantly increased all three daily retention metrics in a 3.3-million-student experiment
id: hlr-lex-retention-increase-experiment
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

# Dropping lexeme tag features (HLR-lex) significantly increased all three daily retention metrics in a 3.3-million-student experiment

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q3`
> **Currency** · newest study 2016 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i?` In a two-week randomized experiment with 3.3 million students comparing HLR-lex (experiment) to HLR (control), all three retention metrics were significantly higher for the HLR-lex group, with the largest increase in any activity (+12.0%, p < 0.001). [→ Settles and & Meeder 2016](#settles-and-meeder-2016)

## Evidence

### Settles and & Meeder 2016

Burr Settles and Brendan Meeder. (2016). A Trainable Spaced Repetition Model for Language Learning. Proceedings of the 54th Annual Meeting of the Association for Computational Linguistics. https://github.com/duolingo/halflife-regression

`q3 · i?` · `causal · r2`

Controlled user experiment II: students randomly assigned to HLR-lex or HLR for two weeks, 3.3 million students. Table 4 reports +12.0% any activity, +1.7% lessons, +9.5% practice, all significant at p < 0.001. The article states "All three retention metrics were significantly higher for the HLR -lex group".

> "All three retention metrics were significantly higher for the HLR -lex group. The most substantial increase was for any activity, although recurring lessons and practice sessions also improved"

## Discussion


## Related Claims
- [HLR model weights identify systematically challenging linguistic concepts: positive weights for cognates and common words, negative for irregular forms and participles](hlr-weights-reveal-concept-difficulty.md) — related
- [Replacing Leitner with HLR in production slightly increased overall activity and lessons but significantly decreased practice-session retention](hlr-vs-leitner-experiment-practice-decrease.md) — related
