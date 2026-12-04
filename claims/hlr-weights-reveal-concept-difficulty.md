---
type: claim
title: "HLR model weights identify systematically challenging linguistic concepts: positive weights for cognates and common words, negative for irregular forms and participles"
description: "HLR model weights identify systematically challenging linguistic concepts: positive weights for cognates and common words, negative for irregular forms and participles"
id: hlr-weights-reveal-concept-difficulty
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-04
evidence_strength: weak
newest_evidence: 2016
recheck_by: 2019
sources:
  - id: settles-and-meeder-2016
    resource: "https://github.com/duolingo/halflife-regression"
    title: "Burr Settles and Brendan Meeder. (2016). A Trainable Spaced Repetition Model for Language Learning. Proceedings of the 54th Annual Meeting of the Association for Computational Linguistics. https://github.com/duolingo/halflife-regression"
    author: Burr Settles and Brendan Meeder
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# HLR model weights identify systematically challenging linguistic concepts: positive weights for cognates and common words, negative for irregular forms and participles

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2016 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2019**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Trained HLR lexeme tag weights associate positive weights with cognates and common, short, morphologically simple words, and negative weights with irregular forms, rare words, and constructs like past/present participles and imperfective aspect. [→ Settles and & Meeder 2016](#settles-and-meeder-2016)

## Evidence

### Settles and & Meeder 2016

Burr Settles and Brendan Meeder. (2016). A Trainable Spaced Repetition Model for Language Learning. Proceedings of the 54th Annual Meeting of the Association for Computational Linguistics. https://github.com/duolingo/halflife-regression

`q2 · i?` · `causal · r2`

Model weight analysis (§4.2, Table 3) of HLR lexeme tag weights for English, Spanish, French, and German. The article reports "Negative weights are associated with irregular forms, rare words, and grammatical constructs" while positive weights attach to cognates and common, short, morphologically simple words.

> "Negative weights are associated with irregular forms, rare words, and grammatical constructs like past or present participles and imperfective aspect."

## Discussion


## Related Claims
- [Dropping lexeme tag features (HLR-lex) significantly increased all three daily retention metrics in a 3.3-million-student experiment](hlr-lex-retention-increase-experiment.md) — related
- [Half-life regression reduces mean absolute error of recall prediction by at least 45% compared to the Leitner algorithm on Duolingo log data](hlr-reduces-mae-45-percent-vs-leitner.md) — related
- [The half-life term in the HLR loss function is critical: removing it more than doubles prediction error](hlr-half-life-loss-term-critical.md) — related
