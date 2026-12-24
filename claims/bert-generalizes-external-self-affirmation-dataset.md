---
type: claim
title: The fine-tuned BERT model generalizes to an external dataset collected by a different research team, maintaining almost perfect agreement with human coders
description: The fine-tuned BERT model generalizes to an external dataset collected by a different research team, maintaining almost perfect agreement with human coders
id: bert-generalizes-external-self-affirmation-dataset
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-09
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-10-20
recheck_by: 2029
sources:
  - id: ye-2026
    resource: "https://eric.ed.gov/?id=EJ1506380"
    title: "Ye, C., Borman, T. H., & Borman, G. D. (2026). Automating Self-Affirmation Essay Coding: Fine-Tuned BERT Performance Comparable to Human Coders and Comparison with GPT-4. Journal of Educational Data Mining, Volume 18, No 1. https://eric.ed.gov/?id=EJ1506380"
    author: "Ye, C., Borman, T. H., & Borman, G. D."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# The fine-tuned BERT model generalizes to an external dataset collected by a different research team, maintaining almost perfect agreement with human coders

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · checked against its sources 2026-10-20 (automated, 1 of 1 entry) · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly
> **Evidence quality** · No study behind this claim is a peer-reviewed article with a DOI: it rests on a source with no registered publication record (a web page, book or unpublished report). It is kept because a design page cites it; treat it as a lead to check, not an established finding.

## Subclaims
`q2 i?` On an external dataset of 7th-grade essays from another research team, the model achieved Cohen's Kappa of 0.86 with human coders (n = 150). [→ Ye 2026](#ye-2026)

## Evidence

### Ye 2026

Ye, C., Borman, T. H., & Borman, G. D. (2026). Automating Self-Affirmation Essay Coding: Fine-Tuned BERT Performance Comparable to Human Coders and Comparison with GPT-4. Journal of Educational Data Mining, Volume 18, No 1. https://eric.ed.gov/?id=EJ1506380

`q2 · i?` · `design · r2`

Generalization test applying the fine-tuned model to an external dataset of 4,660 students in 25 schools collected by another organization in 2023-2024, with reliability coding on a stratified random subsample of 150 essays yielding "a Cohen’s Kappa of 0.86".

> "The model achieved a Cohen’s Kappa of 0.86 with human coders  (n = 150) , indicating almost perfect agreement (McHugh, 2012)."

## Discussion


## Related Claims
- [A fine-tuned BERT model classified self-affirmation essays about equally well for stereotype-threatened and non-threatened students, by gender, and by free or reduced-price lunch eligibility](bert-consistent-performance-across-student-subgroups.md) — related
- [A fine-tuned BERT model achieves almost perfect agreement with human coders when classifying student self-affirmation essays, matching human-human reliability](fine-tuned-bert-matches-human-coders-self-affirmation-essays.md) — related
- [NLP models in LA studies typically reach moderate agreement (mean Cohen's kappa 0.54) and mean accuracy 0.79, with deep learning models outperforming others in most studies from 2021 onward](nlp-la-performance-kappa-accuracy-benchmarks.md) — a broader claim this one bears on
- [Transformer-based NLP models achieve automated essay scoring with correlations to human grading exceeding 0.85](bert-essay-scoring-correlation-085.md) — related
- [Fine-tuned LaBSE achieves about 86.5% accuracy classifying all answers as correct or incorrect on a large multilingual dataset](finetuned-labse-86-5-percent-autograding-accuracy.md) — related
- [BERT-based models dominate educational LLM research and typically require manual fine-tuning](bert-dominates-education-llm-studies-fine-tuning.md) — related
- [A fine-tuned BERT model coded 134 student essays for self-affirmation with accuracy of 0.93, against 0.90 for GPT-4 given instructions only and 0.86 for a Naive Bayes classifier; its lead over Naive Bayes was reliable against one human coder but not the other](bert-outperforms-naive-bayes-and-gpt4-essay-coding.md) — related
