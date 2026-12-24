---
type: claim
title: GenAI chatbot support increased executive help-seeking but reduced metacognitive engagement compared to human expert support
description: GenAI chatbot support increased executive help-seeking but reduced metacognitive engagement compared to human expert support
id: genai-chatbot-increased-executive-help-seeking-reduced-metacognition
status: review
generated:
  by: claude/unspecified
  at: 2026-12-24
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: li-2025
    resource: "https://arxiv.org/abs/2507.07362"
    title: "Li, X., Li, T., Yan, L., Li, Y., Zhao, L., Raković, M., Molenaar, I., Gašević, D., & Fan, Y. (2025). FLoRA: An Advanced AI-Powered Engine to Facilitate Hybrid Human-AI Regulated Learning. https://arxiv.org/abs/2507.07362"
    author: "Li, X., Li, T., Yan, L., Li, Y., Zhao, L., Raković, M., Molenaar, I., Gašević, D., & Fan, Y."
    q: 3
    i: "?"
    kind: causal
    rigour: "?"
  - id: shao-et-al-2026
    resource: "https://doi.org/10.3390/bs16071247"
    title: "Shao, X., Liu, F., Wu, J., & Sanmugam, M. (2026). AI Versus Human Feedback in Gamified Color Education: A Four-Arm Cluster Randomized Controlled Trial. *Behavioral Sciences, 16*(7), 1247. [https://doi.org/10.3390/bs16071247](https://doi.org/10.3390/bs16071247)"
    author: "Shao, X., Liu, F., Wu, J., & Sanmugam, M."
    q: 3
    i: 0
    n: 273 undergraduates in the two feedback arms (540 in the trial)
    kind: causal
    rigour: 2
---

# GenAI chatbot support increased executive help-seeking but reduced metacognitive engagement compared to human expert support

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 2 causal `r2` · `q3` · `i0` negligible · n=273 undergraduates in the two feedback arms (540 in the trial)
> **Currency** · newest study 2026 · 1 of 2 entries checked against their sources (automated) · not reviewed by a person

## Subclaims
`q3 i?` Learners who engaged more with GenAI-based chatbots often bypassed Diagnosing Question or Evaluating Help stages related to metacognition. [→ Li 2025](#li-2025)
`q3 i?` The AI Group showed a significantly higher ratio in the Asking Help stage than the HE Group (Z = -3.334, ES = 1.288, p < 0.001). [→ Li 2025](#li-2025)
`q3 i0` Matched written feedback from AI or from teaching assistants led to no detected difference in reported metacognitive regulation four weeks after the course. [→ Shao et al. 2026](#shao-et-al-2026)

## Evidence

### Li 2025

Li, X., Li, T., Yan, L., Li, Y., Zhao, L., Raković, M., Molenaar, I., Gašević, D., & Fan, Y. (2025). FLoRA: An Advanced AI-Powered Engine to Facilitate Hybrid Human-AI Regulated Learning. https://arxiv.org/abs/2507.07362

`q3 · i?` · `causal · r?`

Controlled laboratory study with 117 ESL university students randomly assigned to four groups. Process mining via first-order Markov models showed learners using GenAI chatbots bypassed metacognitive stages, and the AI Group showed a significantly higher Asking Help ratio than the HE Group.

> "The Mann-Whitney U test results indicated a significant difference between the two groups in theAsking Helpstage ratio (𝑍= −3.334,𝐸𝑆= 1.288,𝑝 < 0.001), with the AI Group showing a significantly higher ratio than that of HE Group."

### Shao et al. 2026

Shao, X., Liu, F., Wu, J., & Sanmugam, M. (2026). AI Versus Human Feedback in Gamified Color Education: A Four-Arm Cluster Randomized Controlled Trial. *Behavioral Sciences, 16*(7), 1247. [https://doi.org/10.3390/bs16071247](https://doi.org/10.3390/bs16071247)

`q3 · cluster-randomised trial` · `i0 · negligible effect, d = 0.07` · `n=273 undergraduates in the two feedback arms (540 in the trial)` · `causal · r2`

Undergraduate colour-design classes were randomised to receive feedback on their work from a language model or from trained teaching assistants, matched for amount, coverage and timing. Four weeks after the course ended, self-reported metacognitive regulation did not differ (means 3.97 and 3.92, d = 0.07, p = 0.555). The power of this comparison was about 0.50, so the authors do not claim the two are equal. Students received written feedback instead of asking for help in a chat, and help-seeking was not measured.

> "Arm A (M_T3 = 3.97) and Arm B (M_T3 = 3.92) did not differ significantly"

## Discussion

An independent cluster trial found no detected difference in metacognitive regulation between AI and human feedback, but it does not contradict this claim directly. It measured self-reports weeks later and gave students feedback of matched amount, while this claim rests on logged behaviour when students could ask freely for help during a writing task. Chatbots may invite quick requests for help in open chat without that showing up as a lasting difference in regulation.

## Related Claims
- [Student chatbot queries were overwhelmingly task-oriented initial inquiries, dominated by definition requests and pasted assignment questions rather than iterative critique](initial-inquiry-dominates-chatbot-question-types.md) — related
- [Most unrestricted-mode interactions were direct answer retrieval: 52.9% of exercise interactions were copy-paste of the question, and participant answers were linguistically near-identical to chatbot text in 25.3% of cases](unrestricted-mode-answer-retrieval-copy-paste.md) — related
- [Reviewed literature reports risks of overreliance, AI errors in complex tasks, and students' uncritical acceptance of AI-generated outputs](ai-math-risks-overreliance-errors-uncritical-trust.md) — related
- [Without scaffolding, students risk becoming overly reliant on AI explanations in ways that bypass deeper physics engagement](overreliance-risk-without-scaffolding.md) — related
- [AI and dose-matched human process feedback show no average difference in self-reported metacognitive regulation, though the trial was underpowered so equivalence is not inferable](ai-human-feedback-no-average-difference-metacognition.md) — no detected difference in reported metacognitive regulation when AI and human feedback were matched
- [During AI-tutor interactions, students' turns were dominated by help requests with near-absent monitoring and evaluation](request-dominance-monitoring-evaluate-absent.md) — students' turns with an AI tutor were mostly requests, with little monitoring or evaluation
- [Middle-school students' self-reports about generative AI and metacognition showed no reliable association with how they regulated chatbot use or how well they did on science tasks](self-reports-fail-to-predict-llm-regulation.md) — related
