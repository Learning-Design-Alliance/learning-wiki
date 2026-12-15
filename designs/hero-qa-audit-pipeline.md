---
type: design
id: hero-qa-audit-pipeline
title: "HERO-QA pipeline: hierarchical retrieval, answer generation with abstention, and a structured-output LLM judge"
description: HERO-QA is the audit pipeline the article uses to generate and compare answers grounded in different institutional handbooks.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-11
sources:
  - id: yubo-li-2026
    resource: "https://arxiv.org/abs/2607.22606"
    title: "Yubo Li, Rema Padman, Ramayya Krishnan. (2026). Auditing Institutional Heterogeneity for Generative AI in Patient Education: A Large-Scale Study of 102 US Transplant Handbooks. arXiv preprint. https://arxiv.org/abs/2607.22606"
    author: Yubo Li, Rema Padman, Ramayya Krishnan
---

# HERO-QA pipeline: hierarchical retrieval, answer generation with abstention, and a structured-output LLM judge

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 associational), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
HERO-QA is the audit pipeline the article uses to generate and compare answers grounded in different institutional handbooks. The article states it "uses hierarchical BM25 (Robertson & Zaragoza, 2009) and dense retrieval (Xiao et al., 2024) with reranking, or the full extracted text for short handbooks (≤80,000 characters)." Qwen3-32B generates answers at temperature 0.1 and can return NOT ADDRESSED when evidence is insufficient; a Qwen3-32B judge with structured JSON output assigns a relationship label (ABSENT, CONSISTENT, COMPLEMENTARY, DIVERGENT, CONTRADICTORY), a divergence topic, and a low/medium/high significance rating.

## Design Implications

### Context
#### Requirements
- Retrieval quality and sufficient handbook text; the judge supplies labels, divergence topics, and significance ratings for disagreements
#### Constraints
- The article states these ratings describe potential consequences inferred by the model, not observed patient harm, and do not establish clinical correctness; generation and judging use the same model family

### Target Learners
- health-IT teams auditing patient-facing generative AI systems

### Learning Goals
- measuring coverage and disagreement across institutional patient-education corpora before AI deployment

### Claims

- [Across 1.77M answer-pair comparisons, explicit contradiction is rare (0.06%) while compatible differences in detail dominate (57.3% complementary) among non-absent pairs](../claims/contradiction-rare-complementary-dominates.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Hierarchical retrieval** (grounding): no wiki element named. Pulls the relevant handbook text using hierarchical BM25 and dense retrieval with reranking, or the full text for short handbooks.
2. **Answer generation with abstention** (generating): no wiki element named. Produces answers grounded in the retrieved handbook text and returns NOT ADDRESSED when evidence is insufficient.
3. **Structured-output judging** (judging): [Comparing Cases](../elements/comparing-cases.md). Compares answer pairs from different handbooks and assigns each a relationship label, divergence topic, and significance rating.

## Related Designs

- [Five-stage retrieval-grounded textbook synthesis pipeline producing 686K source-grounded books (32B tokens)](retrieval-grounded-textbook-synthesis-pipeline.md)

## Examples
-

## Key Sources
- Yubo Li, Rema Padman, Ramayya Krishnan. (2026). Auditing Institutional Heterogeneity for Generative AI in Patient Education: A Large-Scale Study of 102 US Transplant Handbooks. arXiv preprint. https://arxiv.org/abs/2607.22606
