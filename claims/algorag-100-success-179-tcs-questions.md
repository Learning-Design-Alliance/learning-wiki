---
type: claim
title: AlgoRAG answered all 179 TCS exam-style questions successfully with a mean response time of 38.0 seconds and a pedagogical quality score of 0.7620
description: AlgoRAG answered all 179 TCS exam-style questions successfully with a mean response time of 38.0 seconds and a pedagogical quality score of 0.7620
id: algorag-100-success-179-tcs-questions
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-10-20
recheck_by: 2029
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

# AlgoRAG answered all 179 TCS exam-style questions successfully with a mean response time of 38.0 seconds and a pedagogical quality score of 0.7620

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · checked against its sources 2026-10-20 (automated, 1 of 1 entry) · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` AlgoRAG achieved a 100% success rate, 38.0 s mean response time, and pedagogical quality of 0.7620 across 179 questions, with low lexical-overlap scores. [→ Sushan Adhikari 2026](#sushan-adhikari-2026)

## Evidence

### Sushan Adhikari 2026

Sushan Adhikari. (2026). AlgoRAG: Retrieval-Augmented Generation for Theoretical Computer Science Education — A Comprehensive Evaluation Framework for Algorithm Analysis and Complexity Theory. arXiv preprint. https://arxiv.org/abs/2609.14572 [doi:10.48550/arxiv.2609.14572](https://doi.org/10.48550/arxiv.2609.14572)

`q2 · i?` · `design · r2`

System evaluation on 179 expert-curated exam-style questions across seven TCS topics, each with instructor-written reference answers. The article reports "100% success rate" with 38.0 s mean response time, BLEU-4 of 0.0000, ROUGE-1 F1 of 0.0963, and pedagogical quality of 0.7620 (Table 1).

> "AlgoRAG answered all 179 questions successfully (100% success rate) with a mean response time of 38.0 seconds. Table 1 summarizes the aggregate metrics."

## Discussion


## Related Claims
- [Per-topic performance varied: NP-completeness scored highest ROUGE-1 F1 (0.1285), sorting algorithms highest pedagogical quality (0.8250), and recurrence relations lowest pedagogical quality (0.6629)](algorag-topic-specific-performance-variation.md) — a narrower finding that bears on this claim
- [BLEU-4 scored zero on all 179 mathematical-proof responses, which the authors interpret as a property of n-gram metrics rather than system failure](bleu4-zero-mathematical-proofs-metric-limitation.md) — a narrower finding that bears on this claim
- [Only about 42% of AlgoRAG's responses included a worked example, the lowest of the five rubric criteria reported, despite 312 practice problems in the knowledge base](algorag-worked-example-retrieval-42-percent.md) — a narrower finding that bears on this claim
- [Research-question responses score higher Answer Relevancy (0.87) than follow-ups (0.72), while Faithfulness, Context Relevance and Response Groundedness are lower](rq-higher-relevancy-lower-grounding.md) — related
- [The three specialized chatbot modes achieved their distinct pedagogical goals on RAGAS metrics: Quick Mode highest faithfulness (0.92), Deep Understanding near-perfect context recall (0.98) with intentionally low answer relevancy, Exam Coach highest answer relevancy (0.82)](three-chatbot-modes-ragas-pedagogical-goals.md) — related
- [ChatGPT responses during training achieved 100% relevance but only 50% completeness and 60% accuracy, with a 15.9 s average response time](chatgpt-response-quality-metrics.md) — related
- [The Ukrainian-T5-based chatbot achieved high automated and human-evaluated response quality in deployed use](ukrainian-chatbot-high-response-quality.md) — related
