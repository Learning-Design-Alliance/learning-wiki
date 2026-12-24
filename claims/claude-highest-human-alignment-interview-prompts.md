---
type: claim
title: "Chatbots' simulated survey answers correlated .5 to .73 with 19 adults' own answers, and more closely when the prompt included each person's interview"
description: "Chatbots' simulated survey answers correlated .5 to .73 with 19 adults' own answers, and more closely when the prompt included each person's interview"
id: claude-highest-human-alignment-interview-prompts
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-08
evidence_strength: moderate
newest_evidence: 2026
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

# Chatbots' simulated survey answers correlated .5 to .73 with 19 adults' own answers, and more closely when the prompt included each person's interview

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r1` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Average correlations between simulated and human answers ranged from .5 to .73; they were higher with prompts holding the person's interview than with prompts holding only background or demographic details, and highest for Claude and lowest for Gemini. [→ Zhang 2026](#zhang-2026)
`q2 i?` Claude's answers had lower item-level error (RMSE) than GPT's and Gemini's. On the questionnaire's overall motivation index, added personal information improved agreement for Claude only. [→ Zhang 2026 (2)](#zhang-2026-2)

## Evidence

### Zhang 2026

Zhang, J., Liang, X., Deng, A., Bonge, N., Tan, L., Zhang, L., & Zarrett, N. (2026). Leveraging Interview-Informed LLMs to Model Survey Responses: Comparative Insights from AI-Generated and Human Data. Journal of Educational Data Mining, 18(1). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/973

`q2 · i?` · `causal · r1`

GPT-4.1, Gemini 2.0 Flash and Claude 3.7 Sonnet each answered a 15-item exercise motivation questionnaire (BREQ) as each of 19 after-school programme staff, under four prompts and two temperature settings, and the answers were compared with the staff's own (Figure 5). Demographic details raised the correlation only slightly over a prompt with no personal information. The differences between prompts and chatbots are descriptive: there was one run per condition and no significance test of agreement with people.

> "claude shows the highest correlations with humans for all four prompts, followed by gpt. In contrast, gemini has the lowest correlations with humans across conditions."

### Zhang 2026 (2)

Zhang, J., Liang, X., Deng, A., Bonge, N., Tan, L., Zhang, L., & Zarrett, N. (2026). Leveraging Interview-Informed LLMs to Model Survey Responses: Comparative Insights from AI-Generated and Human Data. Journal of Educational Data Mining, 18(1). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/973

`q2 · i?` · `causal · r1`

Error between simulated and human answers in the same 19 people, by item (Figure 6) and on the relative autonomy index, the questionnaire's weighted total (Figure 8). The authors conclude that the chatbots mimic single items but have difficulty reproducing the structure of the whole test. The comparison is descriptive.

> "Overall, claude shows lower RMSEs than gemini and gpt, suggesting that claude has the highest alignment with human respondents."

## Discussion


## Related Claims
- [Human-LLM agreement remains low across constructs (κ = 0.000 to 0.419), with self-efficacy showing the best alignment and Prior KSAs none](human-llm-agreement-low-construct-varying.md) — related
- [Chatbots simulating 19 adults' survey answers matched which items were rated high or low but gave more extreme and much less varied answers than the people did](llm-survey-responses-extreme-low-variability.md) — related
- [Agreement with human coding of student essays depended on the language model: Claude Sonnet 4 had the lowest error and bias, and GPT 4.1 Mini did worst on every measure](llm-choice-affects-human-ai-coding-correspondence.md) — related
- [Automated judging aligns strongly with three domain experts (r = 0.82 for role fidelity) but exhibits a conservative bias, scoring ethical deviation 0.08 points lower than humans](automated-judge-human-alignment-conservative-bias.md) — related
- [GPT-4o's rubric-guided grading of team communication disagreed with instructors at near-chance levels (55% RMSE), while GPT-5.2 improved but remained insufficiently aligned (35%)](llm-communication-grading-insufficient-alignment-ttx.md) — related
- [Confidence-aware selective test-time scoring achieves the best average agreement with expert rubric scoring across six NGSS drawing items](ca-selective-best-average-agreement-drawings.md) — related
- [A Gemini-based creativity autorater scores real students' complex multimedia creativity tasks on par with human experts (item Kappa 0.66; total-score Pearson r = 0.88)](gemini-autorater-creativity-real-students.md) — related
- [LLM-annotated EPITOME scores show the Non-Empathetic chatbot expresses significantly lower empathy on all three dimensions, while Standard and Empathetic chatbots are not significantly different](llm-epitome-scores-differentiate-nonempathetic.md) — related
- [The author reports that prompt phrasing and the specific foundational model had secondary impact on final material quality compared with the structure of the workflow itself.](workflow-architecture-outweighs-prompt-phrasing.md) — related
- [Teachers judged LLM-simulated student ideas realistic and most useful when the ideas sparked sensemaking about student thinking and suggested scaffolds](teachers-perceive-llm-ideas-realistic-sensemaking-useful.md) — related
- [Word count correlates with suggested final grade, with the ordering Gemini Pro > humans > ChatGPT > Gemini among statistically significant correlations (human Spearman's rho = 0.603)](wordcount-grade-correlation-llm-human.md) — related
- [Item difficulties estimated from LLM-simulated examinees were closer to human values when each simulated examinee was given a skill-mastery profile, on a 15-item fraction test](cdp-improves-item-difficulty-recovery.md) — related
- [Giving LLMs a mark scheme brought their grades closer to human grades on 90 AI-written physics solutions, most of all for GPT-4](mark-scheme-improves-llm-grading.md) — related
- [LLM marking agrees with human markers on only about half of graded Physics answers, and assigns higher, less variable normalized scores than humans](llm-marking-concordance-with-humans-about-half.md) — related
