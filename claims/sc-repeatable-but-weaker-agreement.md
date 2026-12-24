---
type: claim
title: "Self-Consistency is the most reproducible strategy across repeated runs yet agrees less with teacher mean scores than Fs+CoT does (ICC (2,1) = 0.537 against 0.657)"
description: "Self-Consistency is the most reproducible strategy across repeated runs yet agrees less with teacher mean scores than Fs+CoT does (ICC (2,1) = 0.537 against 0.657)"
id: sc-repeatable-but-weaker-agreement
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: baicheng-lin-2026
    resource: "https://doi.org/10.48550/arxiv.2608.01783"
    title: "Baicheng Lin, Lingxi Jin, and Kyung-Seok Min. (2026). Comparative Validation of GPT-4o-mini and Teacher Mean Scores for Automated Scoring of Music Analysis Responses: Single-Pass Deployment, Repeatability, and Strategy-Specific Bias. arXiv preprint. https://arxiv.org/abs/2608.01783 [doi:10.48550/arxiv.2608.01783](https://doi.org/10.48550/arxiv.2608.01783)"
    author: Baicheng Lin, Lingxi Jin, and Kyung-Seok Min
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Self-Consistency is the most reproducible strategy across repeated runs yet agrees less with teacher mean scores than Fs+CoT does (ICC (2,1) = 0.537 against 0.657)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` SC produced highly stable scores across three runs (total-score intra-LLM ICC (2,1) = 0.990, mean within-response SD = 0.098) while its agreement with teacher mean scores remained weaker than that of Fs+CoT (ICC (2,1) = 0.537 against 0.657). [→ Baicheng Lin 2026](#baicheng-lin-2026)

## Evidence

### Baicheng Lin 2026

Baicheng Lin, Lingxi Jin, and Kyung-Seok Min. (2026). Comparative Validation of GPT-4o-mini and Teacher Mean Scores for Automated Scoring of Music Analysis Responses: Single-Pass Deployment, Repeatability, and Strategy-Specific Bias. arXiv preprint. https://arxiv.org/abs/2608.01783 [doi:10.48550/arxiv.2608.01783](https://doi.org/10.48550/arxiv.2608.01783)

`q2 · i?` · `causal · r2`

Abstract-reported result substantiated in Results Tables 1 and 4: SC total-score intra-LLM ICC (2,1) was 0.990 with mean within-response SD 0.098, yet teacher agreement ICC (2,1) was 0.537. The article states "SC showed weaker agreement with teacher mean scores (ICC (2,1) = 0.537), despite stable scores."

> "SC showed weaker agreement with teacher mean scores (ICC (2,1) = 0.537), despite stable scores."

## Discussion

## Related Claims

- [LLM-based essay grading is not fully reproducible: repeated ChatGPT sessions on the same submissions show only moderate consistency (Krippendorff's alpha 0.625)](llm-grading-session-variability-limited-reproducibility.md) — the general claim this finding bears on, with the studies behind it
- [Under single-pass deployment, Fs+CoT prompting yields the strongest agreement with teacher mean scores for music-analysis essay scoring (r = 0.795, ICC (2,1) = 0.657)](fscot-strongest-teacher-agreement-run1.md) — related
- [Prompting strategies produce distinct directional bias profiles: Fs+CoT under-scores (bias = -1.730), RAG over-scores (bias = 1.787), and SC shows minimal directional bias (bias = -0.083)](strategy-specific-bias-profiles.md) — related
- [Substantial within-model output instability was identified, most notably GPT-5.2 in female urology (SD ±22.8%) and anatomy (SD ±14.2%)](llm-output-instability-female-urology-anatomy.md) — related
