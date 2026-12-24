---
type: claim
title: Cognitive forcing functions significantly reduced overreliance on AI compared to simple explainable AI approaches when AI predictions were incorrect
description: Cognitive forcing functions significantly reduced overreliance on AI compared to simple explainable AI approaches when AI predictions were incorrect
id: cognitive-forcing-reduces-overreliance-on-ai
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-13
evidence_strength: moderate
sources:
  - id: buçinca-et-al-2021
    title: Buçinca et al. 2021
    q: 3
    i: 1
    kind: causal
    rigour: 2
  - id: buçinca-et-al-2021-2
    title: Buçinca et al. 2021 (2)
    q: 3
    i: 1
    kind: causal
    rigour: 2
---

# Cognitive forcing functions significantly reduced overreliance on AI compared to simple explainable AI approaches when AI predictions were incorrect

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 2 causal `r2` · `q3` · `i1` small
> **Currency** · no dated study recorded · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i1` On incorrect AI predictions, participants in cognitive forcing function conditions overrelied significantly less and made significantly more correct decisions than participants in simple explainable AI conditions for carb source detection (d = .36 for overreliance, d = .66 for correctness). [→ Buçinca et al. 2021](#bucinca-et-al-2021)
`q3 i1` Cognitive forcing functions improved objective metrics (overall performance, carb source detection, carb reduction, flavor similarity) significantly more than simple explainable AI when AI predictions were incorrect. [→ Buçinca et al. 2021 (2)](#bucinca-et-al-2021-2)

## Evidence

### Buçinca et al. 2021

Zana Buçinca, Maja Barbara Malaya, and Krzysztof Z. Gajos. 2021. To Trust or to Think: Cognitive Forcing Functions Can Reduce Overreliance on AI in AI-assisted Decision-making. Proc. ACM Hum.-Comput. Interact. 5, CSCW1, Article 188. https://doi.org/10.1145/3449287

`q3 · i1` · `causal · r2`

Mixed between- and within-subjects experiment (N=199) on MTurk with a nutrition ingredient-replacement task and a simulated AI (75% accuracy). On incorrect AI predictions, carb source detection overreliance was 0.48 (CFF) vs 0.64 (SXAI), d = .36, p = .003; correctness 0.27 vs 0.08, d = .66, p < .0001. Participants "overrelied significantly less and made significantly more correct decisions" in CFF conditions.

> "participants in cognitive forcing functions overrelied significantly less and made significantly more correct decisions than participants in simple explainable AI"

### Buçinca et al. 2021 (2)

Zana Buçinca, Maja Barbara Malaya, and Krzysztof Z. Gajos. 2021. To Trust or to Think: Cognitive Forcing Functions Can Reduce Overreliance on AI in AI-assisted Decision-making. Proc. ACM Hum.-Comput. Interact. 5, CSCW1, Article 188. https://doi.org/10.1145/3449287

`q3 · i1` · `causal · r2`

ANOVA on incorrect-prediction instances showed CFF outperformed SXAI on all four objective measures: overall performance d = .37, carb source detection d = .66, carb reduction d = .53, flavor similarity d = .53, all p < .0001. "Cognitive forcing functions improved the objective metrics" significantly more than SXAI.

> "cognitive forcing functions improved the objective metrics (i.e., overall performance, carb source detection performance, carb reduction and flavor similarity) significantly more compared to simple explainable AI"

## Discussion


## Related Claims
- [Cognitive forcing functions did not improve overall human+AI team performance compared to simple explainable AI across all task instances](cognitive-forcing-no-overall-performance-gain.md) — related
- [Cognitive forcing interventions benefited participants high in Need for Cognition more than those low in Need for Cognition, creating intervention-generated inequalities](nfc-moderates-cognitive-forcing-effectiveness.md) — related
- [Participants who trusted and preferred the AI interface more made fewer correct decisions when the AI was wrong, which the authors read as a trade-off between acceptability and effectiveness](acceptability-effectiveness-tradeoff-cognitive-forcing.md) — related
- [Reflection produced selective rather than blanket rejection of AI: alignment with correct advice stayed high while alignment with incorrect advice dropped](reflection-selective-not-blanket-ai-rejection.md) — related
- [In one experiment, a brief metacognitive reflection prompt reduced acceptance of incorrect AI advice compared with open ChatGPT support alone](reflection-reduces-incorrect-ai-advice-acceptance.md) — related
