---
type: claim
title: "The accuracy of language models at scoring short answers varied from item to item, and the pattern differed across studies and training approaches"
description: "The accuracy of language models at scoring short answers varied from item to item, and the pattern differed across studies and training approaches"
id: item-implementation-instability-scoring
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-01
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: michael-hardy-2026
    resource: "https://doi.org/10.48550/arXiv.2603.04820"
    title: "Hardy, M. (2026). Autoscoring Anticlimax: A Meta-analytic Understanding of AI's Short-answer Shortcomings and Wording Weaknesses. arXiv:2603.04820. https://doi.org/10.48550/arXiv.2603.04820"
    author: Hardy, M.
    q: 2
    i: "?"
    kind: quant-synthesis
    rigour: 2
---

# The accuracy of language models at scoring short answers varied from item to item, and the pattern differed across studies and training approaches

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · quant-synthesis `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Model-human agreement varied by item in ways that differed across studies and training approaches, and for several items this variation was often larger across studies and training approaches than across the models themselves. [→ Michael Hardy 2026](#michael-hardy-2026)

## Evidence

### Michael Hardy 2026

Hardy, M. (2026). Autoscoring Anticlimax: A Meta-analytic Understanding of AI's Short-answer Shortcomings and Wording Weaknesses. arXiv:2603.04820. https://doi.org/10.48550/arXiv.2603.04820

`q2 · i?` · `quant-synthesis · r2`

Meta-regression of 890 human-machine agreement values (quadratic weighted kappa, QWK) from eight studies that used pretrained language models to score the same 10 short-answer items written by school students (the ASAP-SAS dataset). A Bayesian model let each item's agreement vary by model, study and training approach (such as prompting or fine-tuning). The report describes the pattern in words and prints no variance figures for it in the text. It recommends reporting agreement for each item, not only an overall figure.

> "In the Bayesian fit, the study- and training-level item-deviation standard deviations are often larger than the model-level ones for several items, consistent with the idea that dataset construction, annotation design, and fine-tuning/prompting choices can dominate architecture in determining reliability."

## Discussion


## Related Claims
- [GPT-style (decoder-only) models agreed less with human scorers than encoder-based models on short-answer items in a meta-regression of eight studies, though the gap was not reliable in every analysis](decoder-only-underperforms-encoders-scoring.md) — related
- [State interviewees raised three equity concerns about performance-based assessments: perceived lower rigor and tracking, uneven implementation quality, and inequitable or unreliable scoring](equity-concerns-performance-based-assessments.md) — related
- [Substantial within-model output instability was identified, most notably GPT-5.2 in female urology (SD ±22.8%) and anatomy (SD ±14.2%)](llm-output-instability-female-urology-anatomy.md) — related
- [How well human raters agreed on a short-answer item showed no reliable association with how well language models scored it, while reading items were scored less accurately than science items](human-difficulty-does-not-predict-llm-difficulty.md) — related
