---
type: claim
title: "Chatbots simulating 19 adults' survey answers matched which items were rated high or low but gave more extreme and much less varied answers than the people did"
description: "Chatbots simulating 19 adults' survey answers matched which items were rated high or low but gave more extreme and much less varied answers than the people did"
id: llm-survey-responses-extreme-low-variability
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-08
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: zhang-2026
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/973"
    title: "Zhang, J., Liang, X., Deng, A., Bonge, N., Tan, L., Zhang, L., & Zarrett, N. (2026). Leveraging Interview-Informed LLMs to Model Survey Responses: Comparative Insights from AI-Generated and Human Data. Journal of Educational Data Mining, 18(1). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/973"
    author: "Zhang, J., Liang, X., Deng, A., Bonge, N., Tan, L., Zhang, L., & Zarrett, N."
    q: 2
    i: "?"
    kind: causal
    rigour: 1
  - id: zhang-2026-2
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/973"
    title: "Zhang, J., Liang, X., Deng, A., Bonge, N., Tan, L., Zhang, L., & Zarrett, N. (2026). Leveraging Interview-Informed LLMs to Model Survey Responses: Comparative Insights from AI-Generated and Human Data. Journal of Educational Data Mining, 18(1). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/973"
    author: "Zhang, J., Liang, X., Deng, A., Bonge, N., Tan, L., Zhang, L., & Zarrett, N."
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# Chatbots simulating 19 adults' survey answers matched which items were rated high or low but gave more extreme and much less varied answers than the people did

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r1` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Across conditions, three chatbots reproduced which items people rated low or high but exaggerated both, with lower means for low-rated items and higher means for high-rated items. Error was relatively high on three items with negative emotional wording (ashamed, failure, restless). [→ Zhang 2026](#zhang-2026)
`q2 i?` Simulated answers varied much less from person to person than the human answers in every condition, including when the prompt held each person's interview. [→ Zhang 2026 (2)](#zhang-2026-2)

## Evidence

### Zhang 2026

Zhang, J., Liang, X., Deng, A., Bonge, N., Tan, L., Zhang, L., & Zarrett, N. (2026). Leveraging Interview-Informed LLMs to Model Survey Responses: Comparative Insights from AI-Generated and Human Data. Journal of Educational Data Mining, 18(1). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/973

`q2 · i?` · `causal · r1`

GPT-4.1, Gemini 2.0 Flash and Claude 3.7 Sonnet answered a 15-item exercise motivation questionnaire (BREQ) as each of 19 after-school programme staff, across 24 conditions (3 chatbots × 4 prompts × 2 temperatures), and item means were compared with the staff's own answers (Figure 3). The comparison is descriptive, with one run per condition and no significance test. The link to negative wording was noticed after the fact in three items.

> "Across all conditions, LLMs tended to generate more extreme responses than humans; that is, for items with lower human ratings (e.g., items 1–7), LLM mean scores were even lower, and for items with higher human ratings (e.g., items 8–15), LLM mean scores were even higher."

### Zhang 2026 (2)

Zhang, J., Liang, X., Deng, A., Bonge, N., Tan, L., Zhang, L., & Zarrett, N. (2026). Leveraging Interview-Informed LLMs to Model Survey Responses: Comparative Insights from AI-Generated and Human Data. Journal of Educational Data Mining, 18(1). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/973

`q2 · i?` · `causal · r1`

Item-level variances in the same simulation (Figure 4). A prompt with no personal details was identical for every person, so its near-zero variance is expected; variance rose with more personal information and at the higher temperature but stayed well below the human level. The authors urge caution because of the small sample.

> "variances of LLM-generated responses were much lower than human responses under all conditions, indicating that LLM-generated responses were less diverse than human responses."

## Discussion


## Related Claims
- [Chatbots' simulated survey answers correlated .5 to .73 with 19 adults' own answers, and more closely when the prompt included each person's interview](claude-highest-human-alignment-interview-prompts.md) — related
- [LLMs use fewer extreme grades than human examiners, with grade-dependent opposing biases compressing grades toward the middle](llm-central-tendency-grade-compression.md) — related
- [Human-shadow prompting generates broad psychometric variance while AI-assistant responses are uniform](human-shadow-prompting-generates-psychometric-variance.md) — a narrower finding that bears on this claim
- [Demographic and psychometric response prompting produces higher-variance, heavier-tailed originality distributions than a no-context baseline, though still less variable than humans](response-prompting-styles-increase-variance.md) — related
- [ChatGPT's item difficulty and answer-option distributions are overrepresented at the extremes compared to students](chatgpt-tug-k-extreme-item-difficulty-distribution.md) — related
- [ChatGPT's TUG-K score distribution is much narrower than students' (interquartile range 2 vs 10)](chatgpt-tug-k-narrow-score-distribution.md) — related
