---
type: claim
title: AI hallucination scores did not differ between ChatGPT-4o and DeepSeek-R1, and both LLMs exhibited NRP algorithm deviations
description: AI hallucination scores did not differ between ChatGPT-4o and DeepSeek-R1, and both LLMs exhibited NRP algorithm deviations
id: llm-hallucination-no-difference-both-deviate
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: xu-c-2026
    resource: "https://doi.org/10.1186/s13049-026-01632-2"
    title: "Xu C, Zhou M, Wang D, Zhang Q, Liu J-Q, Fung G, Wong M, Xue Y, Schmölzer GM, Cheung P-Y. (2026). Feasibility and challenges of large language model (LLM)-generated neonatal resuscitation simulations: a multicenter exploratory study. Scandinavian Journal of Trauma, Resuscitation and Emergency Medicine. https://doi.org/10.1186/s13049-026-01632-2"
    author: Xu C, Zhou M, Wang D, Zhang Q, Liu J-Q, Fung G, Wong M, Xue Y, Schmölzer GM, Cheung P-Y.
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# AI hallucination scores did not differ between ChatGPT-4o and DeepSeek-R1, and both LLMs exhibited NRP algorithm deviations

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` AI hallucination scores did not differ between ChatGPT-4o and DeepSeek-R1 (P = 0.192), and instructors documented algorithm violations in both models' outputs. [→ Xu C 2026](#xu-c-2026)

## Evidence

### Xu C 2026

Xu C, Zhou M, Wang D, Zhang Q, Liu J-Q, Fung G, Wong M, Xue Y, Schmölzer GM, Cheung P-Y. (2026). Feasibility and challenges of large language model (LLM)-generated neonatal resuscitation simulations: a multicenter exploratory study. Scandinavian Journal of Trauma, Resuscitation and Emergency Medicine. https://doi.org/10.1186/s13049-026-01632-2

`q2 · i?` · `design · r2`

Mann-Whitney U comparison of hallucination ratings in the blinded evaluation (median 2.0 for ChatGPT vs. 3.0 for DeepSeek, P = 0.192). Qualitative comments documented ChatGPT's "minor technical contradictions (defibrillator-NRP® algorithm conflicts and unverified references)" and DeepSeek's inaccuracies such as CPAP misuse for apnea.

> "There was no significant difference in AI hallucina- tion scores between ChatGPT and DeepSeek (Table 2)."

## Discussion


## Related Claims
- [ChatGPT-4o-generated neonatal resuscitation simulation scenarios received overall evaluation scores comparable to NRP scenarios as rated by blinded instructors](chatgpt-scenarios-comparable-to-nrp-overall.md) — related
- [LLM error profiles differ by model: GPT-4o shows frequent hallucination, Gemini 2.5 Flash systematic visual-interpretation errors, Gemini 2.5 Pro balanced but reasoning-limited performance](model-specific-llm-error-profiles-csat.md) — related
- [DeepSeek-R1 scenarios scored lower than NRP scenarios in overall evaluation (r = 0.28)](deepseek-lower-overall-than-nrp.md) — related
- [General-purpose LLMs show accuracy and reliability limits, including hallucinations and task-specific accuracy below perfect, making them risky as expert advice sources](llm-accuracy-hallucination-coaching-risk.md) — a broader claim this one bears on
- [ChatGPT-generated scenarios scored significantly higher than NRP scenarios on debriefing design (r = 0.25)](chatgpt-superior-debriefing-design.md) — related
- [DeepSeek-R1 scenarios scored lower than NRP scenarios on information provision, problem-solving efficacy, and scenario fidelity](deepseek-lower-information-problem-solving-fidelity.md) — related
- [GPT-4o and GPT-5.2 achieve higher accuracy and more fully correct answers on university IVDA multiple-choice questions than the smaller Mistral-7B and DeepSeek-R1 models](gpt-models-outperform-smaller-llms-on-ivda-mcqs.md) — related
- [RETAIN scenarios scored lower than NRP scenarios in overall evaluation (r = 0.43)](retain-lower-overall-than-nrp.md) — related
- [Students perceive LLM chatbots as useful for learning but requiring critical use, reporting hallucinations, overconfidence, and dependency risks](students-view-llms-useful-but-requiring-critical-use.md) — related
