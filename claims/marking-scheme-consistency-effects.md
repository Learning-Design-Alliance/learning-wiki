---
type: claim
title: "Marking schemes reduced the spread of AI-human mark deviations for Claude 3.5 and Perplexity, with no significant change for GPT-4o or DeepSeek"
description: "Marking schemes reduced the spread of AI-human mark deviations for Claude 3.5 and Perplexity, with no significant change for GPT-4o or DeepSeek"
id: marking-scheme-consistency-effects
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
    rigour: 2
---

# Marking schemes reduced the spread of AI-human mark deviations for Claude 3.5 and Perplexity, with no significant change for GPT-4o or DeepSeek

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q3 i?` Claude 3.5's standard deviation of deviations decreased from 8.4 to 3.9 points with marking schemes (a 53.6% improvement), and Perplexity's from 11.2 to 9.1; the small increases for GPT-4o (9.7 to 10.4) and DeepSeek (12.6 to 13.1) were not significant. [→ Fianko 2026](#fianko-2026)

## Evidence

### Fianko 2026

Fianko, S. K., Addo, A., Agyemang, K., Gbadago, F. Y., Adjaye-Gyamfi, O., Quartey, O., Agropah, F., Larttey, R., Amoah, N., & Nooni, I. K. (2026). A comparative pilot study of the accuracy consistency and marking scheme responsiveness of AI chatbots and human evaluators in professional accounting assessment. Discover Education. https://doi.org/10.1007/s44217-026-01837-8

`q3 · i?` · `causal · r2`

Consistency analysis of the spread of AI-human deviations over 27 scripts (each scored as the mean of three runs) under both conditions (Table 11), reporting SD of deviations per model and condition. "the standard deviation of deviations decreasing from 8.4 to 3.9 points" for Claude 3.5; F-statistics (NMS vs. WMS) of 4.64* and 1.52* were reported for Claude and Perplexity respectively.

> "Claude 3.5 showed the most substantial improvement in consistency with marking schemes, with the standard deviation of deviations decreasing from 8.4 to 3.9 points, representing a 53.6% improvement. Perplexity also improved, while GPT-4o and DeepSeek showed slightly decreased consistency."

## Discussion
Problems in the article itself, found on checking this page against it: The printed tables cannot all be right. Recomputing from the script scores in Table 5: MAD without marking schemes is 9.9 for Claude 3.5 and 11.0 for Perplexity (Table 14 prints 7.6 and 16.2), and with them 18.0 for GPT-4o (prints 14.7); Claude 3.5 overscores 16 of 27 guided scripts (Table 10 prints 41%); the "without-condition" mean differences in Table 4 for GPT-4 and Perplexity equal the guided ones; only two scripts are below 45 marks although Table 9 counts three. The direction of the main results (Claude 3.5 closer, GPT-4o further with a scheme) does hold in Table 5.

## Related Claims
- [With marking schemes, Claude 3.5's reported overscoring fell from 62% to 41% of scripts, while GPT-4o's rose from 74% to 89%](ai-scoring-tendency-shifts-with-marking-schemes.md) — related
- [Claude 3.5 gave marks within 5 points of the human examiner on 59.3% of accounting scripts with a marking scheme, against 29.6% without one](claude-3-5-guided-marking-alignment.md) — related
- [GPT-4o's alignment with human examiner marks deteriorated significantly when structured marking schemes were provided](gpt-4o-counter-responsiveness-marking-schemes.md) — related
- [GPT-4o, Perplexity, and Claude 3.5 awarded significantly higher marks than the human examiner under unguided conditions, while DeepSeek's difference was not confirmed by the Wilcoxon test](unguided-ai-overscoring-significant-three-models.md) — related
