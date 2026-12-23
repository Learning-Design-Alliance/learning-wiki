---
type: claim
title: "On the three lowest-scoring accounting scripts, all four AI models mostly gave higher marks than the human examiner, GPT-4o by 19.3 points on average"
description: "On the three lowest-scoring accounting scripts, all four AI models mostly gave higher marks than the human examiner, GPT-4o by 19.3 points on average"
id: ai-overscoring-low-quality-scripts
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
---

# On the three lowest-scoring accounting scripts, all four AI models mostly gave higher marks than the human examiner, GPT-4o by 19.3 points on average

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q3 i?` Across all AI models, deviations from human marks were higher for lower-quality scripts, and all models predominantly overscored low-quality scripts (Claude 3.5 by an average of 4.7 points, GPT-4o by 19.3 points). [→ Fianko 2026](#fianko-2026)

## Evidence

### Fianko 2026

Fianko, S. K., Addo, A., Agyemang, K., Gbadago, F. Y., Adjaye-Gyamfi, O., Quartey, O., Agropah, F., Larttey, R., Amoah, N., & Nooni, I. K. (2026). A comparative pilot study of the accuracy consistency and marking scheme responsiveness of AI chatbots and human evaluators in professional accounting assessment. Discover Education. https://doi.org/10.1007/s44217-026-01837-8

`q3 · i?` · `causal · r1`

Descriptive analysis of mean absolute deviation by script quality tier under guided conditions (Table 9), with MADs rising from 3.6–15.3 for high-quality scripts to 5.3–21.0 for low-quality scripts; only 3 scripts fell in the low-quality tier and the article says results should be interpreted with particular caution. The article reports "all models predominantly overscored low-quality scripts".

> "Notably, all models predominantly overscored low-quality scripts, with Claude 3.5 overscoring by an average of 4.7 points and GPT-4o by 19.3 points, a pattern with significant practical implications for identifying candidates at risk of failing."

## Discussion
Problems in the article itself, found on checking this page against it: The printed tables cannot all be right. Recomputing from the script scores in Table 5: MAD without marking schemes is 9.9 for Claude 3.5 and 11.0 for Perplexity (Table 14 prints 7.6 and 16.2), and with them 18.0 for GPT-4o (prints 14.7); Claude 3.5 overscores 16 of 27 guided scripts (Table 10 prints 41%); the "without-condition" mean differences in Table 4 for GPT-4 and Perplexity equal the guided ones; only two scripts are below 45 marks although Table 9 counts three. The direction of the main results (Claude 3.5 closer, GPT-4o further with a scheme) does hold in Table 5.

## Related Claims
- [GPT-4o, Perplexity, and Claude 3.5 awarded significantly higher marks than the human examiner under unguided conditions, while DeepSeek's difference was not confirmed by the Wilcoxon test](unguided-ai-overscoring-significant-three-models.md) — related
- [With marking schemes, Claude 3.5's reported overscoring fell from 62% to 41% of scripts, while GPT-4o's rose from 74% to 89%](ai-scoring-tendency-shifts-with-marking-schemes.md) — related
- [In one reviewed study, GPT-4 automated essay scoring showed score inflation, with AI–human rating discrepancies exceeding 1.5 standard deviations in 38% of graduate-level bibliographies](gpt4-essay-score-inflation.md) — a broader claim this one bears on
- [Claude 3.5 gave marks within 5 points of the human examiner on 59.3% of accounting scripts with a marking scheme, against 29.6% without one](claude-3-5-guided-marking-alignment.md) — related
- [GPT-4o's alignment with human examiner marks deteriorated significantly when structured marking schemes were provided](gpt-4o-counter-responsiveness-marking-schemes.md) — related
