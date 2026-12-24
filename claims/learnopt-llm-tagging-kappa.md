---
type: claim
title: "Two small language models given the same prompt agreed only moderately (kappa 0.51) when sorting 74 exam questions by the thinking skill required, agreeing best on \"which is not correct\" formats"
description: "Two small language models given the same prompt agreed only moderately (kappa 0.51) when sorting 74 exam questions by the thinking skill required, agreeing best on \"which is not correct\" formats"
id: learnopt-llm-tagging-kappa
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: weak
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: joy-bose-2025
    resource: "https://doi.org/10.48550/arXiv.2606.15349"
    title: "Bose, J., & Thomas, O. (2026). LearnOpt: Recovering the Latent Cognitive Structure of Standardized Examinations via Knowledge Graphs and Constrained Optimization. arXiv preprint. https://doi.org/10.48550/arXiv.2606.15349"
    author: "Bose, J., & Thomas, O."
    q: 1
    i: "?"
    kind: design
    rigour: 2
---

# Two small language models given the same prompt agreed only moderately (kappa 0.51) when sorting 74 exam questions by the thinking skill required, agreeing best on "which is not correct" formats

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q1`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q1 i?` Two language models sorting the same 74 questions from India's NEET medical entrance exam into five skill categories agreed at kappa 0.51 (raw agreement 67.6%, 50 of 74). Of the 40 questions one model labelled elimination or negation, the other gave 32 (80%) the same label; the largest share of the 27 disagreements was between applying one concept and integrating several (9). [→ Joy Bose 2025](#joy-bose-2025)

## Evidence

### Joy Bose 2025

Bose, J., & Thomas, O. (2026). LearnOpt: Recovering the Latent Cognitive Structure of Standardized Examinations via Knowledge Graphs and Constrained Optimization. arXiv preprint. https://doi.org/10.48550/arXiv.2606.15349

`q1 · i?` · `design · r2`

Reliability check computing Cohen's kappa between qwen2.5:7b and llama-3.1-8b-instant on 74 doubly-tagged questions at temperature 0 (Table 1: kappa 0.510, raw agreement 67.6%). The 74 were questions caught by a rate limit and labelled twice, not a random sample. The article calls this an inter-model check, not a human gold standard, so it shows consistency and not correctness. On rate-limited questions the two models also differed systematically in the categories they assigned (chi-square = 18.74, p = 0.0009, within 2023). When only short paraphrases of 180 questions from the 2025 paper were available, raw agreement between llama-3.1-8b-instant and a different model (claude-sonnet-4.6) was 30.6%, and the authors conclude that reliable tagging needs the full question and its options.

> "A kappa of 0.51 falls in the "moderate" range (Landis & Koch, 1977). The confusion matrix shows this is not uniform noise but a structured pattern:"

## Discussion


## Related Claims
- [Systems Thinking Practices is the hardest CT construct to code reliably for both human raters and the LLM, requiring more explicitly operationalized rubrics](stp-low-reliability-complex-construct.md) — related
- [An LLM-based AI Evaluator agrees with expert human raters on collaboration transcripts at a level similar to inter-expert agreement](llm-evaluator-agreement-matches-expert-raters.md) — related
- An independent human second coder reached moderate agreement (kappa = 0.395) with the AI-assisted primary coding on the five-category outcome — related
- [Boundary compliance (S3) drives nearly all inter-model safety divergence, with a 53-point gap between the safest and least safe models](boundary-compliance-drives-safety-divergence-academiclaw.md) — related
