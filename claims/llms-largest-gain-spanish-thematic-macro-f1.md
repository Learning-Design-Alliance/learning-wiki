---
type: claim
title: Under the fixed protocol, hosted LLMs produce the largest gain on Spanish thematic classification, with thematic macro F1 rising from 0.46 (TF-IDF) to roughly 0.82-0.86 for the two hosted LLMs
description: Under the fixed protocol, hosted LLMs produce the largest gain on Spanish thematic classification, with thematic macro F1 rising from 0.46 (TF-IDF) to roughly 0.82-0.86 for the two hosted LLMs
id: llms-largest-gain-spanish-thematic-macro-f1
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: esteban-u-vega-barajas-2026
    resource: "https://doi.org/10.48550/arxiv.2607.11873"
    title: "Esteban U. Vega Barajas. (2026). A Durability and Cross-Language Transfer Benchmark for a Validated Teaching-Feedback Classification Protocol. https://arxiv.org/abs/2607.11873 [doi:10.48550/arxiv.2607.11873](https://doi.org/10.48550/arxiv.2607.11873)"
    author: Esteban U. Vega Barajas
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Under the fixed protocol, hosted LLMs produce the largest gain on Spanish thematic classification, with thematic macro F1 rising from 0.46 (TF-IDF) to roughly 0.82-0.86 for the two hosted LLMs

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On the 233-comment Spanish held-out set, hosted LLM arms reach thematic macro F1 of roughly 0.82-0.86 versus 0.46 for TF-IDF and about 0.68 for frozen encoders. [→ Esteban U. Vega Barajas 2026](#esteban-u-vega-barajas-2026)

## Evidence

### Esteban U. Vega Barajas 2026

Esteban U. Vega Barajas. (2026). A Durability and Cross-Language Transfer Benchmark for a Validated Teaching-Feedback Classification Protocol. https://arxiv.org/abs/2607.11873 [doi:10.48550/arxiv.2607.11873](https://doi.org/10.48550/arxiv.2607.11873)

`q2 · i?` · `design · r2`

Descriptive comparison across arms on the unified 233-comment Spanish held-out split (seed 20260616), all arms sharing the identical labeled subset, guide, and held-out set. The article reports the thematic macro F1 jump "from 0.46 for TF-IDF to about 0.68 for BETO and the encoder, then to roughly 0.82 to 0.86"; no significance is claimed.

> "The largest single jump is in thematic macro F1: it rises from 0.46 for TF-IDF to about 0.68 for BETO and the encoder, then to roughly 0.82 to 0.86 for the two hosted LLMs."

## Discussion


## Related Claims
- [Sentiment classification transfers to English under the unchanged protocol, with a frozen multilingual encoder the strongest arm at wF1 0.73 and LLMs matching it only with few-shot prompting](english-sentiment-transfer-encoder-strongest.md) — related
- [The frozen BETO-2019 design and the modern e5-base encoder are numerically close on Spanish, with no descriptive separation on either task](frozen-beto-and-e5-no-descriptive-separation.md) — related
- [The small open-weights Qwen2.5-1.5B model is the weakest arm in both languages, with Spanish thematic weighted F1 of 0.31 zero-shot rising to 0.63 with few-shot](qwen-15b-weakest-arm-fewshot-recovers.md) — related
- [On Spanish sentiment, the 2026 frontier model shows no advantage over the cheap model, with Haiku zero-shot at 0.923 versus Opus zero-shot at 0.884 and the head-to-head McNemar favoring Haiku](frontier-no-spanish-sentiment-advantage-over-cheap.md) — related
- [Self-hosted open-weight LLMs offer privacy, reproducibility, and environmental advantages over commercial LLM interfaces in educational ITSs](self-hosted-llm-advantages-education.md) — related
- [State-of-the-art embedding-based keyphrase models degrade on lecture slides while TF-IDF generalizes better to them](embedding-keyphrase-models-degrade-lecture-slides.md) — related
- [Sentence-opener-based classification of collaborative skill was imperfect, and connecting openers with closers improved classification](sentence-opener-classification-accuracy.md) — related
- [LLM classification performance is high on simple educational tasks but drops on complex ones](llm-classification-performance-varies-task-complexity.md) — related
