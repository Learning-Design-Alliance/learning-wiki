---
type: claim
title: "When given skill-mastery profiles, the reasoning-enabled versions of two LLMs reproduced human item difficulty better than their non-reasoning versions on a 15-item fraction test"
description: "When given skill-mastery profiles, the reasoning-enabled versions of two LLMs reproduced human item difficulty better than their non-reasoning versions on a 15-item fraction test"
id: thinking-mode-advantage-item-recovery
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
    rigour: 1
---

# When given skill-mastery profiles, the reasoning-enabled versions of two LLMs reproduced human item difficulty better than their non-reasoning versions on a 15-item fraction test

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` With skill profiles, the Thinking versions of Gemini 3.0 Flash and DeepSeek V3.2 had higher rank-order correlations with human item difficulty (0.90 versus 0.68, and 0.75 versus 0.45, with prevalence-weighted profiles) and lower error than their Non-Thinking versions. [→ Wenjie Zhou 2026](#wenjie-zhou-2026)

## Evidence

### Wenjie Zhou 2026

Wenjie Zhou, Yunting Liu, Renjiao Tang, & Mark Wilson (2026). Aligning LLM-Simulated and Human Examinees for Psychometric Calibration: A Cognitive Diagnostic Profiling Approach. Berkeley School of Education, University of California, Berkeley. https://doi.org/10.48550/arXiv.2607.26317

`q2 · i?` · `causal · r1`

Simulation study: eight LLM configurations each answered a 15-item middle-school fraction-subtraction test as 536 simulated examinees, under three prompts: no profile, a profile of mastered and unmastered skills drawn at random (uninformative), or a profile drawn in proportion to how common it was among the 536 human examinees (informative). The comparison covers two model pairs. With prevalence-weighted profiles, 1PL difficulty RMSE was 0.90 versus 2.12 for Gemini 3.0 Flash and 1.67 versus 1.99 for DeepSeek V3.2 (Thinking versus Non-Thinking). Without profiles there was no such advantage: correlations were near zero for both Gemini versions, and DeepSeek's Thinking version did worse (Spearman 0.08 versus 0.37). For DeepSeek the advantage did not carry over to the overall ability distribution under the informative prior. No significance test is reported. The evidence is one public test that may be in the models' training data, and each condition was generated only once.

> "Gemini 3.0 Flash (Thinking) did better than its Non-Thinking counterpart on both indices (the CTT pass-rate correlation was 0.80 versus 0.64 under C3, and the 1PL difficulty correlation was 0.76 versus 0.49 under C2)"

## Discussion


## Related Claims
- [Item difficulties estimated from LLM-simulated examinees were closer to human values when each simulated examinee was given a skill-mastery profile, on a 15-item fraction test](cdp-improves-item-difficulty-recovery.md) — related
- [Giving LLM-simulated examinees a stated profile of mastered and unmastered skills brought their ability distribution closer to that of 536 human examinees on a 15-item fraction test, though weaker models stayed far from it](cdp-improves-distribution-level-alignment.md) — related
- [LLM-simulated examinees given skill-mastery profiles produced more distinct answer patterns than those given none on a 15-item fraction test, but far fewer than human examinees](profile-conditioning-increases-response-diversity.md) — related
