---
type: claim
title: "Per-topic performance varied: NP-completeness scored highest ROUGE-1 F1 (0.1285), sorting algorithms highest pedagogical quality (0.8250), and recurrence relations lowest pedagogical quality (0.6629)"
description: "Per-topic performance varied: NP-completeness scored highest ROUGE-1 F1 (0.1285), sorting algorithms highest pedagogical quality (0.8250), and recurrence relations lowest pedagogical quality (0.6629)"
id: algorag-topic-specific-performance-variation
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
newest_evidence: 2026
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

# Per-topic performance varied: NP-completeness scored highest ROUGE-1 F1 (0.1285), sorting algorithms highest pedagogical quality (0.8250), and recurrence relations lowest pedagogical quality (0.6629)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Pedagogical quality ranged 0.6629–0.8250 across topics while ROUGE-1 F1 stayed low and near-uniform (0.0876–0.1285). [→ Sushan Adhikari 2026](#sushan-adhikari-2026)

## Evidence

### Sushan Adhikari 2026

Sushan Adhikari. (2026). AlgoRAG: Retrieval-Augmented Generation for Theoretical Computer Science Education — A Comprehensive Evaluation Framework for Algorithm Analysis and Complexity Theory. arXiv preprint. https://arxiv.org/abs/2609.14572 [doi:10.48550/arxiv.2609.14572](https://doi.org/10.48550/arxiv.2609.14572)

`q2 · i?` · `design · r2`

Per-topic analysis over the 179-question test set (Table 2, Fig. 2). NP-completeness (n=21) achieved the highest "ROUGE-1 F1 (0.1285)"; sorting algorithms (n=6) scored highest pedagogical quality at 0.8250; graph algorithms (n=21) reached 0.8086; recurrence relations (n=17) scored lowest at 0.6629.

> "NP-completeness achieved the highest ROUGE-1 F1 (0.1285), likely because reduction proofs and complexity-class definitions follow comparatively standardized phrasing"

## Discussion


## Related Claims
- [AlgoRAG answered all 179 TCS exam-style questions successfully with a mean response time of 38.0 seconds and a pedagogical quality score of 0.7620](algorag-100-success-179-tcs-questions.md) — a broader claim this one bears on
- [BLEU-4 scored zero on all 179 mathematical-proof responses, which the authors interpret as a property of n-gram metrics rather than system failure](bleu4-zero-mathematical-proofs-metric-limitation.md) — related
- [Mined misconception labels match personas' assigned misconceptions at F1 ≈ 0.56, a score that does not test whether generated questions elicit the named misconception](collearn-misconception-mining-f1.md) — related
- [The design strained on later proof-heavy topics, and students asked for better artifacts rather than fewer tests](proof-heavy-topics-strained-artifacts-requested.md) — related
- [Cluster membership showed a strong multivariate effect on standard text-similarity metrics (Pillai's trace = 0.85, F(12, 248) = 15.31, p < 0.001)](manova-cluster-effect-text-metrics.md) — related
- [Sciences-oriented students assimilated the studied sorting algorithm at a higher rate than humanities-oriented students during the black-box task](s-students-higher-algorithm-assimilation-rate-than-h-students.md) — related
- [ROUGE overall performance is quite poor compared with LSA, BLEU and n-gram co-occurrence for summary assessment](rouge-poor-summary-assessment.md) — related
- [Automatic text-similarity metrics do not correlate with manual evaluation for Socratic utterance generation](automatic-metrics-uncorrelated-socratic-manual-eval.md) — related
- [The Ukrainian-T5-based chatbot achieved high automated and human-evaluated response quality in deployed use](ukrainian-chatbot-high-response-quality.md) — related
