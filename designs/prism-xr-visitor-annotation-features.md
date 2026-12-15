---
type: design
id: prism-xr-visitor-annotation-features
title: Visitor annotation features enabling bi-directional curator-audience information flow
description: The annotation system comprises a Visitor Annotation View (curator preset label plus expandable visitor comments and a comment input with virtual keyboard), an Annotation Summary View consolidating all annotations per...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: huopu-zhang-2024
    resource: "https://github.com/AnuitLecoidel/prismxr"
    title: "Huopu Zhang, Georgia Institute of Technology. (2024). Prism XR - A Curated Exhibition Experience in Virtual Reality with Peer Annotation Features and Virtual Guides for Art and Archaeology Classes. https://github.com/AnuitLecoidel/prismxr"
    author: Huopu Zhang, Georgia Institute of Technology
---

# Visitor annotation features enabling bi-directional curator-audience information flow

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The annotation system comprises a Visitor Annotation View (curator preset label plus expandable visitor comments and a comment input with virtual keyboard), an Annotation Summary View consolidating all annotations per artwork, and a virtual guestbook at the entrance. The design idea is "to enable the bi-directional information flow between the curator and the audience so that the dialogue between the curator and the public and the dialogue between visitors can be constructed." New comments become available for later visitors.

## Design Implications

### Context
#### Requirements
- Visitors interact with artworks or a laptop on a display case to trigger the views; a virtual keyboard is used for comment input
#### Constraints
- The annotation summary view currently offers the same user comment information as the individual artwork's annotation view; the authors propose ranking and filtering enhancements

### Target Learners
- art and archaeology students
- museum-style exhibition visitors in VR

### Learning Goals
- peer critique and commentary
- dialogue between curator and audience
- dialogue between visitors

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Arrive at guestbook** (orient): [Peer Interaction](../elements/peer-interaction.md). Encounters the virtual guestbook at the entrance as a first point of visitor-to-visitor dialogue.
2. **Trigger annotation view** (access): no wiki element named. Interacts with an artwork or a laptop on a display case to bring up the annotation interface.
3. **Read curator label and comments** (orient): [Provide guidance](../elements/provide-guidance.md). Sees the curator's preset label and can expand prior visitors' comments on the artwork.
4. **Compose own comment** (contribute): [Submission](../elements/submission.md). Enters a personal critique or commentary on the artwork using the virtual keyboard.
5. **Feed later visitors** (dialogue): [Peer Interaction](../elements/peer-interaction.md). Has the new comment become available to subsequent visitors, sustaining the visitor-to-visitor dialogue.
6. **View consolidated annotations** (consolidate): [Public Display](../elements/public-display.md). Sees all annotations for an artwork gathered together in the Annotation Summary View.

## Related Designs
- 

## Examples
-

## Key Sources
- Huopu Zhang, Georgia Institute of Technology. (2024). Prism XR - A Curated Exhibition Experience in Virtual Reality with Peer Annotation Features and Virtual Guides for Art and Archaeology Classes. https://github.com/AnuitLecoidel/prismxr
