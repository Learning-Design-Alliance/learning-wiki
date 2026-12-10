---
type: claim
title: Where labelled training data is limited, adding hand-crafted features improves the performance of neural text evaluation models
description: Where labelled training data is limited, adding hand-crafted features improves the performance of neural text evaluation models
id: handcrafted-features-improve-neural-low-resource
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-28
evidence_strength: weak
newest_evidence: 2023
recheck_by: 2026
sources:
  - id: xiaoyu-bai-manfred-stede-2023
    resource: "https://doi.org/10.1007/s40593-022-00323-0"
    title: "Xiaoyu Bai · Manfred Stede. (2023). A Survey of Current Machine Learning Approaches to Student Free-Text Evaluation for Intelligent Tutoring. International Journal of Artificial Intelligence in Education (2023) 33:994–1032. https://doi.org/10.1007/s40593-022-00323-0"
    author: Xiaoyu Bai · Manfred Stede
    q: 2
    i: "?"
    kind: review
    rigour: 2
---

# Where labelled training data is limited, adding hand-crafted features improves the performance of neural text evaluation models

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · review `r2` · `q2`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person · recheck by 2026: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Nadeem et al. (2019) found that particularly where labelled training data is limited, adding hand-crafted features improves neural model performance. [→ Xiaoyu Bai · Manfred Stede 2023](#xiaoyu-bai-manfred-stede-2023)

## Evidence

### Xiaoyu Bai · Manfred Stede 2023

Xiaoyu Bai · Manfred Stede. (2023). A Survey of Current Machine Learning Approaches to Student Free-Text Evaluation for Intelligent Tutoring. International Journal of Artificial Intelligence in Education (2023) 33:994–1032. https://doi.org/10.1007/s40593-022-00323-0

`q2 · i?` · `review · r2`

The survey reports Nadeem et al. (2019)'s finding in the context of hybrid neural and feature-based approaches to essay scoring; Nadeem et al. also used contextualised word embeddings from a static BERT model to initialise their LSTM-based architecture. No effect size is printed.

> "Nadeem et al. ( 2019) found that particularly where labelled training data is limited, adding hand-crafted features improve the performance of neural models."

## Discussion


## Related Claims
- [Feature-based short-answer scoring systems may be less susceptible to certain student gaming attempts than end-to-end neural models](feature-based-asas-less-gaming-susceptible.md) — related
- [Holistic scoring of German university students' essays posed significant challenges to both a neural model and an SVM with n-gram features](german-essay-scoring-challenges-both-models.md) — related
- [Concatenating hand-crafted linguistic features with neural essay representations significantly increases essay scoring performance](hybrid-features-boost-essay-scoring.md) — related
- [A fine-tuned SBERT Transformer SAG model for German approximates but does not beat hand-crafted feature-based models in unseen-question evaluation](german-transformer-sag-approximates-feature-models.md) — related
- [Almost all neural network models benefit from adding handcrafted wLDA and online dialogue features](handcrafted-features-improve-neural-argument-classifiers.md) — a narrower finding that bears on this claim
- [Adding n-gram features significantly improved the hedge classifier, but tutoring moves and nonverbal features did not](ngrams-help-tutoring-moves-nonverbal-do-not.md) — a narrower finding that bears on this claim
- [Automated CTA transcript parsing requires understanding long-range context in conversational text, and its labeled data is limited and indirect](cta-parsing-long-range-context-low-resource-challenges.md) — a narrower finding that bears on this claim
