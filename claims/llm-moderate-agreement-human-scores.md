---
type: claim
title: ChatGPT LLM scores showed only moderate agreement with human transcript scores.
description: ChatGPT LLM scores showed only moderate agreement with human transcript scores.
id: llm-moderate-agreement-human-scores
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-04
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: dhillon-ik-2026
    resource: "https://doi.org/10.2196/83376"
    title: "Dhillon IK, Lee GKY, Hu S. (2026). Evaluating the Pediatric Behavior Guidance of Students Based on Actual Clinical Transcripts Scored by Faculty and Large Language Models: Pilot Comparative Study. JMIR Medical Education. https://doi.org/10.2196/83376"
    author: Dhillon IK, Lee GKY, Hu S.
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# ChatGPT LLM scores showed only moderate agreement with human transcript scores.

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Free-to-use LLM scores agreed with transcript scores at ICC 0.729 and paid LLM scores at ICC 0.670, both moderate agreement. [→ Dhillon IK 2026](#dhillon-ik-2026)

## Evidence

### Dhillon IK 2026

Dhillon IK, Lee GKY, Hu S. (2026). Evaluating the Pediatric Behavior Guidance of Students Based on Actual Clinical Transcripts Scored by Faculty and Large Language Models: Pilot Comparative Study. JMIR Medical Education. https://doi.org/10.2196/83376

`q2 · i?` · `design · r2`

Comparison of ChatGPT (GPT-4o free; o4-mini-high paid) scores against human transcript scores across 40 encounters; absolute agreement ICCs of 0.729 and 0.670, both moderate.

> "Comparing transcript scores to the free-to-use LLM’s scores resulted in an absolute agreement ICC of 0.729 (95% CI 0.475‐0.859; P<.001), demonstrating moderate agreement, and comparing transcript scores to the paid LLM’s scores resulted in an absolute agreement ICC of 0.670 (95% CI 0.377‐0.825; P<.001), also demonstrating moderate agreement."

## Discussion

## Related Claims

- [An automated LLM assessor rates 3E clinical communication skills with agreement comparable to individual human raters](llm-assessor-agrees-with-human-raters-3e.md) — the general claim this finding bears on, with the studies behind it
- [Out-of-the-box LLMs agree with human essay grades far less than human raters agree with each other](llm-essay-scoring-weak-human-agreement.md) — reports the opposite
- [Under single-pass deployment, Fs+CoT prompting yields the strongest agreement with teacher mean scores for music-analysis essay scoring (r = 0.795, ICC (2,1) = 0.657)](fscot-strongest-teacher-agreement-run1.md) — related
- [LLMs agree strongly with their own consensus grades (most ICC > 0.8), far more than with human teachers' grades](llm-high-consensus-agreement-circularity-risk.md) — related
- [Full-scale LLM versions consistently achieve higher agreement with human grades than their mini and nano counterparts](full-scale-llms-outperform-mini-nano-grading.md) — related
- [LLM-based rubric scores agreed with expert ratings at the total-score level and on cognitive-process dimensions, but agreement was low for more subjective dimensions](ai-expert-agreement-cognitive-versus-subjective-dimensions.md) — related
- [An LLM-based AI Evaluator agrees with expert human raters on collaboration transcripts at a level similar to inter-expert agreement](llm-evaluator-agreement-matches-expert-raters.md) — related
- [LLM-based scoring of Spanish argumentative writing achieves 60–80% per-item accuracy, slightly below human inter-rater agreement](llm-scoring-spanish-writing-60-80-accuracy-below-human-agreement.md) — related
