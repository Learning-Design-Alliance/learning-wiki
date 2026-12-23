---
type: claim
title: LLM prediction and generation performance is reliable for essay scoring, short-answer grading, and content generation
description: LLM prediction and generation performance is reliable for essay scoring, short-answer grading, and content generation
id: llm-prediction-generation-performance-reliable
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-13
evidence_strength: moderate
newest_evidence: 2023
recheck_by: 2026
sources:
  - id: yan-et-al-2023
    resource: "https://arxiv.org/abs/2303.13379"
    title: "Lixiang Yan, Lele Sha, Linxuan Zhao, Yuheng Li, Roberto Martinez-Maldonado, Guanliang Chen, Xinyu Li, Yueqiao Jin, Dragan Gašević. (2023). Practical and Ethical Challenges of Large Language Models in Education: A Systematic Scoping Review. arXiv preprint. https://arxiv.org/abs/2303.13379"
    author: Lixiang Yan, Lele Sha, Linxuan Zhao, Yuheng Li, Roberto Martinez-Maldonado, Guanliang Chen, Xinyu Li, Yueqiao Jin, Dragan Gašević
    q: 3
    i: "?"
    kind: review
    rigour: 3
  - id: yan-et-al-2023-2
    resource: "https://arxiv.org/abs/2303.13379"
    title: "Lixiang Yan, Lele Sha, Linxuan Zhao, Yuheng Li, Roberto Martinez-Maldonado, Guanliang Chen, Xinyu Li, Yueqiao Jin, Dragan Gašević. (2023). Practical and Ethical Challenges of Large Language Models in Education: A Systematic Scoping Review. arXiv preprint. https://arxiv.org/abs/2303.13379"
    author: Lixiang Yan, Lele Sha, Linxuan Zhao, Yuheng Li, Roberto Martinez-Maldonado, Guanliang Chen, Xinyu Li, Yueqiao Jin, Dragan Gašević
    q: 3
    i: "?"
    kind: review
    rigour: 2
---

# LLM prediction and generation performance is reliable for essay scoring, short-answer grading, and content generation

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · review `r2`–`r3` · `q3`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person · recheck by 2026: tool and model accuracy changes quickly

## Subclaims
`q3 i?` LLM-based essay scoring achieved quadratic weighted kappa of 0.80–0.94 against human raters, and short-answer grading correlated 0.75–0.82 with human ratings. [→ Yan et al. 2023](#yan-et-al-2023)
`q3 i?` Generation tasks showed high performance, e.g., F1 of 0.92 for MCQ generation and Codex resolving 81% of advanced mathematics problems. [→ Yan et al. 2023 (2)](#yan-et-al-2023-2)

## Evidence

### Yan et al. 2023

Lixiang Yan, Lele Sha, Linxuan Zhao, Yuheng Li, Roberto Martinez-Maldonado, Guanliang Chen, Xinyu Li, Yueqiao Jin, Dragan Gašević. (2023). Practical and Ethical Challenges of Large Language Models in Education: A Systematic Scoping Review. arXiv preprint. https://arxiv.org/abs/2303.13379

`q3 · i?` · `review · r3`

Review synthesis of prediction-task performance. Automatic short-answer grading was "highly correlated with human ratings (Pearson's correlation between 0.75 to 0.82)"; other studies reported 0.80 and 0.81 QWK in essay scoring.

> "LLMs-based innovations have achieved high scores of quadratic weighted kappa (QWK) in essay scoring, speciﬁcally for oﬀ-topic (QWK = 0.80), gibberish (QWK = 0.80), and paraphrased answers (QWK = 0.94), indicating substantial to almost perfect agreements with human raters"

### Yan et al. 2023 (2)

Lixiang Yan, Lele Sha, Linxuan Zhao, Yuheng Li, Roberto Martinez-Maldonado, Guanliang Chen, Xinyu Li, Yueqiao Jin, Dragan Gašević. (2023). Practical and Ethical Challenges of Large Language Models in Education: A Systematic Scoping Review. arXiv preprint. https://arxiv.org/abs/2303.13379

`q3 · i?` · `review · r2`

Review synthesis of generation-task performance. Codex generated sensible novel programming exercises around three out of four times with 67% accurate code explanation; BERT-generated summaries and dialogues were indistinguishable from human-generated ones in reviewed studies.

> "LLMs-based innovations have achieved an F1 score of 0.92 for generating MCQs with single-word answers (Kumar et al., 2022). Educational technologies developed by ﬁne-tuning Codex also demonstrated the capability of resolving 81% of the advanced mathematics problems (Drori et al., 2022)."

## Discussion


## Related Claims
- [GPT-4 achieved almost perfect inter-rater reliability with faculty after three iterations of rubric engineering on three of four medical school OEQ questions](gpt4-almost-perfect-irr-after-rubric-engineering.md) — a narrower finding that bears on this claim
- [Scaffolded COT prompting brings GPT-3.5 grading agreement with human raters to 70%-80%, comparable to agreement between two human raters](scaffolded-cot-human-level-agreement-gpt35-grading.md) — related
- [LLM Short-Answer Graders Agree With One Human Rater More, and the Other Less, Than the Two Raters Agree With Each Other](llm-short-answer-graders-can-reach-human-rater-agreement.md) — related
- [NLP models in LA studies typically reach moderate agreement (mean Cohen's kappa 0.54) and mean accuracy 0.79, with deep learning models outperforming others in most studies from 2021 onward](nlp-la-performance-kappa-accuracy-benchmarks.md) — a broader claim this one bears on
- [Human inter-rater agreement for FRISCO essay scoring was reliable, with mean kappa 0.78–0.84 and percentage of agreement above 75% in all six dimensions](frisco-rater-agreement-reliable.md) — related
- [An LLM-based AI Evaluator agrees with expert human raters on collaboration transcripts at a level similar to inter-expert agreement](llm-evaluator-agreement-matches-expert-raters.md) — related
- [Human Graders of Open-Ended Work Agree With Each Other Less Than Treating One Grade as Ground Truth Implies](human-graders-agree-less-than-single-grade-ground-truth-implies.md) — related
- [LLM marking agrees with human markers on only about half of graded Physics answers, and assigns higher, less variable normalized scores than humans](llm-marking-concordance-with-humans-about-half.md) — reports the opposite
- [LLM-generated scores show moderate agreement (pooled QWK = .572) with human ratings on TOEFL11 essays](pooled-qwk-0572-toefl11-llm-aes.md) — related
