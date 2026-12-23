---
type: claim
title: "Zero-shot LLMs perform only marginally above random in five-class competency classification but exceed 70% accuracy on binary classification"
description: "Zero-shot LLMs perform only marginally above random in five-class competency classification but exceed 70% accuracy on binary classification"
id: zero-shot-llm-granularity-competency-classification
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-08
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: zhen-xu-2026
    resource: "https://doi.org//10.18608/jla.2026.9127"
    title: "Zhen Xu, Xin Guan, Chenxi Shi, Qinhao Chen, Renzhe Yu. (2026). Evaluating 21st-Century Competencies in Postsecondary Curricula with Large Language Models: Performance Benchmarking and Reasoning-Based Prompting Strategies. Journal of Learning Analytics 13(1), 7–30. https://doi.org//10.18608/jla.2026.9127"
    author: Zhen Xu, Xin Guan, Chenxi Shi, Qinhao Chen, Renzhe Yu
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: zhen-xu-2026-2
    resource: "https://doi.org//10.18608/jla.2026.9127"
    title: "Zhen Xu, Xin Guan, Chenxi Shi, Qinhao Chen, Renzhe Yu. (2026). Evaluating 21st-Century Competencies in Postsecondary Curricula with Large Language Models: Performance Benchmarking and Reasoning-Based Prompting Strategies. Journal of Learning Analytics 13(1), 7–30. https://doi.org//10.18608/jla.2026.9127"
    author: Zhen Xu, Xin Guan, Chenxi Shi, Qinhao Chen, Renzhe Yu
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Zero-shot LLMs perform only marginally above random in five-class competency classification but exceed 70% accuracy on binary classification

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In the five-class setting all zero-shot models perform only marginally above random, indicating shared difficulty with fine-grained competency distinctions. [→ Zhen Xu 2026](#zhen-xu-2026)
`q2 i?` On binary classification all four models achieve accuracies above 70%, with GPT-4o highest at 72.9%. [→ Zhen Xu 2026 (2)](#zhen-xu-2026-2)

## Evidence

### Zhen Xu 2026

Zhen Xu, Xin Guan, Chenxi Shi, Qinhao Chen, Renzhe Yu. (2026). Evaluating 21st-Century Competencies in Postsecondary Curricula with Large Language Models: Performance Benchmarking and Reasoning-Based Prompting Strategies. Journal of Learning Analytics 13(1), 7–30. https://doi.org//10.18608/jla.2026.9127

`q2 · i?` · `design · r2`

Zero-shot benchmark evaluation of four LLMs (GPT-3.5-turbo, GPT-4o, Llama-3-70B, Llama-3-8B) on the 7,600-pair annotated benchmark; the article states models "perform only marginally above random" at five-class granularity.

> "Despite these differences, LLMs overall exhibit limited effectiveness in fine-grained competency analysis compared to humans. In the five-class setting, all models perform only marginally above random, suggesting a shared difficulty in distinguishing among different levels of competency coverage."

### Zhen Xu 2026 (2)

Zhen Xu, Xin Guan, Chenxi Shi, Qinhao Chen, Renzhe Yu. (2026). Evaluating 21st-Century Competencies in Postsecondary Curricula with Large Language Models: Performance Benchmarking and Reasoning-Based Prompting Strategies. Journal of Learning Analytics 13(1), 7–30. https://doi.org//10.18608/jla.2026.9127

`q2 · i?` · `design · r2`

Same zero-shot benchmark at binary granularity: the article prints accuracies of "GPT-3.5-turbo: 72.4%; GPT-4o: 72.9%; Llama3-70B: 71.5%; Llama3-8B: 72.4%".

> "When reduced to a binary classification task, as shown in Table 5, all models achieve accuracies above 70% (GPT-3.5-turbo: 72.4%; GPT-4o: 72.9%; Llama3-70B: 71.5%; Llama3-8B: 72.4%)."

## Discussion


## Related Claims

- [Curricular chain-of-thought prompting improves competency-classification accuracy over zero-shot, with gains concentrated in larger models, while definition-based prompting does not improve performance](curricular-cot-improves-accuracy-larger-models.md) — related
- [Curriculum document type and competency framework significantly predict LLM prediction accuracy, and zero-shot LLMs systematically overestimate competency coverage](llm-accuracy-regression-overestimation-bias.md) — related
- [ChatGPT zero-shot relevance extraction for instruction-quality assessment retrieves mostly irrelevant utterances and overestimates instruction quality](chatgpt-zero-shot-relevance-extraction-unreliable.md) — related
- [AI tools collected and organized a previously unavailable granularity of data, including individual student exchanges and classroom discussion data, to generate actionable recommendations](ai-granular-data-collection-actionable-recommendations.md) — related
- [Gemma and LLaMA produce higher-quality responses than GPT-2 by TIGERSCORE, with accuracy and comprehension gaps remaining](gemma-llama-outperform-gpt2-tigerscore.md) — related
- Agentic frameworks built on GPT-3.5 and GPT-4 show significant performance gains on the HumanEval benchmark over zero-shot baselines — related
- [LLMs perform competently at comparing item difficulty but fall below random chance on comparing item discrimination](llms-below-chance-item-discrimination.md) — related
- [Reviewed studies reported good algorithm accuracy and efficiency for AI in STEM, with performance varying by algorithm and granularity](ai-stem-technological-effects-algorithm-accuracy.md)
- [Prior difficulty collections mostly lack fine-grained classification of student difficulties](prior-difficulty-collections-lack-fine-grained-classification.md) — related
- [Zero-shot GPT-4o difficulty ratings, rescaled and entered in grade-specific regressions, beat a grade-level dummy regressor and correlate strongly with true Rasch difficulties overall, for K-5 math and reading items](direct-llm-estimation-beats-dummy-regressor-k5-items.md) — related
- [In detecting teacher questions with zero-shot GPT-3.5-turbo, chain-of-thought prompting had slightly higher F1 and precision than Self-Ask but slightly lower recall and balanced accuracy](cot-outperforms-self-ask-zero-shot.md) — related
- [Few-shot LLM approaches outperform standalone supervised ML approaches, yet hand-crafted rules remain relevant](few-shot-llm-outperforms-ml-hcr-relevant.md) — related
- [Three-level skill classification provides more informative feedback than binary high/low classification but makes the task harder](three-class-skill-grading-more-informative-than-binary.md) — related
- [Few-shot LLaMA significantly underperforms even the traditional bag of words approach for skill classification](few-shot-llama-underperforms-trained-models.md) — related
- [LLMs outperform a PoS-based baseline and a random baseline on word-level CEFR prediction in OneStopEnglish sentences graded for L2 learners, with the largest gains on ambiguous words](llms-beat-pos-baseline-word-level-cefr.md) — related
- [CLIP-RN50x64 is the best zero-shot model on STEM, outperforming GPT-3.5-Turbo by 5.9 percentage points, but math improves only marginally](clip-best-zero-shot-math-hardest.md) — related
- Zero-shot LLMs struggle to identify lazy thinking classes, and target-segment-only input generally outperforms review-plus-target input — related
- [ChatGPT outperforms InstructGPT by 8.15% on average and both prior LLMs on all four datasets, while GPT-3 performs near random chance](chatgpt-outperforms-instructgpt-gpt3.md) — related
- [A question classification model achieves 87% balanced accuracy distinguishing open-ended from closed-ended interview questions, surpassing the prior 72% state of the art](question-classification-87-balanced-accuracy.md) — related
