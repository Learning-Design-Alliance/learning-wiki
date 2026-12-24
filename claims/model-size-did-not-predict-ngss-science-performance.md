---
type: claim
title: "Two open-weight language models of 20 and 30 billion parameters answered secondary science questions more accurately than a 70-billion-parameter model, though the two smallest models scored lowest"
description: "Two open-weight language models of 20 and 30 billion parameters answered secondary science questions more accurately than a 70-billion-parameter model, though the two smallest models scored lowest"
id: model-size-did-not-predict-ngss-science-performance
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: schroeder-2026
    resource: "https://doi.org/10.48550/arXiv.2609.32020"
    title: "Schroeder, N. L., Ambarwati, Y. E., Zhang, Y., & Zhai, C. (2026). A Benchmark for LLM's Understanding of Middle School and High School Science Topics. arXiv. https://doi.org/10.48550/arXiv.2609.32020"
    author: "Schroeder, N. L., Ambarwati, Y. E., Zhang, Y., & Zhai, C."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Two open-weight language models of 20 and 30 billion parameters answered secondary science questions more accurately than a 70-billion-parameter model, though the two smallest models scored lowest

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On two sets of NGSS-aligned questions (1,078 middle school, 1,150 high school), OSS-20b (0.94 and 0.96 correct on the first run) and Nemotron 3 Nano 30b (0.97 on both) scored above Llama 3.3 70b (0.93 on both). The largest model, OSS 120b, ranked first (0.98 on both), and the two 8-billion-parameter models ranked last (0.78 to 0.83). [→ Schroeder 2026](#schroeder-2026)

## Evidence

### Schroeder 2026

Schroeder, N. L., Ambarwati, Y. E., Zhang, Y., & Zhai, C. (2026). A Benchmark for LLM's Understanding of Middle School and High School Science Topics. arXiv. https://doi.org/10.48550/arXiv.2609.32020

`q2 · i?` · `design · r2`

Nine open-weight models answered every question three times with the same prompt; another language model marked the answers. Seven of the nine scored above 0.90 on both sets on the first run. Taking the majority vote of three runs raised scores by 1 to 5 percentage points. Nemotron 3 Nano 30b scored significantly better than OSS-20b on the middle school set, with no significant difference detected on the high school set (McNemar tests, Holm-Bonferroni corrected). The authors conclude "model size did not correspond to higher scores in secondary science and model choice matters", but tested no overall relation between size and score. The questions were model-written and mostly easy for the models, and OSS 120b was one of the three judges that decided which questions stayed in, so its first place should be read with care. The study measured answering questions, not teaching.

> "In our results, OSS-20b and Nemotron 3 Nano 30b a3 scored quite well across all metrics, outperforming models significantly larger than themselves."

## Discussion


## Related Claims
- [CDPK performance scales with model size, with a sharp Pareto-frontier drop-off below around 8B parameters](cdpk-scales-with-model-size-dropoff-below-8b.md) — reports the opposite
- [One former science teacher judged 98.3% of 240 sampled AI-written science questions aligned with their intended NGSS standards and found no wrong reference answers](human-review-983-percent-ngss-alignment.md) — related
