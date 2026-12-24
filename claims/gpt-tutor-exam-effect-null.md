---
type: claim
title: Guardrails in the GPT Tutor largely eliminate the negative exam effect, though no positive exam effect is observed
description: Guardrails in the GPT Tutor largely eliminate the negative exam effect, though no positive exam effect is observed
id: gpt-tutor-exam-effect-null
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-12
evidence_strength: moderate
newest_evidence: 2025
source_checked: 2026-12-05
sources:
  - id: bastani-hamsa-2025
    resource: "https://doi.org/10.1073/pnas.2422633122"
    title: "Bastani Hamsa, Bastani Osbert, Sungu Alp, Ge Haosen, Kabakcı Özge, Mariman Rei. (2025). Generative AI without guardrails can harm learning: Evidence from high school mathematics. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.2422633122"
    author: Bastani Hamsa, Bastani Osbert, Sungu Alp, Ge Haosen, Kabakcı Özge, Mariman Rei
    q: 3
    i: "?"
    kind: causal
    rigour: 3
---

# Guardrails in the GPT Tutor largely eliminate the negative exam effect, though no positive exam effect is observed

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r3` · `q3`
> **Currency** · newest study 2025 · checked against its sources 2026-12-05 (automated, 1 of 1 entry) · not reviewed by a person

## Subclaims
`q3 i?` GPT Tutor students' unassisted exam performance was statistically indistinguishable from control (point estimate −0.004), so the guardrails mitigated but did not reverse the harm into a benefit. [→ Bastani Hamsa 2025](#bastani-hamsa-2025)

## Evidence

### Bastani Hamsa 2025

Bastani Hamsa, Bastani Osbert, Sungu Alp, Ge Haosen, Kabakcı Özge, Mariman Rei. (2025). Generative AI without guardrails can harm learning: Evidence from high school mathematics. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.2422633122

`q3 · i?` · `causal · r3`

Intention-to-treat regression on unassisted exam performance; the GPT Tutor coefficient was −0.004 and not statistically significant. The article states "this negative effect is essentially eradicated in the GPT Tutor arm, though we still do not observe a positive effect."

> "Student performance in the GPT Tutor arm was statistically indistinguishable from that of the control arm, and the point estimate was smaller by an order of magnitude (−0.004)."

## Discussion

## Related Claims

- [Across the reviewed corpus, explanation-first and solution-withholding designs, graduated hints, and test- and rubric-grounded assessment are consistently associated with more positive reported outcomes than unconstrained chat interfaces](genai-design-patterns-outcome-valence.md) — the general claim this finding bears on, with the studies behind it

- [Open AI use gives as good or better supported work, while limits on the AI improve later unaided work in some studies and not in others](genai-supported-performance-independent-divergence.md) — the general claim this finding bears on, with the studies behind it

- [Persistence and performance costs concentrate among participants who used the AI to obtain direct solutions, while hint-users resemble controls](persistence-costs-concentrated-among-direct-solution-users.md) — the general claim this finding bears on, with the studies behind it

- [Across 133 studies, mostly in higher education and with ChatGPT, learners who use a language model score higher on knowledge and skill outcomes than those who do not (g = 0.75), with widely varying results](qualification-moderators-role-duration.md) — the general claim this finding bears on, with the studies behind it
- [A guardrailed GPT-4 tutor with teacher-designed hints improves assisted practice performance more than a standard GPT-4 interface](gpt-tutor-improves-practice-more-than-gpt-base.md) — related
- [Unfettered GPT-4 access during practice harms subsequent unassisted exam performance in high school mathematics](gpt-base-harms-unassisted-exam-performance.md) — related
- [Access to a standard GPT-4 chat tutor during practice substantially improves practice performance in high school mathematics](gpt-base-improves-assisted-practice-performance.md) — related
- [Reviews citing one randomised trial (Bastani et al. 2025) report that unrestricted GPT-4 access in high-school mathematics raised assisted practice performance but left students worse off after withdrawal](gpt4-access-harms-learning-after-withdrawal.md) — related
- [Students do not perceive the learning harm from copying GPT solutions and overestimate their exam performance](students-unaware-of-ai-learning-harm.md) — related
- [Among GPT-assisted students, proactive and critical engagement patterns are associated with higher exam scores while limited engagement shows little benefit relative to control](proactive-critical-ai-engagement-higher-exam-scores.md) — related
- [Chatbot access during mathematics practice improved practice performance but lowered subsequent unaided exam performance, and a hint-giving interface eliminated the penalty](chatbot-crutch-unaided-exam-penalty.md) — a broader claim this one bears on
- [In high-school mathematics, standard and guarded GPT access raised assisted practice scores by 13.7 and 36.1 percentage points over control, but neither arm showed an adjusted unaided exam advantage](gpt-practice-gains-not-unaided-exam-advantage.md) — a broader claim this one bears on
