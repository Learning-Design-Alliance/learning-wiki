---
type: claim
title: Existing VR nugget authoring toolkits produce incompatible implementations because each relies on a different internal data structure
description: Existing VR nugget authoring toolkits produce incompatible implementations because each relies on a different internal data structure
id: vr-nugget-toolkit-incompatibility
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2022
sources:
  - id: robin-horst-2022
    resource: "https://doi.org/10.1007/s11042-022-13362-5"
    title: "Robin Horst, Simon Gerstmeier, Ramtin Naraghi-Taghi-Off, Julian Wagner, Linda Rau, Ralf Dörner. (2022). Virtual reality content creation based on self-contained components in the e-learning domain: Re-using pattern-based vr content in different authoring toolkits. Multimedia Tools and Applications. https://doi.org/10.1007/s11042-022-13362-5"
    author: Robin Horst, Simon Gerstmeier, Ramtin Naraghi-Taghi-Off, Julian Wagner, Linda Rau, Ralf Dörner
    q: 3
    i: "?"
    kind: design
    rigour: 2
---

# Existing VR nugget authoring toolkits produce incompatible implementations because each relies on a different internal data structure

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q3`
> **Currency** · newest study 2022 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i?` VR nuggets implemented in one authoring toolkit cannot be used in another because each system internally uses a different data structure to represent a VR nugget. [→ Robin Horst 2022](#robin-horst-2022)

## Evidence

### Robin Horst 2022

Robin Horst, Simon Gerstmeier, Ramtin Naraghi-Taghi-Off, Julian Wagner, Linda Rau, Ralf Dörner. (2022). Virtual reality content creation based on self-contained components in the e-learning domain: Re-using pattern-based vr content in different authoring toolkits. Multimedia Tools and Applications. https://doi.org/10.1007/s11042-022-13362-5

`q3 · i?` · `design · r2`

A descriptive analysis of the four existing VR nugget authoring systems (VR Forge, IN Tiles, CoNMoD, ViNS Tiles) found that each internally uses a different data structure, restricting nuggets to the system that created them. This motivated the proposed .vrngt exchange format for cross-system deployment.

> "Despite using the same data-representation for the resulting short and self-contained VR experiences, each system internally uses a different data structure to represent a VR nugget. This restricts VR nuggets implemented in one of the systems to be executed by this exact system only."

## Discussion


## Related Claims
- [An expert survey of 17 participants indicates potential authors would use an exchange approach for creating and presenting VR content and are willing to share their work in a VR nugget authoring community](expert-survey-vr-nugget-dissemination-willingness.md) — related
- [User studies of CoNMoD and ViNS Tiles indicate acceptance of both toolkits regarding their hedonic and pragmatic qualities, compared to existing VR nugget authoring tools](user-studies-toolkit-acceptance-hedonic-pragmatic.md) — related
- [IN-Tiles and the non-immersive VR Forge toolkit received statistically indistinguishable AttrakDiff ratings](in-tiles-attrakdiff-similar-to-vr-forge.md) — related
- [Prior studies indicate educational experts and learners could successfully use short learning-nugget-like VR experiences integrated between other media](prior-studies-vr-nuggets-successful-use.md) — a broader claim this one bears on
