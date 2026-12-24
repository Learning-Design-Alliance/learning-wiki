---
type: claim
title: A non-fine-tuned pre-trained sentiment analysis model achieves moderate agreement with human coders of student open-ended answers
description: A non-fine-tuned pre-trained sentiment analysis model achieves moderate agreement with human coders of student open-ended answers
id: pretrained-sa-moderate-agreement
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-28
evidence_strength: moderate
newest_evidence: 2023
recheck_by: 2026
sources:
  - id: samuel-falcon-2023
    resource: "https://doi.org/10.1007/s11423-023-10230-3"
    title: "Samuel Falcon, Jaime Leon. (2023). How do teachers engaging messages affect students? A sentiment analysis. Education Tech Research Dev. https://doi.org/10.1007/s11423-023-10230-3"
    author: Samuel Falcon, Jaime Leon
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# A non-fine-tuned pre-trained sentiment analysis model achieves moderate agreement with human coders of student open-ended answers

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person · recheck by 2026: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Human coders and the Microsoft pre-trained model reached 80% average pairwise percent agreement, Cohen's Kappa of 0.51 and Fleiss' Kappa of 0.50 on sentiment labels of student answers. [→ Samuel Falcon 2023](#samuel-falcon-2023)

## Evidence

### Samuel Falcon 2023

Samuel Falcon, Jaime Leon. (2023). How do teachers engaging messages affect students? A sentiment analysis. Education Tech Research Dev. https://doi.org/10.1007/s11423-023-10230-3

`q2 · i?` · `associational · r2`

Reliability check in which two researchers independently classified students' answers by sentiment label and their classifications were compared with the Microsoft model's using ReCal3. The article reports 80% agreement, Cohen's Kappa of 0.51 and Fleiss' Kappa of 0.50.

> "Results showed an average pairwise percent agreement of 80%, which is quite satisfactory. The value observed for the average pairwise Cohen’s Kappa was 0.51 and for the Fleiss’ Kappa was 0.50, which are moderately good results"

## Discussion


## Related Claims
- [NLP models in LA studies typically reach moderate agreement (mean Cohen's kappa 0.54) and mean accuracy 0.79, with deep learning models outperforming others in most studies from 2021 onward](nlp-la-performance-kappa-accuracy-benchmarks.md) — a broader claim this one bears on
- [A fine-tuned BERT model achieves almost perfect agreement with human coders when classifying student self-affirmation essays, matching human-human reliability](fine-tuned-bert-matches-human-coders-self-affirmation-essays.md) — related
- [Back-translation evaluation outperforms LLM-as-a-Judge (code+image) in agreement with human raters across four models](backtranslation-outperforms-llm-judge-diagram-agreement.md) — related
- [Machine learning detects five of eight reflective-writing categories with substantial or almost perfect reliability and three with moderate reliability (Cohen's κ .53–.85)](ml-detects-reflection-categories-kappa-053-085.md) — related
- [Agreement between prompting strategies was moderate to substantial (Cohen's κ 0.518–0.632; Fleiss' κ = 0.571)](moderate-substantial-agreement-prompting-strategies.md) — related
- [The LLM-as-a-judge production scorer achieves substantial agreement with human rater majority vote (Cohen's kappa = 0.746, accuracy 92.3%)](l2-bench-judge-validation-kappa-0746.md) — related
- [BERT-based models dominate educational LLM research and typically require manual fine-tuning](bert-dominates-education-llm-studies-fine-tuning.md) — related
- [A small open-source Llama3 model agreed moderately to substantially with a human coder on the sentiment of pre-extracted student reflection quotes (κ = 0.52 to 0.67)](llama3-substantial-kappa-sentiment-labeling-quotes.md) — related
