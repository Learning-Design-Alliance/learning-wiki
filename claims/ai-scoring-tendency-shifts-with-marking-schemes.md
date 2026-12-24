---
type: claim
title: "With marking schemes, Claude 3.5's reported overscoring fell from 62% to 41% of scripts, while GPT-4o's rose from 74% to 89%"
description: "With marking schemes, Claude 3.5's reported overscoring fell from 62% to 41% of scripts, while GPT-4o's rose from 74% to 89%"
id: ai-scoring-tendency-shifts-with-marking-schemes
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: weak
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: fianko-2026
    resource: "https://doi.org/10.1007/s44217-026-01837-8"
    title: "Fianko, S. K., Addo, A., Agyemang, K., Gbadago, F. Y., Adjaye-Gyamfi, O., Quartey, O., Agropah, F., Larttey, R., Amoah, N., & Nooni, I. K. (2026). A comparative pilot study of the accuracy consistency and marking scheme responsiveness of AI chatbots and human evaluators in professional accounting assessment. Discover Education. https://doi.org/10.1007/s44217-026-01837-8"
    author: "Fianko, S. K., Addo, A., Agyemang, K., Gbadago, F. Y., Adjaye-Gyamfi, O., Quartey, O., Agropah, F., Larttey, R., Amoah, N., & Nooni, I. K."
    q: 3
    i: "?"
    kind: causal
    rigour: 1
  - id: fianko-2026-2
    resource: "https://doi.org/10.1007/s44217-026-01837-8"
    title: "Fianko, S. K., Addo, A., Agyemang, K., Gbadago, F. Y., Adjaye-Gyamfi, O., Quartey, O., Agropah, F., Larttey, R., Amoah, N., & Nooni, I. K. (2026). A comparative pilot study of the accuracy consistency and marking scheme responsiveness of AI chatbots and human evaluators in professional accounting assessment. Discover Education. https://doi.org/10.1007/s44217-026-01837-8"
    author: "Fianko, S. K., Addo, A., Agyemang, K., Gbadago, F. Y., Adjaye-Gyamfi, O., Quartey, O., Agropah, F., Larttey, R., Amoah, N., & Nooni, I. K."
    q: 3
    i: "?"
    kind: causal
    rigour: 2
---

# With marking schemes, Claude 3.5's reported overscoring fell from 62% to 41% of scripts, while GPT-4o's rose from 74% to 89%

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r1`–`r2` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q3 i?` Claude 3.5 overscored 62% and underscored 34% of scripts without marking schemes, against 41% and 52% with them. [→ Fianko 2026](#fianko-2026)
`q3 i?` GPT-4o showed a persistent overscoring tendency that intensified under guided conditions. [→ Fianko 2026 (2)](#fianko-2026-2)

## Evidence

### Fianko 2026

Fianko, S. K., Addo, A., Agyemang, K., Gbadago, F. Y., Adjaye-Gyamfi, O., Quartey, O., Agropah, F., Larttey, R., Amoah, N., & Nooni, I. K. (2026). A comparative pilot study of the accuracy consistency and marking scheme responsiveness of AI chatbots and human evaluators in professional accounting assessment. Discover Education. https://doi.org/10.1007/s44217-026-01837-8

`q3 · i?` · `causal · r1`

Descriptive analysis of overscoring, underscoring and exact-match distributions with and without marking schemes (Table 10), based on 27 scripts per condition. The article reports "a notable shift from predominantly overscoring without marking schemes to predominantly underscoring with marking schemes" for Claude 3.5. The script scores in Table 5 do not match this: there Claude 3.5 is above the examiner on 16 of 27 guided scripts.

> "Claude 3.5 exhibited a notable shift from predominantly overscoring without marking schemes to predominantly underscoring with marking schemes, suggesting that structured criteria prompt a more conservative assessment approach"

### Fianko 2026 (2)

Fianko, S. K., Addo, A., Agyemang, K., Gbadago, F. Y., Adjaye-Gyamfi, O., Quartey, O., Agropah, F., Larttey, R., Amoah, N., & Nooni, I. K. (2026). A comparative pilot study of the accuracy consistency and marking scheme responsiveness of AI chatbots and human evaluators in professional accounting assessment. Discover Education. https://doi.org/10.1007/s44217-026-01837-8

`q3 · i?` · `causal · r2`

Descriptive scoring-tendency analysis of the same 27 scripts under both conditions (Table 10). Guided-condition overscoring reached 89% of scripts with average magnitude 15.9, and the article reports "structured criteria may paradoxically amplify score inflation for this model".

> "GPT-4o demonstrated a persistent overscoring tendency that intensified under guided conditions, indicating that structured criteria may paradoxically amplify score inflation for this model."

## Discussion
Problems in the article itself, found on checking this page against it: The printed tables cannot all be right. Recomputing from the script scores in Table 5: MAD without marking schemes is 9.9 for Claude 3.5 and 11.0 for Perplexity (Table 14 prints 7.6 and 16.2), and with them 18.0 for GPT-4o (prints 14.7); Claude 3.5 overscores 16 of 27 guided scripts (Table 10 prints 41%); the "without-condition" mean differences in Table 4 for GPT-4 and Perplexity equal the guided ones; only two scripts are below 45 marks although Table 9 counts three. The direction of the main results (Claude 3.5 closer, GPT-4o further with a scheme) does hold in Table 5.

## Related Claims
- [On the three lowest-scoring accounting scripts, all four AI models mostly gave higher marks than the human examiner, GPT-4o by 19.3 points on average](ai-overscoring-low-quality-scripts.md) — related
- [Marking schemes reduced the spread of AI-human mark deviations for Claude 3.5 and Perplexity, with no significant change for GPT-4o or DeepSeek](marking-scheme-consistency-effects.md) — related
- [Claude 3.5 gave marks within 5 points of the human examiner on 59.3% of accounting scripts with a marking scheme, against 29.6% without one](claude-3-5-guided-marking-alignment.md) — related
- [GPT-4o's alignment with human examiner marks deteriorated significantly when structured marking schemes were provided](gpt-4o-counter-responsiveness-marking-schemes.md) — related
- [GPT-4o, Perplexity, and Claude 3.5 awarded significantly higher marks than the human examiner under unguided conditions, while DeepSeek's difference was not confirmed by the Wilcoxon test](unguided-ai-overscoring-significant-three-models.md) — related
