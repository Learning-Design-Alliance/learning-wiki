---
type: claim
title: "GPT-style (decoder-only) models agreed less with human scorers than encoder-based models on short-answer items in a meta-regression of eight studies, though the gap was not reliable in every analysis"
description: "GPT-style (decoder-only) models agreed less with human scorers than encoder-based models on short-answer items in a meta-regression of eight studies, though the gap was not reliable in every analysis"
id: decoder-only-underperforms-encoders-scoring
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

# GPT-style (decoder-only) models agreed less with human scorers than encoder-based models on short-answer items in a meta-regression of eight studies, though the gap was not reliable in every analysis

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · quant-synthesis `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In the main Bayesian model, GPT-style models had lower agreement with human scores than encoder-based models (−0.37 in QWK, 95% credible interval −0.58 to −0.14), but the gap was not reliable in several other specifications, including most of those run after two weaker studies were removed. [→ Michael Hardy 2026](#michael-hardy-2026)

## Evidence

### Michael Hardy 2026

Hardy, M. (2026). Autoscoring Anticlimax: A Meta-analytic Understanding of AI's Short-answer Shortcomings and Wording Weaknesses. arXiv:2603.04820. https://doi.org/10.48550/arXiv.2603.04820

`q2 · i?` · `quant-synthesis · r2`

Meta-regression of 890 human-machine agreement values (quadratic weighted kappa, QWK) from eight studies that used pretrained language models to score the same 10 short-answer items written by school students (the ASAP-SAS dataset). The Bayesian estimate for GPT-style models was −0.37 (95% credible interval −0.58 to −0.14). The matching non-Bayesian model gave −0.14 (−0.31 to 0.04). With two studies removed (490 values), estimates ran from −0.14 to −0.28, and only one of nine models, at −0.28 (−0.48 to −0.05), had an interval that excluded zero. The comparison is between published implementations, many of the GPT-style ones prompted rather than fine-tuned, and the author says only the direction of the estimates, not their size, should be relied on.

> "The gpt coefficient is negative in the Bayesian specification (posterior mean ≈ −0.39, with the 95% credible interval excluding 0 in the provided fit)."

## Discussion


## Related Claims
- [Mid-range degradation is conditioned on task-specific adaptation: it is most severe for few-shot LLMs with few examples, decreases with more task-specific data, and is mildest for the fine-tuned encoder](task-specific-adaptation-conditions-mid-range-degradation.md) — related
- [LLMs cannot effectively perform in-context learning for short answer scoring, but cross-prompt pre-finetuning substantially boosts their zero-shot performance](llm-icl-insufficient-prefinetuning-boosts-zero-shot.md) — related
- [How well human raters agreed on a short-answer item showed no reliable association with how well language models scored it, while reading items were scored less accurately than science items](human-difficulty-does-not-predict-llm-difficulty.md) — related
- [The accuracy of language models at scoring short answers varied from item to item, and the pattern differed across studies and training approaches](item-implementation-instability-scoring.md) — related
- [Meaning-dependent (reading) short-answer items reliably lower LLM agreement with human raters compared with more fact-based science items](meaning-dependence-lowers-llm-scoring-agreement.md) — related
- [Agreement with human coding of student essays depended on the language model: Claude Sonnet 4 had the lowest error and bias, and GPT 4.1 Mini did worst on every measure](llm-choice-affects-human-ai-coding-correspondence.md) — related
- [A Model-Written Yes/No Checklist Agrees Less With Human Raters on Short Answers](a-model-written-checklist-agrees-less-with-human-raters-on-short-answers.md) — related
