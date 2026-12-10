---
type: claim
title: High LLM performance often impedes accurate item difficulty estimation, as models struggle to simulate student capability limitations even when explicitly prompted to adopt specific proficiency levels
description: High LLM performance often impedes accurate item difficulty estimation, as models struggle to simulate student capability limitations even when explicitly prompted to adopt specific proficiency levels
id: high-performance-impedes-difficulty-estimation
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
sources:
  - id: li-et-al-2026
    title: Li et al. 2026
    q: 2
    i: "?"
    kind: associational
    rigour: "?"
---

# High LLM performance often impedes accurate item difficulty estimation, as models struggle to simulate student capability limitations even when explicitly prompted to adopt specific proficiency levels

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r?` · `q2`
> **Currency** · no dated study recorded · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` High model performance often impedes accurate difficulty estimation because models struggle to simulate the capability limitations of students, even when explicitly prompted to adopt specific proficiency levels. [→ Li et al. 2026](#li-et-al-2026)

## Evidence

### Li et al. 2026

Ming Li, Han Chen, Yunze Xiao, Jian Chen, Hong Jiao, and Tianyi Zhou. 2026. Can LLMs Estimate Student Struggles? Human-AI Difficulty Alignment with Proficiency Simulation for Item Difficulty Prediction. In Findings of the Association for Computational Linguistics: ACL 2026, pages 25414–25441, San Diego, California, United States. Association for Computational Linguistics. https://doi.org/10.18653/v1/2026.findings-acl.1270

`q2 · i?` · `associational · r?`

In the article's Human-AI Difficulty Alignment analysis with proficiency simulation, the abstract reports that "high performance often impedes accurate difficulty estimation" and that models struggle to simulate student capability limitations "even when being explicitly prompted to adopt specific proficiency levels."

> "We observe that high performance often impedes accurate difficulty estimation, as models struggle to simulate the capability limitations of students even when being explicitly prompted to adopt specific proficiency levels."

## Discussion


## Related Claims
- [Off-the-shelf LLMs are systematically misaligned with human item-difficulty judgments and struggle to simulate lower-proficiency states](off-the-shelf-llms-misaligned-human-difficulty-judgments.md) — possibly the same claim (merge candidate)
- [The authors conclude that general problem-solving capability does not imply an understanding of human cognitive struggles](capability-does-not-imply-understanding-struggles.md) — a broader claim this one bears on
- [LLM difficulty estimates are systematically misaligned with human judgments, and instead of aligning with humans, models converge toward a shared machine consensus](llm-difficulty-misalignment-machine-consensus.md) — related
- [Model and prompt choice account for only a small share of misalignment error, which concentrates in transcript-conditioned higher-order interactions](variance-decomposition-model-prompt-weak-levers.md) — related
- [Zero-shot GPT-4o difficulty ratings, rescaled and entered in grade-specific regressions, beat a grade-level dummy regressor and correlate strongly with true Rasch difficulties overall, for K-5 math and reading items](direct-llm-estimation-beats-dummy-regressor-k5-items.md) — reports the opposite
