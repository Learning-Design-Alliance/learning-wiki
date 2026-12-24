---
type: research-method
id: marking-scheme-responsiveness-index-msri
title: Marking Scheme Responsiveness Index (MSRI)
description: "The MSRI is a novel metric introduced by this study to quantify how much AI-human alignment changes when structured marking criteria are provided, calculated as [(MAD_NMS minus MAD_WMS)/MAD_NMS] x 100%."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
---

# Marking Scheme Responsiveness Index (MSRI)

> **Research Method** · [All research methods](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 2 claims rest on one study

## Description
The MSRI is a novel metric introduced by this study to quantify how much AI-human alignment changes when structured marking criteria are provided, calculated as [(MAD_NMS minus MAD_WMS)/MAD_NMS] x 100%. It was designed to fill a gap because existing automated scoring research "predominantly reports AI-human alignment using single-condition measures such as mean absolute deviation (MAD) or Pearson correlation". The article presents a five-category classification framework from Highly Responsive (> +40%) to Counter-Responsive (< -5%), and states the index "is designed to be both model-agnostic and assessment-context-agnostic", enabling cross-study comparison.

## Accounts
<!-- How each source describes or uses the method -->
- **Marking Scheme Responsiveness Index (MSRI): a novel metric quantifying AI responsiveness to structured marking criteria**: The MSRI is a novel metric introduced by this study to quantify how much AI-human alignment changes when structured marking criteria are provided, calculated as [(MAD_NMS minus MAD_WMS)/MAD_NMS] x 100%. It was designed to fill a gap because existing automated scoring research "predominantly reports AI-human alignment using single-condition measures such as mean absolute deviation (MAD) or Pearson correlation". The article presents a five-category classification framework from Highly Responsive (> +40%) to Counter-Responsive (< -5%), and states the index "is designed to be both model-agnostic and assessment-context-agnostic", enabling cross-study comparison. (Fianko et al. (2026))

### Claims
- [Claude 3.5 gave marks within 5 points of the human examiner on 59.3% of accounting scripts with a marking scheme, against 29.6% without one](../claims/claude-3-5-guided-marking-alignment.md) [+M]
- [GPT-4o's alignment with human examiner marks deteriorated significantly when structured marking schemes were provided](../claims/gpt-4o-counter-responsiveness-marking-schemes.md) [+M]

## Related Research Methods
-

## Key Sources
- Fianko, S. K., Addo, A., Agyemang, K., Gbadago, F. Y., Adjaye-Gyamfi, O., Quartey, O., Agropah, F., Larttey, R., Amoah, N., & Nooni, I. K. (2026). A comparative pilot study of the accuracy consistency and marking scheme responsiveness of AI chatbots and human evaluators in professional accounting assessment. Discover Education. https://doi.org/10.1007/s44217-026-01837-8
