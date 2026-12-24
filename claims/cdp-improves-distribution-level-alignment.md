---
type: claim
title: "Giving LLM-simulated examinees a stated profile of mastered and unmastered skills brought their ability distribution closer to that of 536 human examinees on a 15-item fraction test, though weaker models stayed far from it"
description: "Giving LLM-simulated examinees a stated profile of mastered and unmastered skills brought their ability distribution closer to that of 536 human examinees on a 15-item fraction test, though weaker models stayed far from it"
id: cdp-improves-distribution-level-alignment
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

# Giving LLM-simulated examinees a stated profile of mastered and unmastered skills brought their ability distribution closer to that of 536 human examinees on a 15-item fraction test, though weaker models stayed far from it

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Overlap between simulated and human ability distributions (1 = identical) was 0.32 to 0.53 with no profile, and rose for all eight LLM configurations when random skill profiles were added; drawing profiles by their prevalence in the human sample raised it further for seven of eight (0.52 to 0.83), but lowered it for DeepSeek V3.2 (Thinking), from 0.84 to 0.71. [→ Wenjie Zhou 2026](#wenjie-zhou-2026)

## Evidence

### Wenjie Zhou 2026

Wenjie Zhou, Yunting Liu, Renjiao Tang, & Mark Wilson (2026). Aligning LLM-Simulated and Human Examinees for Psychometric Calibration: A Cognitive Diagnostic Profiling Approach. Berkeley School of Education, University of California, Berkeley. https://doi.org/10.48550/arXiv.2607.26317

`q2 · i?` · `causal · r2`

Simulation study: eight LLM configurations each answered a 15-item middle-school fraction-subtraction test as 536 simulated examinees, under three prompts: no profile, a profile of mastered and unmastered skills drawn at random (uninformative), or a profile drawn in proportion to how common it was among the 536 human examinees (informative). The overlapping coefficient for Gemini 3.1 Pro (Thinking) was 0.52, 0.77 and 0.81 across the three conditions. The two Qwen models and Mistral Small 3.2 reached only 0.52 to 0.56 at best. DeepSeek V3.2 (Thinking) already scored above the human expectation within profiles (weighted bias +2.78 points of 15), which the authors give as the reason the prior made its overlap worse. No significance test is reported. The informative prior was estimated from the same 536 people used as the reference, so the authors call it an upper bound. The evidence is one public test that may be in the models' training data, and each condition was generated only once.

> "The informative condition (C3) improved alignment further for seven of the eight configurations. OVL was highest under C3 (for Gemini 3.1 Pro it rose from 0.52 at C1 to 0.77 at C2 and 0.81 at C3; for Gemini 3.0 Flash (Thinking), from 0.36 to 0.81 to 0.83)"

## Discussion


## Related Claims
- [LLM-simulated examinees given skill-mastery profiles produced more distinct answer patterns than those given none on a 15-item fraction test, but far fewer than human examinees](profile-conditioning-increases-response-diversity.md) — related
- [Item difficulties estimated from LLM-simulated examinees were closer to human values when each simulated examinee was given a skill-mastery profile, on a 15-item fraction test](cdp-improves-item-difficulty-recovery.md) — related
- [When given skill-mastery profiles, the reasoning-enabled versions of two LLMs reproduced human item difficulty better than their non-reasoning versions on a 15-item fraction test](thinking-mode-advantage-item-recovery.md) — related
