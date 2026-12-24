---
type: claim
title: "With a simulated student, tutor turns that revealed the answer were followed by less independent student work on all three tutor models tested"
description: "With a simulated student, tutor turns that revealed the answer were followed by less independent student work on all three tutor models tested"
id: leakage-reduces-next-turn-independence-all-bases
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: shuyi-fan-2026
    resource: "https://doi.org/10.48550/arxiv.2607.28128"
    title: "Shuyi Fan, Boyuan Deng, Mengyu Xu, Jiale Liu, Hongyang Zhang, Qiaoxin Yang, Chongyang Gao. (2026). Rethinking LLM-Judged Helpfulness as a Pedagogy Signal: A Pre-Registered Audit Across Tutor Models. arXiv. https://arxiv.org/abs/2607.28128 [doi:10.48550/arxiv.2607.28128](https://doi.org/10.48550/arxiv.2607.28128)"
    author: Shuyi Fan, Boyuan Deng, Mengyu Xu, Jiale Liu, Hongyang Zhang, Qiaoxin Yang, Chongyang Gao
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# With a simulated student, tutor turns that revealed the answer were followed by less independent student work on all three tutor models tested

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Leakage predicted less independent work by the simulated student on every base, with pooled coefficients from −0.386 to −0.592, all p<10−11. [→ Shuyi Fan 2026](#shuyi-fan-2026)

## Evidence

### Shuyi Fan 2026

Shuyi Fan, Boyuan Deng, Mengyu Xu, Jiale Liu, Hongyang Zhang, Qiaoxin Yang, Chongyang Gao. (2026). Rethinking LLM-Judged Helpfulness as a Pedagogy Signal: A Pre-Registered Audit Across Tutor Models. arXiv. https://arxiv.org/abs/2607.28128 [doi:10.48550/arxiv.2607.28128](https://doi.org/10.48550/arxiv.2607.28128)

`q2 · i?` · `causal · r2`

Deterministic process analysis across the three tutor bases (358, 379, and 442 answer-phase tutor turns), using string-match leakage detection and a reasoning detector; a replicate-clustered sensitivity analysis yielded comparable estimates on all three bases (all p≤.006). The student was a deliberately weak language model, not a person, and leakage was not randomised, so this is an association.

> "Leakage predicted less independent student work on every base (βfrom −0.386to−0.592, allp<10 −11; Table 2b)."

## Discussion


## Related Claims
- [With a simulated student, tutor turns that leaked the answer were rated more helpful by an LLM judge and were followed by less independent student work, on the primary tutor model](per-turn-leakage-coupling-primary-base.md) — a narrower finding that bears on this claim
- [Single-turn tutors disclose answers pervasively while challenge scores are near zero across every model and subject](single-turn-answer-disclosure-challenge-near-zero.md) — related
- [The leakage manipulation fires: ConvTutor leaks far more than PedTutor on the primary base, while probe accuracy saturates and cannot distinguish conditions](leakage-manipulation-check-probe-ceiling.md) — related
