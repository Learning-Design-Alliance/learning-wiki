---
type: claim
title: In an immersive VR learning environment, visual-only text yields higher recall than audio-visual text (reverse modality effect)
description: In an immersive VR learning environment, visual-only text yields higher recall than audio-visual text (reverse modality effect)
id: vr-reverse-modality-effect-recall
status: review
generated:
  by: claude/unspecified
  at: 2026-12-24
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-12-24
sources:
  - id: patrick-albus-2023
    resource: "https://doi.org/10.1007/s11251-022-09611-7"
    title: "Patrick Albus, Tina Seufert. (2023). The modality effect reverses in a virtual reality learning environment and influences cognitive load. Instructional Science. https://doi.org/10.1007/s11251-022-09611-7"
    author: Patrick Albus, Tina Seufert
    q: 3
    i: 3
    kind: causal
    rigour: 2
  - id: candido-et-al-2026
    resource: "https://doi.org/10.1002/jcal.70185"
    title: "Candido, V., Lam, F., Petko, D., & Cattaneo, A. (2026). No news is good news: Testing modality and redundancy in immersive augmented reality. *Journal of Computer Assisted Learning, 42*(1), e70185. [https://doi.org/10.1002/jcal.70185](https://doi.org/10.1002/jcal.70185)"
    author: "Candido, V., Lam, F., Petko, D., & Cattaneo, A."
    q: 3
    i: "?"
    n: 104 male vocational students in Switzerland
    kind: causal
    rigour: 2
---

# In an immersive VR learning environment, visual-only text yields higher recall than audio-visual text (reverse modality effect)

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 2 causal `r2` · `q3` · `i3` large · n=104 male vocational students in Switzerland
> **Currency** · newest study 2026 · checked against its sources 2026-12-24 (automated, 2 of 2 entries) · not reviewed by a person

## Subclaims
`q3 i3` Participants learning in VR with visual-only text scored significantly higher on recall than those with audio-visual text. [→ Patrick Albus 2023](#patrick-albus-2023)
`q3 i?` For a physical skill learned through an augmented-reality headset, printed instructions did not beat narrated ones. [→ Candido et al. 2026](#candido-et-al-2026)

## Evidence

### Patrick Albus 2023

Patrick Albus, Tina Seufert. (2023). The modality effect reverses in a virtual reality learning environment and influences cognitive load. Instructional Science. https://doi.org/10.1007/s11251-022-09611-7

`q3 · i3` · `causal · r2`

ANCOVA in a between-subjects experiment (N = 61) comparing visual-only (n = 31) and audio-visual (n = 30) text modality in an immersive VR unit on HIV, controlling for motivation. The "visual-only condition scored significantly higher" on recall, ηp² = 0.14.

> "the visual-only condition scored significantly higher than the audio-visual condition on recall (H1: F(1,58) = 9.60, p = .002, ηp2 = 0.14)"

### Candido et al. 2026

Candido, V., Lam, F., Petko, D., & Cattaneo, A. (2026). No news is good news: Testing modality and redundancy in immersive augmented reality. *Journal of Computer Assisted Learning, 42*(1), e70185. [https://doi.org/10.1002/jcal.70185](https://doi.org/10.1002/jcal.70185)

`q3 · randomised experiment` · `i? · no effect size reported` · `n=104 male vocational students in Switzerland` · `causal · r2`

Male vocational students learned to fold a T-shirt through an augmented-reality headset, with step instructions as narration, printed text, or both (104 students, randomly assigned). The share who folded the shirt correctly from memory was 74.3% with narration, 70.6% with printed text and 85.6% with both. The combined path from hearing the instructions to folding success was small and not reliable on a two-sided test (β = 0.118, p = 0.076). Printed text did not come out ahead as it did in the virtual-reality study, but this was augmented reality and a physical skill, not recall of facts.

> "the indirect path Condition Modality → Folding success suggests that the experimental condition alone, without considering the ICL, could have a one- sided significant impact on participants' folding success."

## Discussion

Problems in the article itself, found on checking this page against it: The Bayes factors labelled BF0- compare the null hypothesis with one direction, yet the article reads them as evidence for the opposite direction; the posterior medians near zero (e.g. -0.059 for recall) do not show a reversed effect. The claim vr-reverse-modality-bayesian-evidence repeats the authors' reading.

An independent experiment in augmented reality did not find printed text ahead of narration (Candido et al. 2026). It differs in the device, the task (folding a T-shirt rather than remembering facts) and the difficulty, which its learners rated low. Its authors suggest that printed text helps when material is hard and can be reread, which neither study tested directly.

## Related Claims
- [No difference in extraneous cognitive load between modality conditions in VR, contrary to the modality principle](vr-modality-no-extraneous-load-difference.md) — related
- [No difference in intrinsic cognitive load between visual-only and audio-visual text conditions in VR](vr-modality-no-intrinsic-load-difference.md) — related
- [Bayesian analyses provide strong evidence that the modality effect reverses in VR for recall, comprehension and germane load](vr-reverse-modality-bayesian-evidence.md) — a broader claim this one bears on
- [Visual-only text also yields higher comprehension than audio-visual text in immersive VR](vr-reverse-modality-effect-comprehension.md) — related
- [Visual-only text yields higher transfer than audio-visual text in immersive VR](vr-reverse-modality-effect-transfer.md) — related
- [Visual-only text produces higher germane cognitive load than audio-visual text in VR](vr-visual-only-higher-germane-load.md) — related
- [Presenting words as spoken narration rather than on-screen text alongside graphics improves learning](modality-effect-narration-over-text.md) — reports the opposite
- [In one meta-analysis, modality-effect studies using virtual reality head-mounted displays show larger effects than studies using computer screens or audio-tapes](modality-effect-stronger-in-virtual-reality.md) — reports the opposite
- [Immersion principle: people do not necessarily learn better in 3D immersive virtual reality than with a corresponding 2D desktop presentation (effect size -0.10 across 9 tests)](immersion-principle-no-vr-benefit.md) — related
- [Immersive VR L2 vocabulary learning outperforms word-to-word association, especially for struggling learners, with manipulable-context words learned better](ivr-vocabulary-beats-association-strugglers-gain-more.md) — related
- [Text-graphic composite modality yields the highest knowledge acquisition efficiency despite moderate cognitive load](text-graphic-composite-optimal-learning-efficiency.md) — related
- [A multimodal combination of L2 text, L2 audio, and image yields the highest recall and is preferred over text-only presentation during mobile multitasking](multimodal-text-audio-image-highest-recall.md) — related
- [Number of learning modalities used in Learn Your Way was not significantly related to recall performance](modality-breadth-no-performance-effect.md) — related
- [Pacing moderated the modality effect in one meta-analysis, large when the system set the pace and not significant when learners did, but a later learner-paced study still found better retention with narration](modality-effect-moderated-by-pacing.md) — self-pacing is a possible reason for the reversal
