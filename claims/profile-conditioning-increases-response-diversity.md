---
type: claim
title: "LLM-simulated examinees given skill-mastery profiles produced more distinct answer patterns than those given none on a 15-item fraction test, but far fewer than human examinees"
description: "LLM-simulated examinees given skill-mastery profiles produced more distinct answer patterns than those given none on a 15-item fraction test, but far fewer than human examinees"
id: profile-conditioning-increases-response-diversity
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

# LLM-simulated examinees given skill-mastery profiles produced more distinct answer patterns than those given none on a 15-item fraction test, but far fewer than human examinees

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` With no profile, 536 simulated examinees from Gemini 3.1 Pro (Thinking) gave only 5 distinct answer patterns (64.4% all correct); random skill profiles gave 133 and prevalence-weighted profiles 56, against 267 among 536 human examinees. [→ Wenjie Zhou 2026](#wenjie-zhou-2026)

## Evidence

### Wenjie Zhou 2026

Wenjie Zhou, Yunting Liu, Renjiao Tang, & Mark Wilson (2026). Aligning LLM-Simulated and Human Examinees for Psychometric Calibration: A Cognitive Diagnostic Profiling Approach. Berkeley School of Education, University of California, Berkeley. https://doi.org/10.48550/arXiv.2607.26317

`q2 · i?` · `causal · r2`

Simulation study: eight LLM configurations each answered a 15-item middle-school fraction-subtraction test as 536 simulated examinees, under three prompts: no profile, a profile of mastered and unmastered skills drawn at random (uninformative), or a profile drawn in proportion to how common it was among the 536 human examinees (informative). Distinct patterns rose from the no-profile condition to both profile conditions in all eight configurations, but by very different amounts: from 5 to 133 for Gemini 3.1 Pro (Thinking) and only from 38 to 45 for Qwen 3.5 27B with random profiles. For DeepSeek V3.2 (Non-Thinking) the count rose from 75 to 98 while the effective number of patterns fell from 37.7 to 24.4. The evidence is one public test that may be in the models' training data, and each condition was generated only once.

> "Without profiles, even the strongest configuration produced only 5 distinct response patterns, with 64.4% being the all-correct pattern; with profiles, the same configuration produced 133 patterns."

## Discussion


## Related Claims
- [Giving LLM-simulated examinees a stated profile of mastered and unmastered skills brought their ability distribution closer to that of 536 human examinees on a 15-item fraction test, though weaker models stayed far from it](cdp-improves-distribution-level-alignment.md) — related
- [Monolithic single-prompt LLM architectures hinder responsible educational deployment by collapsing distinct pedagogical functions](monolithic-llm-architectures-hinder-responsible-educational-design.md) — related
- [Item difficulties estimated from LLM-simulated examinees were closer to human values when each simulated examinee was given a skill-mastery profile, on a 15-item fraction test](cdp-improves-item-difficulty-recovery.md) — related
- [When given skill-mastery profiles, the reasoning-enabled versions of two LLMs reproduced human item difficulty better than their non-reasoning versions on a 15-item fraction test](thinking-mode-advantage-item-recovery.md) — related
