---
type: claim
title: "Language models scored recorded maths lessons about as closely to human ratings from teachers' talk alone as from teacher and student talk together, though agreement was modest on most measures"
description: "Language models scored recorded maths lessons about as closely to human ratings from teachers' talk alone as from teacher and student talk together, though agreement was modest on most measures"
id: teacher-utterances-alone-sufficient-for-classroom-measures
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-08
evidence_strength: moderate
newest_evidence: 2024
recheck_by: 2027
sources:
  - id: paiheng-xu-2024
    resource: "https://aclanthology.org/2024.naacl-long.246/"
    title: "Xu, P., Liu, J., Jones, N., Cohen, J., & Ai, W. (2024). The Promises and Pitfalls of Using Language Models to Measure Instruction Quality in Education. Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers), pages 4375–4389. https://aclanthology.org/2024.naacl-long.246/"
    author: "Xu, P., Liu, J., Jones, N., Cohen, J., & Ai, W."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Language models scored recorded maths lessons about as closely to human ratings from teachers' talk alone as from teacher and student talk together, though agreement was modest on most measures

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On the NCTE MQI variables, models given only teacher utterances agreed with human ratings about as well as models also given student utterances (Spearman 0.12 to 0.46 against 0.13 to 0.41 across 11 variables). For students' explanations (STEXPL) the figures were 0.35 and 0.37. [→ Paiheng Xu 2024](#paiheng-xu-2024)

## Evidence

### Paiheng Xu 2024

Xu, P., Liu, J., Jones, N., Cohen, J., & Ai, W. (2024). The Promises and Pitfalls of Using Language Models to Measure Instruction Quality in Education. Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers), pages 4375–4389. https://aclanthology.org/2024.naacl-long.246/

`q2 · i?` · `design · r2`

The data are 9,886 segments of 7.5 minutes from 4th and 5th grade maths lessons by 317 teachers in four US districts, recorded in 2010-2013 and rated by humans on the MQI instrument. Comparison of two input formats on the NCTE test set: teacher utterances only (Table 4) versus transcript format including student utterances (Table 5). Teacher-only agreement was highest for linking representations (0.46) and mathematical language (0.42) and lowest for major errors (0.12), so the models follow easily observed features better than judgements needing mathematical inference. No significance test of the difference between the two formats is reported, and student speech was often inaudible in the recordings. With teacher-only input STEXPL reached Spearman 0.35±0.01 versus 0.37±0.02 with student talk included; the authors report "comparable and even better re- sults for all MQI variables."

> "utterances achieves comparable and even better re- sults for all MQI variables, despite ignoring student utterances. This is particularly interesting for the student-oriented variables (e.g., STEXPL)"

## Discussion


## Related Claims
- [Fine-tuned PLMs measure high-inference teaching practices better when the variable requires less pedagogical expertise, matching human-rater agreement on lexical variables but degrading on inference-heavy ones](plm-performance-depends-on-pedagogical-expertise-required.md) — related
- [Filtering teaching transcripts to relevant sentences before scoring raised language-model accuracy for self-regulation modeling but not for the other four components of metacognitive modeling](two-stage-relevance-strategy-helps-multi-sentence-variables.md) — related
- [LLM ratings of classroom transcripts are more correlated with each other than with expert human ratings, across the same and different tasks](llm-llm-agreement-exceeds-llm-human-classroom-ratings.md) — related
- [All classifier-predicted discourse features correlate significantly with classroom observation scores measuring instruction quality and classroom climate](discourse-features-correlate-observation-scores.md) — related
