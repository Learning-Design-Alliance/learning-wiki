---
type: design
id: asymmetric-cl-actor-assistant-vr
title: Asymmetric collaborative learning with actor/assistant roles in VR
description: "In asymmetric CL, learners use different technologies to interact with the same virtual environment: the actor wears a VR headset and directly manipulates virtual objects, while the assistant views the environment on..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-22
sources:
  - id: de-lorenzis-2024
    resource: "https://doi.org/10.1186/s40561-024-00331-8"
    title: "De Lorenzis, F., Visconti, A., Restivo, S., Mazzini, F., Esposito, S., Fraterrigo Garofalo, S., Marmo, L., Fino, D. and Lamberti, F. (2024). Combining virtual reality with asymmetric collaborative learning: a case study in chemistry education. Smart Learning Environments. https://doi.org/10.1186/s40561-024-00331-8"
    author: De Lorenzis, F., Visconti, A., Restivo, S., Mazzini, F., Esposito, S., Fraterrigo Garofalo, S., Marmo, L., Fino, D. and Lamberti, F
---

# Asymmetric collaborative learning with actor/assistant roles in VR

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
In asymmetric CL, learners use different technologies to interact with the same virtual environment: the actor wears a VR headset and directly manipulates virtual objects, while the assistant views the environment on a desktop screen and can highlight objects via mouse and keyboard to help. The article draws on Thomsen et al.'s taxonomy in which asymmetry degree depends on assistant interactivity: 'direct (e.g., control of the view direction or manipulative actions) for low asymmetry, indirect (e.g., 2D pointing, use of buttons, chat, etc.) for medium asymmetry, or none (e.g., verbal communication) for high asymmetry.' The application implements a medium-asymmetry VR-plus-desktop configuration with role switching between experience halves.

## Design Implications

### Context
#### Requirements
- Co-location so students can talk; the assistant needs a screen view of the virtual environment and highlighting capability
- Role organisation across phases to guarantee comparable VR exposure for both team members
#### Constraints
- Research on asymmetric techniques in virtual environments and on pair learning methods is limited in the state of the art, per the article's literature review

### Target Learners
- university students in laboratory courses

### Learning Goals
- collaborative acquisition of theoretical and practical procedure knowledge

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Take asymmetric roles** (assign roles): [Differentiated Team Roles](../elements/differentiated-team-roles.md). One learner takes the actor role in the VR headset while their partner takes the desktop assistant role.
2. **First half in role** (collaborate): [Peer Collaboration](../elements/peer-collaboration.md). The actor directly manipulates virtual objects while the co-located assistant highlights objects from the desktop to help.
3. **Switch roles** (swap roles): no wiki element named. The partners swap actor and assistant roles between the experience halves.
4. **Second half in reversed role** (equalize exposure): no wiki element named. The second half runs with roles reversed so both team members get comparable VR exposure.

## Related Designs
- 

## Examples
-

## Key Sources
- De Lorenzis, F., Visconti, A., Restivo, S., Mazzini, F., Esposito, S., Fraterrigo Garofalo, S., Marmo, L., Fino, D. and Lamberti, F. (2024). Combining virtual reality with asymmetric collaborative learning: a case study in chemistry education. Smart Learning Environments. https://doi.org/10.1186/s40561-024-00331-8
