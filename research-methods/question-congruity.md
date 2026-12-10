---
type: research-method
id: question-congruity
title: Question congruity
description: Question congruity quantifies the similarity of two questions by the likelihood of their co-occurrence, extending word collocations and pointwise mutual information to questions.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-10
---

# Question congruity

> **Research Method** · [All research methods](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
Question congruity quantifies the similarity of two questions by the likelihood of their co-occurrence, extending word collocations and pointwise mutual information to questions. The article defines it as "a new similarity metric derived from quantifying the likelihood of question collocations", computed by an LLM evaluating log-probabilities without retraining. KCluster combines it with affinity propagation to group congruent questions into KCs.

## Accounts
<!-- How each source describes or uses the method -->
- **Question congruity: an LLM-computed PMI-style measure of question similarity for clustering-based KC discovery**: Question congruity quantifies the similarity of two questions by the likelihood of their co-occurrence, extending word collocations and pointwise mutual information to questions. The article defines it as "a new similarity metric derived from quantifying the likelihood of question collocations", computed by an LLM evaluating log-probabilities without retraining. KCluster combines it with affinity propagation to group congruent questions into KCs. (Wei et al. (2025))

### Claims
- [Question congruity measures question similarity more effectively than negative cosine distance for clustering-based KC discovery](../claims/question-congruity-beats-cosine-similarity.md) [+M]
- [AFM models built on KCluster-generated Q-matrices predict student responses better than the best expert-designed KC models in both e-learning datasets](../claims/kcluster-qmatrix-outperforms-expert-kc-prediction.md) [+M]

## Related Research Methods
-

## Key Sources
- Wei, Yumou; Carvalho, Paulo; Stamper, John. (2025). KCluster: An LLM-based Clustering Approach to Knowledge Component Discovery. https://arxiv.org/abs/2505.06469
