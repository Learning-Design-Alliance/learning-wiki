---
type: design
id: gtv-pipeline-framework
title: "Generate-Then-Validate: an abundance-based SLM question generation pipeline combining expansive generation with selective probabilistic validation"
description: A two-stage pipeline in which a small language model (Phi-2) first performs expansive generation, producing a high target number of candidate MCQs per learning objective (e.g., 200) via a five-step incremental prompt...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-24
sources:
  - id: yumou-wei-2026
    resource: "https://doi.org/10.1145/3785022.3785100"
    title: "Yumou Wei, John Stamper, and Paulo F. Carvalho. (2026). Generate-Then-Validate: A Novel Question Generation Approach Using Small Language Models. In LAK26: 16th International Learning Analytics and Knowledge Conference (LAK 2026), Bergen, Norway. ACM. https://doi.org/10.1145/3785022.3785100"
    author: Yumou Wei, John Stamper, and Paulo F. Carvalho
---

# Generate-Then-Validate: an abundance-based SLM question generation pipeline combining expansive generation with selective probabilistic validation

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A two-stage pipeline in which a small language model (Phi-2) first performs expansive generation, producing a high target number of candidate MCQs per learning objective (e.g., 200) via a five-step incremental prompt (stem, choices, answer, explanation), and then applies selective validation to prune low-quality questions. The design reflects an "abundance mindset": "good questions are in the abundance and that even an SLM can generate high-quality questions if allowed abundant attempts." Validation proceeds through three steps of increasing sophistication: rule-based syntactic filtering, answer confidence evaluation using next-token choice probabilities, and an LO alignment check via re-classification. The pipeline requires no fine-tuning and can be adapted to other question types such as true/false or short-answer.

## Design Implications

### Context
#### Requirements
- An SLM with open access to next-token probabilities (e.g., Phi-2 via HuggingFace) so choice-label probabilities and question log-probabilities can be extracted
- A set of concise learning objectives as pipeline input
#### Constraints
- The article instantiates and evaluates the pipeline for multiple-choice questions; other question formats would require adjusting the generation and validation steps

### Target Learners
- middle-school science students (AP Environmental Science content)

### Learning Goals
- assessment questions aligned to stated learning objectives

### Claims
- [Gtv Confidence Threshold Quality Tradeoff](../claims/gtv-confidence-threshold-quality-tradeoff.md) [+M]
- Gtv Lo Alignment Check Improves Relevance [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Expansive generation** (generate candidates): [Selected-Response Assessment Items](../elements/selected-response-assessment-items.md). Phi-2 produces a high target number of candidate MCQs per learning objective via a five-step incremental prompt.
2. **Syntactic filtering** (prune): no wiki element named. Rule-based syntactic filtering prunes low-quality candidate questions.
3. **Confidence evaluation** (evaluate confidence): no wiki element named. Each candidate's answer confidence is evaluated using next-token choice probabilities.
4. **LO alignment check** (verify alignment): no wiki element named. Surviving questions are checked for learning-objective alignment via re-classification.

## Related Designs
- 

## Examples
-

## Key Sources
- Yumou Wei, John Stamper, and Paulo F. Carvalho. (2026). Generate-Then-Validate: A Novel Question Generation Approach Using Small Language Models. In LAK26: 16th International Learning Analytics and Knowledge Conference (LAK 2026), Bergen, Norway. ACM. https://doi.org/10.1145/3785022.3785100
