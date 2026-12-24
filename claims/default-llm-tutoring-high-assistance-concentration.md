---
type: claim
title: "A general-purpose LLM used as a tutor without pedagogical prompting overwhelmingly provides high assistance, with more than 95% of responses classified as Explaining or Solving"
description: "A general-purpose LLM used as a tutor without pedagogical prompting overwhelmingly provides high assistance, with more than 95% of responses classified as Explaining or Solving"
id: default-llm-tutoring-high-assistance-concentration
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-12-05
recheck_by: 2029
sources:
  - id: suhyeon-lee-2026
    resource: "https://doi.org/10.48550/arxiv.2608.22993"
    title: "Suhyeon Lee, Juneha Baek, Jaehyeong Park, Donghyuk Shin. (2026). LLM Pedagogical Behavior in AI Tutoring Interactions. https://arxiv.org/abs/2608.22993 [doi:10.48550/arxiv.2608.22993](https://doi.org/10.48550/arxiv.2608.22993)"
    author: Suhyeon Lee, Juneha Baek, Jaehyeong Park, Donghyuk Shin
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# A general-purpose LLM used as a tutor without pedagogical prompting overwhelmingly provides high assistance, with more than 95% of responses classified as Explaining or Solving

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2026 · checked against its sources 2026-12-05 (automated, 1 of 1 entry) · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In an introductory AI course, more than 95% of the LLM's 14,637 responses were classified as Explaining (40.3%) or Solving (55.2%), with Prompting, Hinting and Minimal together under 5%. [→ Suhyeon Lee 2026](#suhyeon-lee-2026)

## Evidence

### Suhyeon Lee 2026

Suhyeon Lee, Juneha Baek, Jaehyeong Park, Donghyuk Shin. (2026). LLM Pedagogical Behavior in AI Tutoring Interactions. https://arxiv.org/abs/2608.22993 [doi:10.48550/arxiv.2608.22993](https://doi.org/10.48550/arxiv.2608.22993)

`q2 · i?` · `associational · r2`

Observational analysis of 14,637 paired turns from 203 students using a GPT-4o-mini assistant with the system prompt "You are a helpful assistant." Responses were LLM-classified on the five-level scaffolding scale; the mean level was 3.43 (SD = 0.84).

> "More than half of responses provide a complete, task-specific solution, and another 40.3% provide detailed explanations. Prompting, Hinting, and Minimal responses together account for fewer than 5% of responses."

## Studies bearing on this claim

<!-- synthesis:start -->
*Does an AI tutor give the answer away unless it is set up not to?* This table gathers the studies behind this claim and the 15 narrower claims that bear on it: **14 distinct studies** (7 design, 5 causal, 2 associational), `q1`–`q3`, 1 of 14 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Suhyeon Lee 2026](https://doi.org/10.48550/arxiv.2608.22993) | q2 · associational · r2 | i? | this claim |
| [Ahtisham 2026](https://doi.org/10.48550/arxiv.2609.38346) | q2 · causal · r2 | i? | [Prompt specificity changes AI tutor pedagogy: a no-direct-answer guardrail alone produces ](prompt-specificity-shapes-tutor-pedagogy.md) (qualifies) |
| [Rima Hazra 2026](https://doi.org/10.48550/arxiv.2603.17373) | q2 · design · r2 | i? | [Single-turn tutors disclose answers pervasively while challenge scores are near zero acros](single-turn-answer-disclosure-challenge-near-zero.md) (supports) |
| [H. Chad Lane 2026](https://doi.org/10.48550/arxiv.2607.05571) | q2 · design · r2 | i? | [Small language models varied widely in giving hints without giving away the solution, scor](hint-not-solution-most-challenging-dimension.md) (qualifies) |
| [Alex Liu 2026](https://doi.org/10.48550/arxiv.2604.16738) | q2 · associational · r1 | i?; i1 | [Explicit no-direct-answers guardrails in teacher prompts reduced the AI's final-answer pro](no-direct-answers-guardrail-reduces-ai-answers.md) (qualifies); [When K-12 students directly asked for answers, the AI gave a direct answer more often (26.](student-pressure-shifts-ai-toward-answers.md) (qualifies) |
| [Belle Li; Lily Tan; Wei Zakharov; Colby Ben Acton; Qiang Qiu 2026](https://doi.org/10.48550/arxiv.2606.09845) | q2 · design · r2 | i? | [In a pre-guardrail deployment, students actively probed for answer-giving behavior and the](baseline-boundary-testing-homework-context.md) (qualifies) |
| [Hou 2026](https://doi.org/10.48550/arxiv.2609.22993) | q3 · causal · r2 | i? | [A contingent tutor surrendered the full answer in one session in sixteen, against one in s](contingent-scaffolding-surrenders-full-answer-least.md) (qualifies) |
| [Dongjie Yang 2026](https://doi.org/10.48550/arxiv.2608.03952) | q2 · design · r2 | i? | [Post-training improves TACTutor's auxiliary guardrail flags on TACTBench: accept rate rise](tactutor-guardrail-flags-improve-accept-leak.md) (qualifies) |
| [Xiaokun Wang 2026](https://doi.org/10.48550/arxiv.2607.22996) | q2 · causal · r1 | i? | [Supervised fine-tuning followed by GRPO without a directness penalty raised a tutor model'](grpo-without-directness-raises-socratic-scaffolding-effectiveness.md) (qualifies); [Model scale alone does not induce Socratic behavior: unaligned Qwen-72B achieves 0% scaffo](scale-alone-does-not-induce-socratic-behavior.md) (supports) |
| [Eugenio Tufino 2025](https://doi.org/10.1088/1361-6552/ae0d23) | q1 · design · r2 | i? | [A role-engineered Gemini Gem engages students in Socratic dialogue where a standard, non-c](role-engineered-gem-socratic-vs-standard-gemini.md) (supports) |
| [Alexandra Vassar 2024](https://doi.org/10.48550/arxiv.2411.01765) | q2 · design · r2 | i? | [A fine-tuned LLM (FT2) responds Socratically and informally where GPT-3.5 states solutions](fine-tuned-llm-socratic-responses-vs-gpt35.md) (supports) |
| [Stephan Vonschallen 2026](https://doi.org/10.48550/arxiv.2607.22345) | q2 · causal · r2 | i? | [In three coded transcripts per condition, a robot tutor with knowledge-based design asked ](kbd-manipulation-check-behavioral-differences-transcripts.md) (supports) |
| [evolution-1](https://doi.org/10.48550/arxiv.2605.17857) | q2 · design · r? | i? | [Iterative prompt refinement shifted a generative-AI tutor from tutorial-style explanation ](prompt-refinement-shifts-genai-toward-socratic-support.md) (supports) |
| [Hyoungwook Jin 2026](https://doi.org/10.48550/arxiv.2609.28918) | q2 · causal · r2 | i? | [The chatbot often provided more scaffold types than requested, and supplying classified qu](chatbot-over-helping-scaffold-precision.md) (supports) |
<!-- synthesis:end -->

## Discussion


## Related Claims
- [LLM scaffolding level is associated with the student's next dialogue act, and the association persists within broad request categories](scaffolding-associated-with-next-student-move.md) — related
- [The relationship between scaffolding level and students' subsequent provide-context turns is not monotonic](provide-context-rate-nonmonotonic.md) — related
- [Scaffolding level provides no consistent additional predictive information about subsequent exam performance beyond prior achievement and observed dialogue behavior](scaffolding-little-incremental-exam-prediction.md) — related
- [Random assignment to AI access produces a strong first stage: about 70 percent of treated students use AI, most often to explain concepts](genai-first-stage-usage-patterns.md) — related
- [First-year physics students overwhelmingly believe LLMs can solve introductory physics problems with high accuracy before instruction](physics-students-believe-llms-solve-intro-problems-accurately.md) — related
- [Reviewed literature reports risks of overreliance, AI errors in complex tasks, and students' uncritical acceptance of AI-generated outputs](ai-math-risks-overreliance-errors-uncritical-trust.md) — related
- [Reviews citing one randomised trial (Bastani et al. 2025) report that unrestricted GPT-4 access in high-school mathematics raised assisted practice performance but left students worse off after withdrawal](gpt4-access-harms-learning-after-withdrawal.md) — related
- [Classroom deployments report faster help and higher perceived understanding when assistance emphasizes explanation, pseudocode, and staged hints while withholding final solutions by default](tutoring-deployment-outcome-signals.md) — related
- [In a pilot study, students most often requested why explanations of hints, followed by how explanations](pilot-why-explanations-most-requested.md) — related
- [Students rate genAI most helpful for explaining domain knowledge and least helpful for verifying solutions, while faculty recommend genAI for fewer than a third of problem-solving uses](student-faculty-misalignment-genai-problem-solving.md) — related
- [A slight majority of students prompt genAI to directly generate solutions rather than to scaffold their own problem-solving](students-prompt-genai-direct-solutions.md) — related
- [LLMs support HCXAI in education through natural-language explanations, interactive dialogues, and explained content generation](llms-provide-natural-language-explanations-dialogues-content.md) — related
- [Pedagogical prompting increases mathematical problem-solving content and reduces excessive praise in tutor responses](pedagogical-prompting-shifts-tutor-behavior.md) — related
- [Elaborated help predicts achievement in collaborative groups, while unrequested explanations are usually negatively related to achievement](elaborated-help-achievement-collaborative-groups.md) — related
