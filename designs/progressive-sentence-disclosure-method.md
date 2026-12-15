---
type: design
id: progressive-sentence-disclosure-method
title: Progressive sentence disclosure method combining word and sentence learning via sequential subject-verb-object revelation
description: "A presentation method grounded in Mayer's Cognitive Theory of Multimedia Learning and the Segmenting Principle that decomposes sentences into subject, verb, and object components presented sequentially."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: janaka-2025
    resource: "https://arxiv.org/abs/2507.14846"
    title: "Janaka, N., Zhao, S., Ram, A., Sun, R., Tan, S. T. J. W., Li, D., & Hsu, D. (2025). Progressive Sentences: Combining the Benefits of Word and Sentence Learning. MobileHCI '25 Adjunct. https://arxiv.org/abs/2507.14846"
    author: "Janaka, N., Zhao, S., Ram, A., Sun, R., Tan, S. T. J. W., Li, D., & Hsu, D"
---

# Progressive sentence disclosure method combining word and sentence learning via sequential subject-verb-object revelation

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 1 of 1 report an effect size · 2 claims rest on one study

## Description
A presentation method grounded in Mayer's Cognitive Theory of Multimedia Learning and the Segmenting Principle that decomposes sentences into subject, verb, and object components presented sequentially. Previously shown words remain visible while new ones are highlighted using transparency cues following the Signaling Principle. Once all components are introduced, the full sentence is displayed. The article describes it as "sequentially revealing sentence components with synchronized multimodal cues (text, images, audio)" to reduce extraneous load and support multitasked learning.

## Design Implications

### Context
#### Requirements
- Presentation must sequentially reveal subject, verb, and object components while retaining prior context and highlighting new elements
- Multimodal cues (text, images, audio) must be synchronized and time-matched across conditions
#### Constraints
- Sentence segmentation and image selection were done manually in this study
- Validated with L2 languages whose grammatical structures are similar to L1

### Target Learners
- Novice second-language learners (A1 fluency)

### Learning Goals
- Second-language vocabulary and sentence-structure recall

### Claims
- [Progressive Presentation Enhances Recall Mobile](../claims/progressive-presentation-enhances-recall-mobile.md) [+M]
- [Word Gap Improves Recall Walking](../claims/word-gap-improves-recall-walking.md) [+M]

## Patterns Used
- [Multimedia Learning](../patterns/multimedia-learning.md): presenting L2 sentences as segmented, progressively revealed text synchronized with images and audio cues to manage load

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Segmented reveal** (present): [Progressive Disclosure](../elements/progressive-disclosure.md). Reveals the sentence's subject, then verb, then object one at a time.
2. **Signaled highlight** (direct attention): [Attention](../elements/attention.md). Keeps earlier words visible and highlights each newly revealed component with transparency cues.
3. **Synchronized cues** (support): [Multimedia Learning](../elements/multimedia-learning.md). Pairs each revealed component with time-matched text, image, and audio cues.
4. **Full sentence** (integrate): no wiki element named. Displays the complete sentence once subject, verb, and object have all been introduced.

## Principles Applied
- [Segmenting Principle](../principles/segmenting.md)
- [Signaling Principle](../principles/signaling.md)
- [Multimedia Learning](../principles/multimedia-learning.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Janaka, N., Zhao, S., Ram, A., Sun, R., Tan, S. T. J. W., Li, D., & Hsu, D. (2025). Progressive Sentences: Combining the Benefits of Word and Sentence Learning. MobileHCI '25 Adjunct. https://arxiv.org/abs/2507.14846. [doi:10.1145/3737821.3749564](https://doi.org/10.1145/3737821.3749564)
