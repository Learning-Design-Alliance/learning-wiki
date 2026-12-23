---
type: claim
title: Hand movement time toward cockpit targets is significantly slower in VR than in the physical simulator, especially for easily reachable upper and middle cockpit areas
description: Hand movement time toward cockpit targets is significantly slower in VR than in the physical simulator, especially for easily reachable upper and middle cockpit areas
id: slower-hand-movements-vr-cockpit
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
sources:
  - id: stefan-auer-2023
    title: Stefan Auer 2023
    q: 3
    i: "?"
    kind: causal
    rigour: 2
  - id: stefan-auer-2023-2
    title: Stefan Auer 2023 (2)
    q: 3
    i: "?"
    kind: causal
    rigour: 2
---

# Hand movement time toward cockpit targets is significantly slower in VR than in the physical simulator, especially for easily reachable upper and middle cockpit areas

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 2 causal `r2` · `q3`
> **Currency** · no dated study recorded · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i?` Average and median movement times in PFS were significantly lower than in all three VR conditions for cockpit elements in the upper and middle areas (e.g., Cross Feed p < 0.004 for all VR conditions). [→ Stefan Auer 2023](#stefan-auer-2023)
`q3 i?` For lower-area cockpit elements blocked by the armrest, the PFS–VR movement-time difference was less consistent (no significant difference for Weather Radar). [→ Stefan Auer 2023 (2)](#stefan-auer-2023-2)

## Evidence

### Stefan Auer 2023

Stefan Auer, Christoph Anthes, Harald Reiterer, and Hans-Christian Jetter. 2023. Aircraft Cockpit Interaction in Virtual Reality with Visual, Auditive, and Vibrotactile Feedback. Proc. ACM Hum.-Comput. Interact. 7, ISS, Article 445 (December 2023), 24 pages. https://doi.org/10.1145/3626481

`q3 · i?` · `causal · r2`

Movement-time analysis (Friedman test, Bonferroni-corrected Wilcoxon signed-rank tests, n=24) of trajectories toward six upper- and middle-area cockpit elements. All PFS vs VR comparisons were significant; e.g., Cross Feed PFS mean 716.96 ms vs VR_aud 1731.38 ms.

> "Looking at the data related to Attend, Master Caution, Landing Light, Flight Director, Cross Feed, and Course Selector, we found statistically signi/f_icant diﬀerences between 𝑃 𝐹𝑆 and all three VR conditions 𝑉 𝑅𝑎𝑢𝑑 , 𝑉 𝑅ℎ𝑎𝑝 , and 𝑉 𝑅𝑎𝑙𝑙 ."

### Stefan Auer 2023 (2)

Stefan Auer, Christoph Anthes, Harald Reiterer, and Hans-Christian Jetter. 2023. Aircraft Cockpit Interaction in Virtual Reality with Visual, Auditive, and Vibrotactile Feedback. Proc. ACM Hum.-Comput. Interact. 7, ISS, Article 445 (December 2023), 24 pages. https://doi.org/10.1145/3626481

`q3 · i?` · `causal · r2`

For the three lower-area switches, which the right armrest partly blocks and which lie outside the pilot's forward field of view, only some PFS–VR pairs differed significantly; Weather Radar showed no significant difference.

> "we found statistically signi/f_icant diﬀerences for Cargo Fire Test in the comparison of 𝑃 𝐹𝑆 with 𝑉 𝑅𝑎𝑢𝑑 and 𝑉 𝑅𝑎𝑙𝑙 , and for Overheat Test, between 𝑃 𝐹𝑆 with 𝑉 𝑅ℎ𝑎𝑝 , but none for Weather Radar."

## Discussion


## Related Claims
- [Manipulation time is significantly higher in VR than in the physical cockpit for dial knobs but not for push buttons and rocker switches](vr-dial-knob-manipulation-slower.md) — related
- [Rudimentary vibrotactile feedback from a commercial data glove does not significantly affect manipulation time compared with acoustic feedback](vibrotactile-feedback-irrelevant-cockpit-vr.md) — related
- [Most participants prefer the physical simulator over VR, and post-exposure simulator sickness moves from minimal to significant symptoms in VR, driven mainly by three participants](pfs-preference-simulator-sickness-vr.md) — related
