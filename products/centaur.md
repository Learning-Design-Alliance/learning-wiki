---
type: product
id: centaur
title: Centaur
description: An open-weight language model fine-tuned on psychological-experiment text to simulate human choices in sequential decision-making tasks, developed by Ellen Su and colleagues.
product_kind: software
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
---

# Centaur

> **Product or Programme** · [All products and programmes](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
An open-weight language model fine-tuned on psychological-experiment text to simulate human choices in sequential decision-making tasks, developed by Ellen Su and colleagues.

## Components
<!-- A programme's own frameworks, tools, indicators and instruments, as its sources describe them -->
- **Centaur, a language model fine-tuned on human behavior, as a human choice simulator complementing normative cognitive models**: Centaur is described as "a large open-weight language model (Llama 3.1 70B base) fine-tuned on a large-scale text corpus of psychological experiments" and argued to be a "foundation model" for human behavior that captures hints and instructions "without hand-engineering." It receives only the text of the task, hint, and history, and operates through in-context learning with one fitted parameter. The article frames its value "less as an explanation than as a human choice simulator and a benchmark to identify the aspects of human learning that the formal cognitive model fails to capture," since it reproduces human errors that the normative model cannot. (Ellen Su et al. (2026))

### Claims
- [Centaur best reproduces fine-grained human choice trajectories (r ≈ 0.90–0.95) and, unlike the Bayesian model, predicts that a hint can harm performance](../claims/centaur-reproduces-choice-trajectories-and-human-errors.md) [+M]

## Related Products and Programmes
-

## Key Sources
- Ellen Su, Divya Srinivasan, Mark K. Ho, Todd M. Gureckis. (2026). Language Reshapes Experiential Learning in Humans and Machines. Preprint. https://arxiv.org/abs/2612.17475
