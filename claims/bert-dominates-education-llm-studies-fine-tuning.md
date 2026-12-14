---
type: claim
title: BERT-based models dominate educational LLM research and typically require manual fine-tuning
description: BERT-based models dominate educational LLM research and typically require manual fine-tuning
id: bert-dominates-education-llm-studies-fine-tuning
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-13
evidence_strength: moderate
newest_evidence: 2023
sources:
  - id: yan-et-al-2023
    resource: "https://arxiv.org/abs/2303.13379"
    title: "Lixiang Yan, Lele Sha, Linxuan Zhao, Yuheng Li, Roberto Martinez-Maldonado, Guanliang Chen, Xinyu Li, Yueqiao Jin, Dragan Gašević. (2023). Practical and Ethical Challenges of Large Language Models in Education: A Systematic Scoping Review. arXiv preprint. https://arxiv.org/abs/2303.13379"
    author: Lixiang Yan, Lele Sha, Linxuan Zhao, Yuheng Li, Roberto Martinez-Maldonado, Guanliang Chen, Xinyu Li, Yueqiao Jin, Dragan Gašević
    q: 3
    i: "?"
    kind: review
    rigour: 2
---

# BERT-based models dominate educational LLM research and typically require manual fine-tuning

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · review `r2` · `q3`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i?` Of 118 reviewed studies, 109 used BERT and its variations, and 90 of these required manual effort for fine-tuning. [→ Yan et al. 2023](#yan-et-al-2023)

## Evidence

### Yan et al. 2023

Lixiang Yan, Lele Sha, Linxuan Zhao, Yuheng Li, Roberto Martinez-Maldonado, Guanliang Chen, Xinyu Li, Yueqiao Jin, Dragan Gašević. (2023). Practical and Ethical Challenges of Large Language Models in Education: A Systematic Scoping Review. arXiv preprint. https://arxiv.org/abs/2303.13379

`q3 · i?` · `review · r2`

Systematic scoping review synthesis of model usage across the 118 included studies. The review reports BERT-family models were "the most predominant model used in 109 reviewed studies" with fine-tuning required in 90 studies; GPT-2 and GPT-3 were used in five and three studies respectively.

> "BERT and its variations (e.g., RoBERTa, DistilBERT, multilingual BERT, LaBSE, EstBERT, and Sentence-BERT) were the most predominant model used in 109 reviewed studies. However, they often required manual eﬀort for ﬁne-tuning (n=90)."

## Discussion


## Related Claims
- [A fine-tuned BERT model achieves almost perfect agreement with human coders when classifying student self-affirmation essays, matching human-human reliability](fine-tuned-bert-matches-human-coders-self-affirmation-essays.md) — related
- [Fine-tuning BERT-based classifiers on LLM-augmented student-response data outperforms unaugmented training for all tested concepts](llm-augmentation-beats-unaugmented-small-education-data.md) — related
- [Transformer-based NLP models achieve automated essay scoring with correlations to human grading exceeding 0.85](bert-essay-scoring-correlation-085.md) — related
- [The fine-tuned BERT model generalizes to an external dataset collected by a different research team, maintaining almost perfect agreement with human coders](bert-generalizes-external-self-affirmation-dataset.md) — related
- [Fine-tuned GPT-3.5 surpassed fine-tuned BERT in automatic scoring of science written responses, with a statistically significant 9.1% average accuracy increase](finetuned-gpt35-surpasses-bert-science-scoring.md) — related
- [The proposed framework outperforms fine-tuned BERT, Instructor-LM, GPT-4, and RAPT on TeacherEval-2023 across consistency, credibility, calibration, and fairness metrics](llm-teacher-assessment-outperforms-baselines-teachereval.md) — related
- [A non-fine-tuned pre-trained sentiment analysis model achieves moderate agreement with human coders of student open-ended answers](pretrained-sa-moderate-agreement.md) — related
