---
type: claim
title: "Mistral-7B classifiers of news-comment types reached at least 0.75 accuracy and 0.71 F1-score per category on the examples used to tune their prompts"
description: "Mistral-7B classifiers of news-comment types reached at least 0.75 accuracy and 0.71 F1-score per category on the examples used to tune their prompts"
id: conewsreader-binary-classifier-accuracy-f1
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: weak
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: kangyu-yuan-2026
    resource: "https://arxiv.org/abs/2604.27905"
    title: "Kangyu Yuan, Guanzheng Chen, Sizhe Liang, Hehai Lin, Qingyu Guo, Dingdong Liu, Xiaojuan Ma, and Zhenhui Peng. (2026). CoNewsReader: Supporting Comprehensive Understanding and Raising Critical Thoughts on Social Media News Through Comments. https://arxiv.org/abs/2604.27905"
    author: Kangyu Yuan, Guanzheng Chen, Sizhe Liang, Hehai Lin, Qingyu Guo, Dingdong Liu, Xiaojuan Ma, and Zhenhui Peng
    q: 2
    i: "?"
    kind: design
    rigour: 3
---

# Mistral-7B classifiers of news-comment types reached at least 0.75 accuracy and 0.71 F1-score per category on the examples used to tune their prompts

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r3` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` After repeated prompt revision, each category's binary classifier reached at least 0.75 accuracy and 0.71 F1-score on 20 examples per label drawn from 240 coded comments; the same examples guided the revisions, and no held-out test is reported. [→ Kangyu Yuan 2026](#kangyu-yuan-2026)

## Evidence

### Kangyu Yuan 2026

Kangyu Yuan, Guanzheng Chen, Sizhe Liang, Hehai Lin, Qingyu Guo, Dingdong Liu, Xiaojuan Ma, and Zhenhui Peng. (2026). CoNewsReader: Supporting Comprehensive Understanding and Raising Critical Thoughts on Social Media News Through Comments. https://arxiv.org/abs/2604.27905

`q2 · i?` · `design · r3`

Technical evaluation of the LLM prompt-learning classifiers, one per comment category, prompted with a few in-context examples and checked on 20 examples per label selected from 240 researcher-coded comments. The iterative prototyping loop stopped "with at least 0.75 in accuracy and 0.71 in F1-score for each category"; no statistical tests are reported.

> "We repeated this process until the prompt
achieved a usable performance, with at least 0.75 in accuracy and 0.71 in F1-score for each category."

## Discussion


## Related Claims
- [GPT-4o and GPT-5.2 achieve higher accuracy and more fully correct answers on university IVDA multiple-choice questions than the smaller Mistral-7B and DeepSeek-R1 models](gpt-models-outperform-smaller-llms-on-ivda-mcqs.md) — related
- [A fine-tuned RoBERTa-base classifier labels comment sentences as critique, suggestion, or rationale with 0.83 accuracy and 0.83 weighted F1, outperforming BERT, ALBERT, and DistilBERT](roberta-feedback-sentence-classifier.md) — related
- [Larger Llama Guard models outperform smaller ones on education-prompt classification, with the 8B model best in accuracy, recall, and F1](llama-guard-scaling-trend-education-classification.md) — related
- [Only two EduBehaviors configurations reach macro-F1 comparable to the fine-tuned RoBERTa encoder (0.76) trained on expert-labelled TalkMoves data](edubehaviors-underperforms-finetuned-encoder.md) — related
- [CoNewsReader yields more comprehensive comprehension and more focused, diverse, logical, and solid critical reflections than a Twitter-like baseline](conewsreader-outperforms-baseline-cnr.md) — related
