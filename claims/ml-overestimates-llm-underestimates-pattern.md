---
type: claim
title: "On one physics explanation task, eleven AI scoring approaches matched the expert score 67% to 78% of the time; trained classifiers erred more often by scoring too high, and two GPT models by scoring too low"
description: "On one physics explanation task, eleven AI scoring approaches matched the expert score 67% to 78% of the time; trained classifiers erred more often by scoring too high, and two GPT models by scoring too low"
id: ml-overestimates-llm-underestimates-pattern
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: markus-s-feser-paul-l-tschisgale-2026
    resource: "https://doi.org/10.48550/arXiv.2607.28210"
    title: "Feser, M. S., & Tschisgale, P. L. (2026). AI-based scoring systematically underestimates conceptual understanding of linguistically weak students' explanations in physics. Leibniz Institute for Science and Mathematics Education, Kiel (preprint). https://doi.org/10.48550/arXiv.2607.28210"
    author: "Feser, M. S., & Tschisgale, P. L."
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# On one physics explanation task, eleven AI scoring approaches matched the expert score 67% to 78% of the time; trained classifiers erred more often by scoring too high, and two GPT models by scoring too low

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Agreement with expert scores was 67.2% to 78.4% across eleven approaches; all nine machine-learning pipelines overestimated more often than they underestimated, and both prompted language models did the reverse. [→ Markus S. Feser & Paul L. Tschisgale 2026](#markus-s-feser-paul-l-tschisgale-2026)

## Evidence

### Markus S. Feser & Paul L. Tschisgale 2026

Feser, M. S., & Tschisgale, P. L. (2026). AI-based scoring systematically underestimates conceptual understanding of linguistically weak students' explanations in physics. Leibniz Institute for Science and Mathematics Education, Kiel (preprint). https://doi.org/10.48550/arXiv.2607.28210

`q2 · i?` · `associational · r2`

Descriptive comparison of AI scores with one trained expert's scores (0 to 2) for conceptual understanding in 116 explanations written in German by Grade 9 students in Hamburg, all answering one task about sound in space. Quadratic-weighted kappa with the expert ranged from .53 to .68. The nine pipelines trained on expert scores overestimated 12.1% to 19.0% of explanations and underestimated 6.0% to 14.7%. GPT-4.1 underestimated 23.0% and overestimated 4.5%; GPT-5-mini underestimated 15.0% and overestimated 10.6%. For GPT-4.1 and GPT-5-mini, proportions were based on all individual scoring runs (N = 1,160 per model); the difference in direction was not tested statistically. The pipelines' settings were chosen on the same cross-validation used to evaluate them, so their agreement may be somewhat optimistic.

> "Notably, the ML -based scoring approaches more often overestimated than underestimated expert-assigned scores, whereas the opposite pattern was observed for the LLM-based systems."

## Discussion


## Related Claims
- [Lower linguistic quality of physics explanations is associated with higher odds that AI-based scoring underestimates conceptual understanding, across all eleven examined AI-based scoring approaches](ai-scoring-underestimates-linguistically-weak-physics-explanations.md) — related
- [Higher linguistic quality shows no consistent association with overestimation of conceptual understanding by AI-based scoring](no-consistent-linguistic-overestimation-ai-scoring.md) — related
- [Curriculum document type and competency framework significantly predict LLM prediction accuracy, and zero-shot LLMs systematically overestimate competency coverage](llm-accuracy-regression-overestimation-bias.md) — related
- [ChatGPT zero-shot relevance extraction for instruction-quality assessment retrieves mostly irrelevant utterances and overestimates instruction quality](chatgpt-zero-shot-relevance-extraction-unreliable.md) — related
- [Zero-shot LLM errors follow four recurring patterns: over-interpretation, failure to detect relevant information, hallucination, and failure to generate a response](llm-competency-error-patterns-four-types.md) — related
- [LLM alignment with expert teaching ratings does not predict, and is often negatively associated with, alignment with student learning gains](proxy-alignment-not-impact-alignment-llm-classroom.md) — related
- [Systematic underestimation of human scores is the dominant bias trend across LLM essay scoring, with some models also compressing scores into a narrow range](llm-essay-scoring-systematic-underestimation.md) — possibly the same claim (merge candidate)
- [An LLM grader using a four-level explanation-quality rubric achieved substantial agreement with human consensus scores (quadratic-weighted κ=0.78).](llm-grader-substantial-agreement-human-consensus.md) — related
- [Scaffolded COT prompting brings GPT-3.5 grading agreement with human raters to 70%-80%, comparable to agreement between two human raters](scaffolded-cot-human-level-agreement-gpt35-grading.md) — related
