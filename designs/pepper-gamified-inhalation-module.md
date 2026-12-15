---
type: design
id: pepper-gamified-inhalation-module
title: Pepper robot interactive module explaining inhalation technique in four steps
description: "An interactive module implemented on Aldebaran's Pepper robot explains the inhalation procedure to children."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: laura-montalbano-2023
    resource: "https://arxiv.org/abs/2306.04422"
    title: "Laura Montalbano, Agnese Augello, Giovanni Pilato, Stefania La Grutta. (2023). A Gamified Interaction with a Humanoid Robot to Explain Therapeutic Procedures in Pediatric Asthma. arXiv preprint arXiv:2306.04422v2 [cs.AI]. https://arxiv.org/abs/2306.04422"
    author: Laura Montalbano, Agnese Augello, Giovanni Pilato, Stefania La Grutta
---

# Pepper robot interactive module explaining inhalation technique in four steps

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
An interactive module implemented on Aldebaran's Pepper robot explains the inhalation procedure to children. The verbal description of steps is accompanied by music, images on the Pepper tablet, and "suitable gestures and expressiveness, to obtain a better engagement and at the same time boost the learning process." A chatbot-based dialogue component manages interaction with children in Italian.

## Design Implications

### Context
#### Requirements
- A Pepper robotic platform equipped with a tablet
- A chatbot-based dialogue component to manage interaction with children
#### Constraints
- The interaction is in the Italian language, since the experimentation will be conducted in Italy

### Target Learners
- children aged 6-11 diagnosed with asthma

### Learning Goals
- correct execution of the inhalation technique

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Step-by-step explanation** (explain): [Procedural Information](../elements/procedural-information.md). The Pepper robot verbally describes the four inhalation steps, supported by music, tablet images, and expressive gestures.
2. **Chatbot dialogue** (interact): no wiki element named. A chatbot-based dialogue component manages the children's interaction in Italian.

## Related Designs
- 

## Examples
-

## Key Sources
- Laura Montalbano, Agnese Augello, Giovanni Pilato, Stefania La Grutta. (2023). A Gamified Interaction with a Humanoid Robot to Explain Therapeutic Procedures in Pediatric Asthma. arXiv preprint arXiv:2306.04422v2 [cs.AI]. https://arxiv.org/abs/2306.04422
