---
type: claim
title: LLM classification performance is high on simple educational tasks but drops on complex ones
description: LLM classification performance is high on simple educational tasks but drops on complex ones
id: llm-classification-performance-varies-task-complexity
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
    rigour: 2
  - id: yan-et-al-2023-2
    resource: "https://arxiv.org/abs/2303.13379"
    title: "Lixiang Yan, Lele Sha, Linxuan Zhao, Yuheng Li, Roberto Martinez-Maldonado, Guanliang Chen, Xinyu Li, Yueqiao Jin, Dragan Gašević. (2023). Practical and Ethical Challenges of Large Language Models in Education: A Systematic Scoping Review. arXiv preprint. https://arxiv.org/abs/2303.13379"
    author: Lixiang Yan, Lele Sha, Linxuan Zhao, Yuheng Li, Roberto Martinez-Maldonado, Guanliang Chen, Xinyu Li, Yueqiao Jin, Dragan Gašević
    q: 3
    i: "?"
    kind: review
    rigour: 2
---

# LLM classification performance is high on simple educational tasks but drops on complex ones

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · review `r2` · `q3`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person · recheck by 2026: tool and model accuracy changes quickly

## Subclaims
`q3 i?` Classification F1 scores reach 0.92–0.95 on simple tasks such as topic modelling and sentiment analysis, but fall to around 0.61–0.77 on complex tasks such as confusion detection and short-answer classification. [→ Yan et al. 2023](#yan-et-al-2023)
`q3 i?` Performance decreases for harder classification tasks, e.g., confusion detection around 0.77 F1 and off-task message detection around 0.67 F1. [→ Yan et al. 2023 (2)](#yan-et-al-2023-2)

## Evidence

### Yan et al. 2023

Lixiang Yan, Lele Sha, Linxuan Zhao, Yuheng Li, Roberto Martinez-Maldonado, Guanliang Chen, Xinyu Li, Yueqiao Jin, Dragan Gašević. (2023). Practical and Ethical Challenges of Large Language Models in Education: A Systematic Scoping Review. arXiv preprint. https://arxiv.org/abs/2303.13379

`q3 · i?` · `review · r2`

Review synthesis of reported model performance for classification tasks. The review reports best F1 scores of 0.95 for topic modelling, 0.94 for student feedback sentiment, 0.94 for knowledge graph construction, and 0.92 for educational forum post classification.

> "LLMs-based innovations have shown high performance for simple educational tasks, such as modelling the topics from a list of programming assignments (best F1 = 0.95) (Fonseca et al., 2020), analysing the sentiment of student feedback (best F1 = 0.94) (Truong et al., 2020)"

### Yan et al. 2023 (2)

Lixiang Yan, Lele Sha, Linxuan Zhao, Yuheng Li, Roberto Martinez-Maldonado, Guanliang Chen, Xinyu Li, Yueqiao Jin, Dragan Gašević. (2023). Practical and Ethical Challenges of Large Language Models in Education: A Systematic Scoping Review. arXiv preprint. https://arxiv.org/abs/2303.13379

`q3 · i?` · `review · r2`

Review synthesis of classification performance on complex tasks. Short-answer response classification F1 varied "between 0.61 to 0.82, with the lower performance on out-of-sample questions (best F1 = 0.61)", and argumentative essay classification reached best F1 = 0.66.

> "the F1 scores for detecting student confusion in the course forum (Geller et al., 2021) and students' oﬀ-task messages in game-based collaborative learning (Carpenter et al., 2020) are around 0.77 and 0.67, respectively"

## Discussion


## Related Claims
- [LLMs show robust zero- and few-shot Bloom classification of OOD AI-assisted questions compared with ML and BERT models](llms-robust-ood-bloom-classification.md) — related
- [Sentiment classification transfers to English under the unchanged protocol, with a frozen multilingual encoder the strongest arm at wF1 0.73 and LLMs matching it only with few-shot prompting](english-sentiment-transfer-encoder-strongest.md) — related
- [Under the fixed protocol, hosted LLMs produce the largest gain on Spanish thematic classification, with thematic macro F1 rising from 0.46 (TF-IDF) to roughly 0.82-0.86 for the two hosted LLMs](llms-largest-gain-spanish-thematic-macro-f1.md) — related
- [Core problem-statement metrics show only moderate judge agreement, and multi-class metrics (Bloom level, difficulty) perform poorly](problem-statement-metrics-moderate-categorical-poor.md) — related
