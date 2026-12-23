---
type: product
id: aicg-ai-aware-cognitive-supervised-grading-framework
title: "AICG: AI-aware Cognitive-supervised Grading framework"
description: AICG is a RoBERTa-based automated mathematical short-answer grading framework developed by Shengran Guo et al.
product_kind: framework
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
---

# AICG: AI-aware Cognitive-supervised Grading framework

> **Product or Programme** · [All products and programmes](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
AICG is a RoBERTa-based automated mathematical short-answer grading framework developed by Shengran Guo et al. that combines score prediction with Q-matrix-derived cognitive supervision and AI-assistance reliability weighting.

## Components
<!-- A programme's own frameworks, tools, indicators and instruments, as its sources describe them -->
- **AICG: AI-aware Cognitive-supervised Grading framework**: AICG is a two-branch multi-task framework for automated mathematical short-answer grading. A shared RoBERTa encoder feeds an individual-response grading branch with regression, ordinal, and classification heads, and a Q-matrix-based cognitive supervision branch that predicts G-DINA-derived pretest mastery, posttest mastery, and learning gain. Through the shared encoder, skill-level targets provide "cognitive supervision for answer grading beyond score labels". A Gen-AI detector supplies assistance probabilities used only to weight cognitive evidence, so grades are not altered by predicted AI use. (Shengran Guo et al. (2026))

### Claims
- [Q-matrix-guided cognitive supervision is the primary source of AICG's improvement over scoring-only models](../claims/cognitive-supervision-primary-gain-source.md) [+M]
- [AI-aware reliability weighting further reduces MAE over the unweighted cognitive model, with larger gains as AI-assisted responses increase](../claims/ai-aware-weighting-semester-gains.md) [+M]

## Related Products and Programmes
-

## Key Sources
- Shengran Guo, Min Chi, Feifei Qiao, Varad Patwardhan. (2026). Beyond Response Scoring: An AI-aware Cognitive Supervision Framework for Automated Mathematical Short Answer Grading. arXiv preprint. https://arxiv.org/abs/2610.41215
