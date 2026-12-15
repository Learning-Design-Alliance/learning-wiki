---
type: design
id: bidirectional-qr-sle-etiquetar-element
title: Bidirectional SLE built on etiquetAR bidirectional QR codes
description: "An indoor situated learning environment in which each industrial machine carries a \"bidirectional\" QR code generated with etiquetAR, an authoring tool whose tags \"provide information (as do tradition al QR codes )\" bu..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-29
sources:
  - id: pérez-sanagustín-2015
    resource: "https://doi.org/10.1016/j.compedu.2015.03.019"
    title: "Pérez-Sanagustín, M., Muñoz-Merino, P. J., Alario-Hoyos, C., Soldani, X., & Delgado Kloos, C. (2015). Lessons Learned from the Design of Situated Learning Environments to Support Collaborative Knowledge Construction. Computers & Education, 87, 70-82. https://doi.org/10.1016/j.compedu.2015.03.019"
    author: "Pérez-Sanagustín, M., Muñoz-Merino, P. J., Alario-Hoyos, C., Soldani, X., & Delgado Kloos, C"
---

# Bidirectional SLE built on etiquetAR bidirectional QR codes

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (3 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 3 claims rest on one study

## Description
An indoor situated learning environment in which each industrial machine carries a "bidirectional" QR code generated with etiquetAR, an authoring tool whose tags "provide information (as do tradition al QR codes )" but "also collect user -generated content". Each code links to a machine video, an image of main components, and a question; answers left by teams become visible to anyone scanning later, opening a cross-team collaboration channel. Students answer via their own smartphones or teacher-provided tablets, then peer-evaluate classmates' answers.

## Design Implications

### Context
#### Requirements
- Mobile devices (students' smartphones or teacher-provided tablets) with QR readers
- A reliable technological setting with adequate Internet connectivity for loading videos
#### Constraints
- Teachers reported the SLE "is not  designed to operate in settings with slow or limited Internet connectivity"
- Answers are removed after each session, so teams see only answers from their own laboratory session

### Target Learners
- post-secondary mechanical engineering students in laboratory sessions

### Learning Goals
- knowledge of machine pieces, functionality and usage
- collaborative knowledge construction and reflection on peer answers

### Claims
- [Bidirectional Sle Higher Correctness](../claims/bidirectional-sle-higher-correctness.md) [+M]
- [Bidirectional Sle Higher Completeness](../claims/bidirectional-sle-higher-completeness.md) [+M]
- [Bidirectional Sle Better Impressions](../claims/bidirectional-sle-better-impressions.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Scan the machine's QR code** (Access): [Hypertext Navigation](../elements/hypertext-navigation.md). Students scan the bidirectional etiquetAR code on an industrial machine to open its linked learning content.
2. **View machine media** (Present): [Visual Imagery](../elements/visual-imagery.md). Learners watch a video and inspect an image of the machine's main components.
3. **Answer the question** (Respond): no wiki element named. Teams answer the question posed at the code via their own smartphones or teacher-provided tablets.
4. **Leave answers for later teams** (Contribute): [Submission](../elements/submission.md). Teams' answers are deposited at the code so later scanners can see them, opening a cross-team collaboration channel.
5. **Peer-evaluate answers** (Review): [Peer Review](../elements/peer-review.md). Students evaluate the answers classmates have left at the codes.

## Related Designs
- 

## Examples
-

## Key Sources
- Pérez-Sanagustín, M., Muñoz-Merino, P. J., Alario-Hoyos, C., Soldani, X., & Delgado Kloos, C. (2015). Lessons Learned from the Design of Situated Learning Environments to Support Collaborative Knowledge Construction. Computers & Education, 87, 70-82. https://doi.org/10.1016/j.compedu.2015.03.019
