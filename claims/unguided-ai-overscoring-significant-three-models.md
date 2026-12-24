---
type: claim
title: "GPT-4o, Perplexity, and Claude 3.5 awarded significantly higher marks than the human examiner under unguided conditions, while DeepSeek's difference was not confirmed by the Wilcoxon test"
description: "GPT-4o, Perplexity, and Claude 3.5 awarded significantly higher marks than the human examiner under unguided conditions, while DeepSeek's difference was not confirmed by the Wilcoxon test"
id: unguided-ai-overscoring-significant-three-models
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
    i: "?"
    kind: causal
    rigour: 1
---

# GPT-4o, Perplexity, and Claude 3.5 awarded significantly higher marks than the human examiner under unguided conditions, while DeepSeek's difference was not confirmed by the Wilcoxon test

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q3 i?` Under unguided conditions, GPT-4o, Perplexity, and Claude showed statistically significant positive score differences versus the human examiner; DeepSeek's paired t-test significance (p = 0.038) was not confirmed by the two-sided Wilcoxon test (p = 0.062). [→ Fianko 2026](#fianko-2026)

## Evidence

### Fianko 2026

Fianko, S. K., Addo, A., Agyemang, K., Gbadago, F. Y., Adjaye-Gyamfi, O., Quartey, O., Agropah, F., Larttey, R., Amoah, N., & Nooni, I. K. (2026). A comparative pilot study of the accuracy consistency and marking scheme responsiveness of AI chatbots and human evaluators in professional accounting assessment. Discover Education. https://doi.org/10.1007/s44217-026-01837-8

`q3 · i?` · `causal · r1`

Non-parametric robustness check (Wilcoxon signed-rank) on 27 paired AI-minus-human differences per model under unguided conditions, reported alongside paired t-tests. The article reports "statisti- cally significant positive differences" for GPT-4, Perplexity, and Claude; DeepSeek's Wilcoxon p was 0.062, so its significance rests on the parametric test only. The Table 4 mean differences for GPT-4 (17.84) and Perplexity (9.04) match the guided rather than the unguided scores in Table 5, so the condition may be mislabelled.

> "As shown in Table 4, the Wilcoxon results confirmed statisti- cally significant positive differences for GPT-4, Perplexity, and Claude, indicating that these models awarded significantly higher marks than the human examiner on aver- age."

## Discussion
Problems in the article itself, found on checking this page against it: The printed tables cannot all be right. Recomputing from the script scores in Table 5: MAD without marking schemes is 9.9 for Claude 3.5 and 11.0 for Perplexity (Table 14 prints 7.6 and 16.2), and with them 18.0 for GPT-4o (prints 14.7); Claude 3.5 overscores 16 of 27 guided scripts (Table 10 prints 41%); the "without-condition" mean differences in Table 4 for GPT-4 and Perplexity equal the guided ones; only two scripts are below 45 marks although Table 9 counts three. The direction of the main results (Claude 3.5 closer, GPT-4o further with a scheme) does hold in Table 5.

## Related Claims

- [Eighteen LLMs differed in how strictly they graded programming submissions, and all gave lower average grades than the teachers](llms-differ-liberal-restrictive-balanced-grading-styles.md) — the general claim this finding bears on, with the studies behind it
- [On the three lowest-scoring accounting scripts, all four AI models mostly gave higher marks than the human examiner, GPT-4o by 19.3 points on average](ai-overscoring-low-quality-scripts.md) — related
- [Claude 3.5 gave marks within 5 points of the human examiner on 59.3% of accounting scripts with a marking scheme, against 29.6% without one](claude-3-5-guided-marking-alignment.md) — related
- [GPT-4o's alignment with human examiner marks deteriorated significantly when structured marking schemes were provided](gpt-4o-counter-responsiveness-marking-schemes.md) — related
- [Marking schemes reduced the spread of AI-human mark deviations for Claude 3.5 and Perplexity, with no significant change for GPT-4o or DeepSeek](marking-scheme-consistency-effects.md) — related
- [With marking schemes, Claude 3.5's reported overscoring fell from 62% to 41% of scripts, while GPT-4o's rose from 74% to 89%](ai-scoring-tendency-shifts-with-marking-schemes.md) — related
- [Blind LLM grading of undergraduate physics solutions is substantially more lenient than human grading, driven by mathematical hallucinations](llm-blind-grading-lenient-hallucinations.md) — related
