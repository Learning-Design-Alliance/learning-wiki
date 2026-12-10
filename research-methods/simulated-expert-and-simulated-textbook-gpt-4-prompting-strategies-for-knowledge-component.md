---
type: research-method
id: simulated-expert-and-simulated-textbook-gpt-4-prompting-strategies-for-knowledge-component
title: Simulated expert and simulated textbook GPT-4 prompting strategies for knowledge-component generation
description: "Two GPT-4 prompting strategies — \"the simulated expert approach and the simulated textbook approach\" — generate a KC label for each MCQ from the question text, correct answer, and options."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-10
---

# Simulated expert and simulated textbook GPT-4 prompting strategies for knowledge-component generation

> **Research Method** · [All research methods](index.md)
> **Evidence** · 3 claims (2 for, 1 against) · 2 studies (2 design), `q2` · 0 of 2 report an effect size · 3 claims rest on one study

## Description
Two GPT-4 prompting strategies — "the simulated expert approach and the simulated textbook approach" — generate a KC label for each MCQ from the question text, correct answer, and options. The simulated expert strategy uses a tree-of-thought discussion among three simulated instructors; both strategies generate five candidate KCs, refine them with Bloom's Revised Taxonomy verbs, and select the most relevant one.

## Accounts
<!-- How each source describes or uses the method -->
- **Simulated expert and simulated textbook GPT-4 prompting strategies for KC generation**: Two GPT-4 prompting strategies — "the simulated expert approach and the simulated textbook approach" — generate a KC label for each MCQ from the question text, correct answer, and options. The simulated expert strategy uses a tree-of-thought discussion among three simulated instructors; both strategies generate five candidate KCs, refine them with Bloom's Revised Taxonomy verbs, and select the most relevant one. (Steven Moore et al. (2024))
- **Three-turn GPT-4o-mini simulated textbook KC extraction pipeline**: An automated knowledge component extraction pipeline that runs a three-turn conversation with the GPT-4o-mini model: it first asks GPT to "identify five domain-specific low-level detailed topics" for a multiple-choice question, then rewords those topics with action words from Bloom's Revised Taxonomy, and finally chooses the most relevant topic as the KC. The article applies it to 646 master's-level E-learning MCQs. (Canwen Wang et al. (2025))

### Claims
- [GPT-4's simulated textbook strategy matched author-assigned KCs for significantly more Chemistry than E-Learning MCQs](../claims/gpt4-textbook-kc-match-chemistry-elearning.md) [+M]
- [LLM simulated textbook KC extraction scaled to 646 MCQs fits student data significantly worse than the expert-designed KC model](../claims/llm-simulated-textbook-kc-worse-than-expert-model.md) [-M]
- [Merging semantically similar LLM-generated KC labels at a cosine similarity threshold of 0.8 significantly improves RMSE over the vanilla simulated textbook approach](../claims/cosine-similarity-merging-improves-llm-kc-model.md) [+M]

## Related Research Methods
-

## Key Sources
- Steven Moore, Robin Schmucker, Tom Mitchell, and John Stamper. (2024). Automated Generation and Tagging of Knowledge Components from Multiple-Choice Questions. In Proceedings of ACM Learning @ Scale conference (L@S'24). https://doi.org/10.1145/3657604.3662030
- Canwen Wang, Jionghao Lin, and Kenneth R. Koedinger. (2025). Leveraging Large Language Models for Identifying Knowledge Components. https://arxiv.org/abs/2511.09935
