---
type: claim
title: "GPT-4o's alignment with human examiner marks deteriorated significantly when structured marking schemes were provided"
description: "GPT-4o's alignment with human examiner marks deteriorated significantly when structured marking schemes were provided"
id: gpt-4o-counter-responsiveness-marking-schemes
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: fianko-2026
    resource: "https://doi.org/10.1007/s44217-026-01837-8"
    title: "Fianko, S. K., Addo, A., Agyemang, K., Gbadago, F. Y., Adjaye-Gyamfi, O., Quartey, O., Agropah, F., Larttey, R., Amoah, N., & Nooni, I. K. (2026). A comparative pilot study of the accuracy consistency and marking scheme responsiveness of AI chatbots and human evaluators in professional accounting assessment. Discover Education. https://doi.org/10.1007/s44217-026-01837-8"
    author: "Fianko, S. K., Addo, A., Agyemang, K., Gbadago, F. Y., Adjaye-Gyamfi, O., Quartey, O., Agropah, F., Larttey, R., Amoah, N., & Nooni, I. K."
    q: 3
    i: 2
    kind: causal
    rigour: 2
  - id: fianko-2026-2
    resource: "https://doi.org/10.1007/s44217-026-01837-8"
    title: "Fianko, S. K., Addo, A., Agyemang, K., Gbadago, F. Y., Adjaye-Gyamfi, O., Quartey, O., Agropah, F., Larttey, R., Amoah, N., & Nooni, I. K. (2026). A comparative pilot study of the accuracy consistency and marking scheme responsiveness of AI chatbots and human evaluators in professional accounting assessment. Discover Education. https://doi.org/10.1007/s44217-026-01837-8"
    author: "Fianko, S. K., Addo, A., Agyemang, K., Gbadago, F. Y., Adjaye-Gyamfi, O., Quartey, O., Agropah, F., Larttey, R., Amoah, N., & Nooni, I. K."
    q: 3
    i: "?"
    kind: causal
    rigour: 1
---

# GPT-4o's alignment with human examiner marks deteriorated significantly when structured marking schemes were provided

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r1`–`r2` · `q3` · `i2` medium
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q3 i2` GPT-4o showed statistically significant counter-responsiveness, with alignment to human examiner marks deteriorating by 19.5% under guided conditions (d = 0.48, p = 0.019). [→ Fianko 2026](#fianko-2026)
`q3 i?` GPT-4o's major and extreme deviations increased from 25.9% to 59.2% of scripts under guided conditions. [→ Fianko 2026 (2)](#fianko-2026-2)

## Evidence

### Fianko 2026

Fianko, S. K., Addo, A., Agyemang, K., Gbadago, F. Y., Adjaye-Gyamfi, O., Quartey, O., Agropah, F., Larttey, R., Amoah, N., & Nooni, I. K. (2026). A comparative pilot study of the accuracy consistency and marking scheme responsiveness of AI chatbots and human evaluators in professional accounting assessment. Discover Education. https://doi.org/10.1007/s44217-026-01837-8

`q3 · i2` · `causal · r2`

Paired t-test analysis of 27 scripts per model comparing GPT-4o deviation from human marks with and without marking schemes; MSRI of -19.5%, t = 2.47, "d = 0.48, p = 0.019". The authors call this counterintuitive and discuss it as warranting further investigation.

> "GPT-4o demonstrated statistically significant counter-responsiveness, with alignment deteriorating by 19.5% under guided conditions (d = 0.48, p = 0.019)."

### Fianko 2026 (2)

Fianko, S. K., Addo, A., Agyemang, K., Gbadago, F. Y., Adjaye-Gyamfi, O., Quartey, O., Agropah, F., Larttey, R., Amoah, N., & Nooni, I. K. (2026). A comparative pilot study of the accuracy consistency and marking scheme responsiveness of AI chatbots and human evaluators in professional accounting assessment. Discover Education. https://doi.org/10.1007/s44217-026-01837-8

`q3 · i?` · `causal · r1`

Descriptive distribution analysis of absolute AI-human deviations across all 27 scripts (Table 6), presented as a preliminary observation before formal chi-square tests. Guided conditions saw "major and extreme deviations increasing from 25.9% to 59.2%".

> "GPT-4o’s performance deteriorated under guided con- ditions, with major and extreme deviations increasing from 25.9% to 59.2%."

## Discussion
Problems in the article itself, found on checking this page against it: The printed tables cannot all be right. Recomputing from the script scores in Table 5: MAD without marking schemes is 9.9 for Claude 3.5 and 11.0 for Perplexity (Table 14 prints 7.6 and 16.2), and with them 18.0 for GPT-4o (prints 14.7); Claude 3.5 overscores 16 of 27 guided scripts (Table 10 prints 41%); the "without-condition" mean differences in Table 4 for GPT-4 and Perplexity equal the guided ones; only two scripts are below 45 marks although Table 9 counts three. The direction of the main results (Claude 3.5 closer, GPT-4o further with a scheme) does hold in Table 5.

## Related Claims
- [With marking schemes, Claude 3.5's reported overscoring fell from 62% to 41% of scripts, while GPT-4o's rose from 74% to 89%](ai-scoring-tendency-shifts-with-marking-schemes.md) — related
- [Claude 3.5 gave marks within 5 points of the human examiner on 59.3% of accounting scripts with a marking scheme, against 29.6% without one](claude-3-5-guided-marking-alignment.md) — related
- [Marking schemes reduced the spread of AI-human mark deviations for Claude 3.5 and Perplexity, with no significant change for GPT-4o or DeepSeek](marking-scheme-consistency-effects.md) — related
- [GPT-4o, Perplexity, and Claude 3.5 awarded significantly higher marks than the human examiner under unguided conditions, while DeepSeek's difference was not confirmed by the Wilcoxon test](unguided-ai-overscoring-significant-three-models.md) — related
- [On the three lowest-scoring accounting scripts, all four AI models mostly gave higher marks than the human examiner, GPT-4o by 19.3 points on average](ai-overscoring-low-quality-scripts.md) — related
- [Blind LLM grading of undergraduate physics solutions is substantially more lenient than human grading, driven by mathematical hallucinations](llm-blind-grading-lenient-hallucinations.md) — related
- [When six earlier LLMs graded university physics solutions with a mark scheme, most over-marked weak answers, and only ChatGPT-o3 scaled its marks closely with human marks](pb1-ai-grading-over-marking-o3-alignment.md) — related
- [Blind AI essay marking is harsher and more variable than human marking, and adding a marking scheme does not improve rank-order agreement](llm-essay-marking-harsh-low-rank-agreement.md) — related
