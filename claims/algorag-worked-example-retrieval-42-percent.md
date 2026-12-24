---
type: claim
title: "Only about 42% of AlgoRAG's responses included a worked example, the lowest of the five rubric criteria reported, despite 312 practice problems in the knowledge base"
description: "Only about 42% of AlgoRAG's responses included a worked example, the lowest of the five rubric criteria reported, despite 312 practice problems in the knowledge base"
id: algorag-worked-example-retrieval-42-percent
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: sushan-adhikari-2026
    resource: "https://doi.org/10.48550/arxiv.2609.14572"
    title: "Sushan Adhikari. (2026). AlgoRAG: Retrieval-Augmented Generation for Theoretical Computer Science Education — A Comprehensive Evaluation Framework for Algorithm Analysis and Complexity Theory. arXiv preprint. https://arxiv.org/abs/2609.14572 [doi:10.48550/arxiv.2609.14572](https://doi.org/10.48550/arxiv.2609.14572)"
    author: Sushan Adhikari
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Only about 42% of AlgoRAG's responses included a worked example, the lowest of the five rubric criteria reported, despite 312 practice problems in the knowledge base

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Roughly 65% of responses had fully enumerated steps, 78% correct notation, 42% worked examples, and 80% satisfactory depth; on average 71% of a prompt's key sub-questions were covered. [→ Sushan Adhikari 2026](#sushan-adhikari-2026)

## Evidence

### Sushan Adhikari 2026

Sushan Adhikari. (2026). AlgoRAG: Retrieval-Augmented Generation for Theoretical Computer Science Education — A Comprehensive Evaluation Framework for Algorithm Analysis and Complexity Theory. arXiv preprint. https://arxiv.org/abs/2609.14572 [doi:10.48550/arxiv.2609.14572](https://doi.org/10.48550/arxiv.2609.14572)

`q2 · i?` · `design · r2`

Rubric-criterion breakdown of the 179 responses. The article reports "approximately 42% of responses" included worked examples, the lowest of the five criteria it breaks down (no figure is given for the sixth, proof-step granularity), noting the knowledge base's 312 practice problems were under-exploited by retrieval; notation was correct in roughly 78% of responses.

> "Concrete worked examples appeared in approximately 42% of responses — the criterion with the most headroom for improvement, since the knowledge base contains 312 practice problems that could be retrieved more aggressively."

## Discussion
Problems in the article itself, found on checking this page against it: The printed rubric figures cannot all be right: the pedagogical score is defined as the mean of six binary criteria and reported as 0.7620, but the five printed criterion rates (65%, 78%, 42%, 71%, 80%) cap that mean at about 0.73 even if the sixth criterion were met in every response.

## Related Claims
- [AlgoRAG answered all 179 TCS exam-style questions successfully with a mean response time of 38.0 seconds and a pedagogical quality score of 0.7620](algorag-100-success-179-tcs-questions.md) — a broader claim this one bears on
- [Interleaving category examples improves inductive category learning for visual and mathematical materials, but not for expository texts or word categories](interleaving-improves-inductive-learning.md) — related
- [Theoretical quality of agent outputs strongly correlates with benchmark performance (r = 0.656)](theoretical-quality-correlates-benchmark-performance.md) — related
