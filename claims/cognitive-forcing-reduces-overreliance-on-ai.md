---
type: claim
title: "When AI suggestions were wrong, cognitive forcing functions significantly reduced overreliance compared with simple explainable AI in identifying the main carbohydrate source, but not reliably in the overall decision"
description: "When AI suggestions were wrong, cognitive forcing functions significantly reduced overreliance compared with simple explainable AI in identifying the main carbohydrate source, but not reliably in the overall decision"
id: cognitive-forcing-reduces-overreliance-on-ai
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-13
evidence_strength: moderate
source_checked: 2026-12-24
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

# When AI suggestions were wrong, cognitive forcing functions significantly reduced overreliance compared with simple explainable AI in identifying the main carbohydrate source, but not reliably in the overall decision

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 2 causal `r2` · `q3` · `i1` small
> **Currency** · no dated study recorded · checked against its sources 2026-12-24 (automated, 2 of 2 entries) · not reviewed by a person

## Subclaims
`q3 i1` On incorrect AI predictions, participants in cognitive forcing function conditions overrelied significantly less and made significantly more correct decisions than participants in simple explainable AI conditions for carb source detection (d = .36 for overreliance, d = .66 for correctness). [→ Buçinca et al. 2021](#bucinca-et-al-2021)
`q3 i1` Cognitive forcing functions improved objective metrics (overall performance, carb source detection, carb reduction, flavor similarity) significantly more than simple explainable AI when AI predictions were incorrect. [→ Buçinca et al. 2021 (2)](#bucinca-et-al-2021-2)

## Evidence

### Buçinca et al. 2021

Zana Buçinca, Maja Barbara Malaya, and Krzysztof Z. Gajos. 2021. To Trust or to Think: Cognitive Forcing Functions Can Reduce Overreliance on AI in AI-assisted Decision-making. Proc. ACM Hum.-Comput. Interact. 5, CSCW1, Article 188. https://doi.org/10.1145/3449287

`q3 · i1` · `causal · r2`

Mixed between- and within-subjects experiment (N=199) on MTurk with a nutrition ingredient-replacement task and a simulated AI (75% accuracy). On incorrect AI predictions, carb source detection overreliance was 0.48 (CFF) vs 0.64 (SXAI), d = .36, p = .003; correctness 0.27 vs 0.08, d = .66, p < .0001. For the overall decision, no reliable difference in overreliance was detected (0.26 vs 0.30, d = .12, n.s.). For carb source detection, participants "overrelied significantly less and made significantly more correct decisions" in CFF conditions.

> "participants in cognitive forcing functions overrelied significantly less and made significantly more correct decisions than participants in simple explainable AI"

### Buçinca et al. 2021 (2)

Zana Buçinca, Maja Barbara Malaya, and Krzysztof Z. Gajos. 2021. To Trust or to Think: Cognitive Forcing Functions Can Reduce Overreliance on AI in AI-assisted Decision-making. Proc. ACM Hum.-Comput. Interact. 5, CSCW1, Article 188. https://doi.org/10.1145/3449287

`q3 · i1` · `causal · r2`

ANOVA on incorrect-prediction instances showed CFF outperformed SXAI on all four objective measures: overall performance d = .37, carb source detection d = .66, carb reduction d = .53, flavor similarity d = .53, all p < .0001. These measure how good the choices were, not how often participants followed the AI's wrong suggestion. "Cognitive forcing functions improved the objective metrics" significantly more than SXAI.

> "cognitive forcing functions improved the objective metrics (i.e., overall performance, carb source detection performance, carb reduction and flavor similarity) significantly more compared to simple explainable AI"

## Studies bearing on this claim

<!-- synthesis:start -->
*Does making people think, commit or justify before they accept AI advice stop them following wrong advice?* This table gathers the studies behind this claim and the 6 narrower claims that bear on it: **5 distinct studies** (4 causal, 1 theoretical), `q1`–`q3`, 1 of 5 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Buçinca et al. 2021](https://doi.org/10.1145/3449287) | q3 · causal · r2 | i1; i1 · small effect, d = 0.36; i2; i? | this claim; [In one experiment, a brief metacognitive reflection prompt reduced acceptance of incorrect](reflection-reduces-incorrect-ai-advice-acceptance.md) (supports); [Cognitive forcing interventions benefited participants high in Need for Cognition more tha](nfc-moderates-cognitive-forcing-effectiveness.md) (qualifies); [Cognitive forcing functions did not improve overall human+AI team performance compared to ](cognitive-forcing-no-overall-performance-gain.md) (qualifies) |
| [Yan Tao 2026](https://doi.org/10.48550/arxiv.2609.23936) | q2 / q3 · causal · r2 | i? | [Requiring written justification reduces acceptance of flawed AI writing suggestions (65% t](written-justification-reduces-flawed-suggestion-acceptance.md) (supports); [In one experiment, a brief metacognitive reflection prompt reduced acceptance of incorrect](reflection-reduces-incorrect-ai-advice-acceptance.md) (supports); [Disaggregating decisions in the interface alone did not reduce wholesale acceptance; requi](disaggregation-alone-does-not-improve-critical-uptake.md) (qualifies) |
| [Ren S 2026](https://doi.org/10.3389/fpsyg.2026.1926110) | q3 · causal · r2 | i? | [In one experiment, a brief metacognitive reflection prompt reduced acceptance of incorrect](reflection-reduces-incorrect-ai-advice-acceptance.md) (supports) |
| [Vejandla et al. 2025](https://doi.org/10.1038/s41598-025-30506-3) | q3 · causal · r2 | i? | [In one experiment, a brief metacognitive reflection prompt reduced acceptance of incorrect](reflection-reduces-incorrect-ai-advice-acceptance.md) (supports) |
| [Sander de Jong 2026](https://doi.org/10.48550/arxiv.2609.27726) | q1 · theoretical · r2 | i? | [Reflective strategies such as cognitive forcing, pre-commitment, and uncertainty communica](reflective-strategies-short-term-only-evidence.md) (qualifies) |
<!-- synthesis:end -->

## Discussion


## Related Claims
- [Cognitive forcing functions did not improve overall human+AI team performance compared to simple explainable AI across all task instances](cognitive-forcing-no-overall-performance-gain.md) — related
- [Cognitive forcing interventions benefited participants high in Need for Cognition more than those low in Need for Cognition, creating intervention-generated inequalities](nfc-moderates-cognitive-forcing-effectiveness.md) — related
- [Participants who trusted and preferred the AI interface more made fewer correct decisions when the AI was wrong, which the authors read as a trade-off between acceptability and effectiveness](acceptability-effectiveness-tradeoff-cognitive-forcing.md) — related
- [Reflection produced selective rather than blanket rejection of AI: alignment with correct advice stayed high while alignment with incorrect advice dropped](reflection-selective-not-blanket-ai-rejection.md) — related
- [In one experiment, a brief metacognitive reflection prompt reduced acceptance of incorrect AI advice compared with open ChatGPT support alone](reflection-reduces-incorrect-ai-advice-acceptance.md) — related
