---
type: claim
title: "How well human raters agreed on a short-answer item showed no reliable association with how well language models scored it, while reading items were scored less accurately than science items"
description: "How well human raters agreed on a short-answer item showed no reliable association with how well language models scored it, while reading items were scored less accurately than science items"
id: human-difficulty-does-not-predict-llm-difficulty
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

# How well human raters agreed on a short-answer item showed no reliable association with how well language models scored it, while reading items were scored less accurately than science items

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · quant-synthesis `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` No reliable association was detected between human-human agreement on an item and model-human agreement on it (0.00, 95% credible interval −0.27 to 0.28), while reading items had lower model-human agreement than science items (−0.21, −0.37 to −0.03). [→ Michael Hardy 2026](#michael-hardy-2026)

## Evidence

### Michael Hardy 2026

Hardy, M. (2026). Autoscoring Anticlimax: A Meta-analytic Understanding of AI's Short-answer Shortcomings and Wording Weaknesses. arXiv:2603.04820. https://doi.org/10.48550/arXiv.2603.04820

`q2 · i?` · `quant-synthesis · r2`

Meta-regression of 890 human-machine agreement values (quadratic weighted kappa, QWK) from eight studies that used pretrained language models to score the same 10 short-answer items written by school students (the ASAP-SAS dataset). Human-human agreement on an item was not reliably associated with model-human agreement in any specification (Bayesian estimate 0.00, 95% credible interval −0.27 to 0.28); with only 10 items the interval is wide, so an association is not ruled out. Reading items had lower agreement than science items in every specification (Bayesian estimate −0.21, −0.37 to −0.03). One reading item on character traits had the highest human agreement and was the hardest for the models.

> "A central and practically important null result is that QWKhum (humqwk) is not reliably associated with LLM QWK in any parameterization, including the Bayesian model (posterior mean near 0 with wide uncertainty)."

## Discussion


## Related Claims
- [Meaning-dependent (reading) short-answer items reliably lower LLM agreement with human raters compared with more fact-based science items](meaning-dependence-lowers-llm-scoring-agreement.md) — related
- [GPT-style (decoder-only) models agreed less with human scorers than encoder-based models on short-answer items in a meta-regression of eight studies, though the gap was not reliable in every analysis](decoder-only-underperforms-encoders-scoring.md) — related
- [Fine-tuning several pre-trained LLMs with class balancing, data augmentation, and tailored input modification reaches near human-level automated scoring accuracy on most extended-response mathematics assessment items](fine-tuned-llms-near-human-math-scoring.md) — related
- [LLM Short-Answer Graders Agree With One Human Rater More, and the Other Less, Than the Two Raters Agree With Each Other](llm-short-answer-graders-can-reach-human-rater-agreement.md) — related
- [The accuracy of language models at scoring short answers varied from item to item, and the pattern differed across studies and training approaches](item-implementation-instability-scoring.md) — related
