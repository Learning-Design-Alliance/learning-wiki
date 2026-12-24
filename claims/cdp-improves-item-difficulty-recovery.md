---
type: claim
title: "Item difficulties estimated from LLM-simulated examinees were closer to human values when each simulated examinee was given a skill-mastery profile, on a 15-item fraction test"
description: "Item difficulties estimated from LLM-simulated examinees were closer to human values when each simulated examinee was given a skill-mastery profile, on a 15-item fraction test"
id: cdp-improves-item-difficulty-recovery
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: wenjie-zhou-2026
    resource: "https://doi.org/10.48550/arXiv.2607.26317"
    title: "Wenjie Zhou, Yunting Liu, Renjiao Tang, & Mark Wilson (2026). Aligning LLM-Simulated and Human Examinees for Psychometric Calibration: A Cognitive Diagnostic Profiling Approach. Berkeley School of Education, University of California, Berkeley. https://doi.org/10.48550/arXiv.2607.26317"
    author: "Wenjie Zhou, Yunting Liu, Renjiao Tang, & Mark Wilson"
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Item difficulties estimated from LLM-simulated examinees were closer to human values when each simulated examinee was given a skill-mastery profile, on a 15-item fraction test

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` With profiles drawn by their prevalence in the human sample, the error (RMSE) of estimated 1PL item difficulty was lower than with no profile for all eight LLM configurations, but ranged from 0.73 for Gemini 3.1 Pro (Thinking) to 3.78 for Qwen 3.5 27B; rank-order correlations with human difficulty rose for seven of eight. [→ Wenjie Zhou 2026](#wenjie-zhou-2026)

## Evidence

### Wenjie Zhou 2026

Wenjie Zhou, Yunting Liu, Renjiao Tang, & Mark Wilson (2026). Aligning LLM-Simulated and Human Examinees for Psychometric Calibration: A Cognitive Diagnostic Profiling Approach. Berkeley School of Education, University of California, Berkeley. https://doi.org/10.48550/arXiv.2607.26317

`q2 · i?` · `causal · r2`

Simulation study: eight LLM configurations each answered a 15-item middle-school fraction-subtraction test as 536 simulated examinees, under three prompts: no profile, a profile of mastered and unmastered skills drawn at random (uninformative), or a profile drawn in proportion to how common it was among the 536 human examinees (informative). For Gemini 3.1 Pro (Thinking), 1PL difficulty RMSE was 3.96 with no profile, 1.40 with random profiles and 0.73 with the informative prior; its Spearman correlation with human difficulty went from 0.66 to 0.83 to 0.89. For Gemini 3.0 Flash (Thinking), RMSE went from 6.31 to 1.30 to 0.90 and Spearman from 0.24 to 0.86 to 0.90. The prior did not beat random profiles on error for every model: DeepSeek V3.2 (Thinking) rose from 1.07 to 1.67. No significance test is reported. The informative prior was estimated from the same 536 people used as the reference, so the authors call it an upper bound. The evidence is one public test that may be in the models' training data, and each condition was generated only once.

> "C3 improved absolute alignment further for most configurations, lowering the absolute bias and RMSE and raising the Spearman correlation on both indices (for Gemini 3.1 Pro, the RMSE for the CTT pass rate fell from 0.22 at C2 to 0.09 at C3, and the bias in the 1PL difficulty parameter moved from +1.16 to −0.20, with its RMSE falling from 1.40 to 0.73)."

## Discussion


## Related Claims
- [When given skill-mastery profiles, the reasoning-enabled versions of two LLMs reproduced human item difficulty better than their non-reasoning versions on a 15-item fraction test](thinking-mode-advantage-item-recovery.md) — related
- [LLM-generated difficulty ratings show only moderate rank alignment with empirical student performance on basic arithmetic items](llm-difficulty-moderate-rank-alignment-arithmetic.md) — related
- [Frontier-model choice affects LecturaAgents performance, with Gemini 3 Pro ranking first at 80.4% AAR](lecturaagents-frontier-model-evaluation-aar.md) — related
- [Models with similar rank correlations differ substantially in estimating difficulty magnitude (RMSE and MAE)](llm-difficulty-magnitude-error-varies-across-models.md) — related
- [Giving LLM-simulated examinees a stated profile of mastered and unmastered skills brought their ability distribution closer to that of 536 human examinees on a 15-item fraction test, though weaker models stayed far from it](cdp-improves-distribution-level-alignment.md) — related
- [LLM-simulated examinees given skill-mastery profiles produced more distinct answer patterns than those given none on a 15-item fraction test, but far fewer than human examinees](profile-conditioning-increases-response-diversity.md) — related
- [Chatbots' simulated survey answers correlated .5 to .73 with 19 adults' own answers, and more closely when the prompt included each person's interview](claude-highest-human-alignment-interview-prompts.md) — related
