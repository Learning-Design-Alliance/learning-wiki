---
type: claim
title: Audit finds the stored context fields do not operationally distinguish contextual-scope Types C and D
description: Audit finds the stored context fields do not operationally distinguish contextual-scope Types C and D
id: context-type-c-d-not-operationally-distinguished
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: qiang-liu-and-chunyi-zhao-2026
    resource: "https://doi.org/10.48550/arxiv.2609.25504"
    title: "Qiang Liu and Chunyi Zhao. (2026). Literary Axioms: A Conceptual Framework for Literary Creation, Interpretation, and Evaluation. arXiv. https://arxiv.org/abs/2609.25504 [doi:10.48550/arxiv.2609.25504](https://doi.org/10.48550/arxiv.2609.25504)"
    author: Qiang Liu and Chunyi Zhao
    q: 2
    i: "?"
    kind: theoretical
    rigour: "?"
---

# Audit finds the stored context fields do not operationally distinguish contextual-scope Types C and D

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · theoretical `r?` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Despite intended definitions separating regionally situated (Type C) from both temporally and regionally situated (Type D) claims, the stored era and region fields cannot distinguish them, so the taxonomy part is provisional. [→ Qiang Liu and Chunyi Zhao 2026](#qiang-liu-and-chunyi-zhao-2026)

## Evidence

### Qiang Liu and Chunyi Zhao 2026

Qiang Liu and Chunyi Zhao. (2026). Literary Axioms: A Conceptual Framework for Literary Creation, Interpretation, and Evaluation. arXiv. https://arxiv.org/abs/2609.25504 [doi:10.48550/arxiv.2609.25504](https://doi.org/10.48550/arxiv.2609.25504)

`q2 · i?` · `theoretical · r?`

Descriptive audit of the snapshot's context-type fields. All 1,189 Type A records have empty era and region lists; of 96 Type B records, 95 have an era but no region; all 47 Type C and 123 Type D records have both lists populated, so "the stored context fields do not operationally distinguish Types C and D."

> "Consequently, the stored context fields do not operationally distinguish Types C and D, despite their intended definitions. This should be corrected or the type scheme revised before type labels are used in comparative analysis."

## Discussion


## Related Claims
- [The axiom dataset is work-local: 1,448 of 1,455 axioms map to exactly one work](axiom-dataset-work-local-sparse-reuse.md) — related
- [Instructor co-designed tagging transforms raw LMS log data into structured event data reflecting course design and temporal context](clickstream-tagging-transforms-logs-into-contextualized-events.md) — related
- [Era and Region facets confused users and were removed before full launch](era-region-facets-confused-users.md) — related
