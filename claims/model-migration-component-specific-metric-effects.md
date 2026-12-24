---
type: claim
title: Model selection experiments show newer models are not strict improvements, with component-specific effects on quality metrics
description: Model selection experiments show newer models are not strict improvements, with component-specific effects on quality metrics
id: model-migration-component-specific-metric-effects
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: udeshi-2026
    resource: "https://doi.org/10.1007/978-3-032-29755-6_14"
    title: "Udeshi, T., Khazenzon, A., Khan, K., Breen, N., Corwin, R., DiGiano, C., Weatherholtz, K., Zaluski, M. (2026). Methodologies for Improving the Quality of AI Tutoring in K-12 Education. https://sites.google.com/khanacademy.org/aied2026supplementalmaterial/home [doi:10.1007/978-3-032-29755-6_14](https://doi.org/10.1007/978-3-032-29755-6_14)"
    author: Udeshi, T., Khazenzon, A., Khan, K., Breen, N., Corwin, R., DiGiano, C., Weatherholtz, K., Zaluski, M.
    q: 2
    i: "?"
    kind: causal
    rigour: 2
  - id: udeshi-2026-2
    resource: "https://doi.org/10.1007/978-3-032-29755-6_14"
    title: "Udeshi, T., Khazenzon, A., Khan, K., Breen, N., Corwin, R., DiGiano, C., Weatherholtz, K., Zaluski, M. (2026). Methodologies for Improving the Quality of AI Tutoring in K-12 Education. https://sites.google.com/khanacademy.org/aied2026supplementalmaterial/home. [doi:10.1007/978-3-032-29755-6_14](https://doi.org/10.1007/978-3-032-29755-6_14)"
    author: Udeshi, T., Khazenzon, A., Khan, K., Breen, N., Corwin, R., DiGiano, C., Weatherholtz, K., Zaluski, M.
    q: 2
    i: "?"
    kind: causal
    rigour: 2
  - id: udeshi-2026-3
    resource: "https://doi.org/10.1007/978-3-032-29755-6_14"
    title: "Udeshi, T., Khazenzon, A., Khan, K., Breen, N., Corwin, R., DiGiano, C., Weatherholtz, K., Zaluski, M. (2026). Methodologies for Improving the Quality of AI Tutoring in K-12 Education. https://sites.google.com/khanacademy.org/aied2026supplementalmaterial/home. [doi:10.1007/978-3-032-29755-6_14](https://doi.org/10.1007/978-3-032-29755-6_14)"
    author: Udeshi, T., Khazenzon, A., Khan, K., Breen, N., Corwin, R., DiGiano, C., Weatherholtz, K., Zaluski, M.
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Model selection experiments show newer models are not strict improvements, with component-specific effects on quality metrics

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (3 entries) · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Migrating the Exercise main completion from GPT-4o to GPT-4.1 decreased tutor giving away the final answer by 96.66% ± 4.66% and increased behavioral engagement by 9.93% ± 2.11% in a do-no-harm test. [→ Udeshi 2026](#udeshi-2026)
`q2 i?` Migrating the Exercise Math Agent from GPT-4o to GPT-4.1 increased next-item correctness by 3.41% ± 3.41% and cognitive engagement by 19.29% ± 12.09% but decreased behavioral engagement by 3.54% ± 1.80%. [→ Udeshi 2026 (2)](#udeshi-2026-2)
`q2 i?` Migrating the Tutor Me input classifier from GPT-4.1 to GPT-4.1-mini increased cognitive engagement by 11.79% ± 8.52%, decreased time-to-first-token latency (P50) by 14.40% ± 1.30%, and increased procedural-problem classifications by 19.10% ± 4.90% without decreasing the proportion successfully solved. [→ Udeshi 2026 (3)](#udeshi-2026-3)

## Evidence

### Udeshi 2026

Udeshi, T., Khazenzon, A., Khan, K., Breen, N., Corwin, R., DiGiano, C., Weatherholtz, K., Zaluski, M. (2026). Methodologies for Improving the Quality of AI Tutoring in K-12 Education. https://sites.google.com/khanacademy.org/aied2026supplementalmaterial/home [doi:10.1007/978-3-032-29755-6_14](https://doi.org/10.1007/978-3-032-29755-6_14)

`q2 · i?` · `causal · r2`

Live experiment comparing AI tutor performance when the main Exercise completion was generated with GPT-4o versus GPT-4.1, run as a do-no-harm test that would launch if the newer model matched the incumbent's performance.

> "Tutor giving away final answer decreased by 96.66% ± 4.66% ● Behavioral engagement increased by 9.93% ± 2.11%"

### Udeshi 2026 (2)

Udeshi, T., Khazenzon, A., Khan, K., Breen, N., Corwin, R., DiGiano, C., Weatherholtz, K., Zaluski, M. (2026). Methodologies for Improving the Quality of AI Tutoring in K-12 Education. https://sites.google.com/khanacademy.org/aied2026supplementalmaterial/home. [doi:10.1007/978-3-032-29755-6_14](https://doi.org/10.1007/978-3-032-29755-6_14)

`q2 · i?` · `causal · r2`

Live experiment comparing Math Agent completions generated with GPT-4o versus GPT-4.1, showing mixed effects across the three metrics for this component.

> "Next item correctness increased by 3.41% ± 3.41% ● Cognitive engagement increased by 19.29% ± 12.09% ● Behavioral engagement decreased by 3.54% ± 1.80%"

### Udeshi 2026 (3)

Udeshi, T., Khazenzon, A., Khan, K., Breen, N., Corwin, R., DiGiano, C., Weatherholtz, K., Zaluski, M. (2026). Methodologies for Improving the Quality of AI Tutoring in K-12 Education. https://sites.google.com/khanacademy.org/aied2026supplementalmaterial/home. [doi:10.1007/978-3-032-29755-6_14](https://doi.org/10.1007/978-3-032-29755-6_14)

`q2 · i?` · `causal · r2`

After building an offline evaluation dataset for the Tutor Me request classifier and observing higher-than-expected accuracy, the team tested a more compact model for lower computational impact and latency.

> "Cognitive engagement increased by 11.79% ± 8.52% ● Time to first token latency (P50) decreased by 14.40% ± 1.30%"

## Discussion


## Related Claims
- [Limiting verbose Math Agent guidance sharply reduced answer giveaway but decreased cognitive engagement](math-agent-guidance-limit-tradeoff.md) — related
- [Giving an AI tutor student mastery data slightly raised conversation turns or next-item correctness, depending on the data given; gains from attempt-history summaries were within the margin of error](student-context-personalization-improves-tutor-metrics.md) — related
- [Under multi-strategy attack on a role-playing healthcare agent, overall robustness scores were 0.63 to 0.71 across three LLM families, with Claude-3.5-Haiku significantly more robust than Llama-3.3-70B](cross-model-rpla-degradation-consistent.md) — related
- [GPT-4o mini showed progressive turn-level convergence with accumulating context while larger models showed increasing or stable error](turn-level-convergence-gpt-4o-mini.md) — related
- [Cumulative rapid experimentation improved next-item correctness by 10% and cognitive engagement by 14% over five months](rapid-experimentation-cumulative-metric-gains.md) — related
- [Small language models varied widely in giving hints without giving away the solution, scoring from 6% to 81% across 11 models](hint-not-solution-most-challenging-dimension.md) — related
- [Under FSM metrics, GPT-3.5-Turbo outperforms GPT-4o-Mini, reversing that model's higher rank on coding-oriented leaderboards](fsm-gpt35-outperforms-gpt4o-mini-reversal.md) — a narrower finding that bears on this claim
- [Gemini Flash 2.0 was selected for production over GPT-4o-mini and Llama 3.1 for its superior faithfulness and speed-to-cost ratio](gemini-flash-2-selected-for-faithfulness-and-cost.md) — related
- [Including agent role descriptions improves the classroom Manager Agent's decision precision](role-descriptions-improve-manager-agent.md) — related
- [The adapted 4B model outperforms zero-shot cloud baselines on lexical and semantic measures despite lower raw accuracy](adapted-4b-outpaces-cloud-baselines-on-lexical-semantic-measures.md) — related
- [On newer course material only diagnostic LLM feedback, which names errors without suggesting fixes, significantly shortened time to a correct solution, while single-issue feedback worked better on older material](content-recency-moderates-feedback-effectiveness.md) — related
- [Newer LLM generations such as GPT-4 generally outperform GPT-3.5 in short-answer grading accuracy, but this advantage is not consistent across all tasks and domains](gpt4-advantage-uneven-across-tasks.md) — related
- [Human-written AGENTS.md context files improve agent performance by approximately 4 per cent, while LLM-generated context files decrease performance by 3 per cent and increase token cost by over 20 per cent, as the article reports citing recent research](agents-md-human-written-context-files-improve-agent-performance.md) — related
- [A git-history audit found 96.3% of AI-generated answer-key question blocks needed no post-release semantic repair](ai-answer-keys-mostly-correct-git-audit.md) — related
- [Gemma and LLaMA produce higher-quality responses than GPT-2 by TIGERSCORE, with accuracy and comprehension gaps remaining](gemma-llama-outperform-gpt2-tigerscore.md) — related
- [In a 10-student pilot, EduGuard produced higher post-test accuracy, larger normalized learning gain, lower calibration error, and lower overreliance than GPT-4o-mini Tutor](eduguard-pilot-learning-gain-overreliance.md) — related
- [Semantic-level communication between tool and tutor allows changes in either component without modifying both together](semantic-messaging-tool-tutor-decoupling.md) — related
