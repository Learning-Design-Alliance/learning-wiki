---
type: claim
title: Among AI-exposed students, open collaboration predicted higher aggregate offloading, which was associated with lower Week 8 higher-order thinking (indirect estimate −0.34)
description: Among AI-exposed students, open collaboration predicted higher aggregate offloading, which was associated with lower Week 8 higher-order thinking (indirect estimate −0.34)
id: offloading-mediation-lower-independent-hot
status: review
generated:
  by: claude/unspecified
  at: 2026-12-24
evidence_strength: weak
newest_evidence: 2026
sources:
  - id: chen-x-2026
    title: Chen X 2026
    q: 2
    i: "?"
    kind: causal
    rigour: 2
  - id: li-2026
    resource: "https://doi.org/10.3390/computers15110827"
    title: "Li, S. (2026). Scaffold or Crutch? Immediate Benefits and an Unresolved Delayed Cost of LLM-Assisted Practice in Vocational Education. *Computers, 15*(11), 827. [https://doi.org/10.3390/computers15110827](https://doi.org/10.3390/computers15110827)"
    author: Li, S.
    q: 2
    i: 1
    n: 114 vocational students in the AI practice arm
    kind: associational
    rigour: 2
  - id: fan-chang-2026
    resource: "https://doi.org/10.3390/bs16091671"
    title: "Fan, M., & Chang, P. (2026). Telling Students to Evaluate Does Not Make It Happen: Task Stage, Offloading Tendency, and Error Detection in AI-Assisted Student Writing. *Behavioral Sciences, 16*(9), 1671. [https://doi.org/10.3390/bs16091671](https://doi.org/10.3390/bs16091671)"
    author: "Fan, M., & Chang, P."
    q: 3
    i: 2
    n: 158 undergraduates in the arm where AI drafted and students evaluated
    kind: associational
    rigour: 2
---

# Among AI-exposed students, open collaboration predicted higher aggregate offloading, which was associated with lower Week 8 higher-order thinking (indirect estimate −0.34)

> **Claim** · [All claims](index.md)
> **Evidence** · 3 studies · 2 associational `r2`, 1 causal `r2` · `q2`–`q3` · `i1`–`i2`
> **Currency** · newest study 2026 · 2 of 3 entries checked against their sources (automated) · not reviewed by a person
> **Design limits** · Chen X 2026: the intervention came bundled with another change; groups were assigned but students were analysed as independent (read from the study by two models, 2026-10-25)

## Subclaims
`q2 i?` Open collaboration predicted higher aggregate offloading (a = 0.77), and higher offloading was associated with lower Week 8 higher-order thinking (b = −0.45), with a bootstrap indirect estimate of −0.34. [→ Chen X 2026](#chen-x-2026)
`q2 i1` Among vocational students practising with an AI assistant, copying more of its output went with lower unaided scores three weeks later. [→ Li 2026](#li-2026)
`q3 i2` Handing judgement back to the AI went with lower unaided writing, but it did not mediate the effect of students' dependence on AI. [→ Fan & Chang 2026](#fan-chang-2026)

## Evidence

### Chen X 2026

Chen X (2026) Layer-sensitive cognitive offloading in generative AI-assisted writing: supported performance and independent no-AI outcomes. Front. Psychol. 17:1906199. https://doi.org/10.3389/fpsyg.2026.1906199

`q2 · i?` · `causal · r2`

Exploratory associative decomposition within the 112 AI-exposed students, adjusting for baseline writing, HOT pretest, prior AI experience, and writing self-efficacy; the indirect estimate was ab = −0.34, 95% bootstrap CI [−0.48, −0.21].

> "Open collaboration predicted higher aggregate oﬄoading after covariate adjustment,a = 0.77, SE = 0.06, p < 0.001, mediator-model R2 = 0.67. Higher oﬄoading was associated with lower Week 8 higher-order thinking, b =− 0.45, SE = 0.08, p < 0.001."

### Li 2026

Li, S. (2026). Scaffold or Crutch? Immediate Benefits and an Unresolved Delayed Cost of LLM-Assisted Practice in Vocational Education. *Computers, 15*(11), 827. [https://doi.org/10.3390/computers15110827](https://doi.org/10.3390/computers15110827)

`q2 · correlation within one arm of a class-randomised experiment` · `i1 · small association, r = -0.267` · `n=114 vocational students in the AI practice arm` · `associational · r2`

Vocational students practised data analysis with an AI assistant for three weeks and took a test without it three weeks later. The more of their worksheet steps copied the assistant's output, the lower their later unaided score (r = -0.267, p = 0.004). Mean scores fell from 67.21 in the third of students who copied least to 59.54 in the third who copied most. Copying was chosen by students and the copying index was not validated. The outcome was course knowledge, not higher-order thinking, and no form of AI use was compared with another.

> "Within the LLM arm, copy-adoption rate correlated negatively with delayed retention (r = −0.267, 95% CI [−0.430, −0.087], p = 0.004, n = 114"

### Fan & Chang 2026

Fan, M., & Chang, P. (2026). Telling Students to Evaluate Does Not Make It Happen: Task Stage, Offloading Tendency, and Error Detection in AI-Assisted Student Writing. *Behavioral Sciences, 16*(9), 1671. [https://doi.org/10.3390/bs16091671](https://doi.org/10.3390/bs16091671)

`q3 · randomised experiment` · `i2 · medium association, r = -0.31` · `n=158 undergraduates in the arm where AI drafted and students evaluated` · `associational · r2`

In one arm of a randomised writing study, students were told to evaluate and revise AI drafts, and their prompts were logged. The share of prompts that handed the judgement back to the AI went with lower scores on a later report written without AI (r = -0.31, p < 0.001). That share did not carry the effect of students' tendency to depend on AI: the indirect effect was -0.03 (95% CI -0.40 to 0.36), and offloading no longer predicted scores once the tendency was in the model (p = 0.863). The predictor was a student trait, not open against bounded AI use, and the outcome was report quality.

> "The indirect path was not distinguishable from zero (ab = −0.03, bootstrap 95% CI [−0.40, 0.36]) and the b path was not reliable once tendency was in the model (b = −0.42, p = 0.863)"

## Discussion

Two independent studies also find that students who hand more work to the AI score lower later without it. Neither supports reading this as a causal path. In both, students chose how much to offload, and in the one that tested mediation the logged offloading explained nothing beyond the students' prior tendency to depend on AI. The studies differ in what was offloaded and in the outcome (course knowledge, report quality, higher-order thinking).

## Learner Variables
- [Critical Thinking](../learner-variables/critical-thinking.md) — predictor: learners who differ on it differ in outcomes

## Related Claims

- [Reviews citing one randomised trial (Bastani et al. 2025) report that unrestricted GPT-4 access in high-school mathematics raised assisted practice performance but left students worse off after withdrawal](gpt4-access-harms-learning-after-withdrawal.md) — the general claim this finding bears on, with the studies behind it

- [Co-construction of shared understanding needed to be accompanied by students' personal construction and sense making for conceptual change to be stable over time](personal-construction-required-stable-conceptual-change.md) — the general claim this finding bears on, with the studies behind it
- [Bounded AI support outperformed open collaboration on all four Week 8 independent no-AI outcomes, though exact wild-cluster p values sat at the 0.050–0.063 boundary](bounded-beats-open-week8-independent-outcomes.md) — related
- [In a one-time survey, metacognitive self-regulation statistically accounts for a small part of the links between three ways of using AI and self-rated critical thinking and problem-solving](msr-mediation-ai-interaction-outcomes.md) — related
- [Open collaboration involved more prompts, greater text incorporation, less self-generated text, and deeper idea and reasoning offloading than bounded support](open-collaboration-process-intensity-profile.md) — related
- [Cognitive offloading tendency is negatively associated with critical thinking, technical problem-solving, and metacognitive self-regulation](cognitive-offloading-negative-higher-order-outcomes.md) — related
- [Open collaboration exceeded bounded support in offloading at all four layers, with the largest differences at the idea and reasoning layers](open-collaboration-deeper-layer-offloading.md) — related
- [Within the bounded condition, stronger coded reflective engagement predicted higher Week 8 independent higher-order thinking](reflective-engagement-predicts-independent-outcomes.md) — related
- [Greater answer offloading during learning is associated with lower subsequent unaided performance (exploratory)](answer-offloading-associated-lower-unaided-performance-exploratory.md) — the same direction of association in an online learning experiment
- [Persistence and performance costs concentrate among participants who used the AI to obtain direct solutions, while hint-users resemble controls](persistence-costs-concentrated-among-direct-solution-users.md) — people who asked AI for direct solutions did worse unaided than those who asked for hints
