---
type: design
id: two-stage-human-narrative-genai-comic-creation
title: Two-stage data comic creation pattern separating human-led narrative design from human–AI co-creation of visual elements
description: The article describes a two-stage production process for building data comics with GenAI assistance.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-10
sources:
  - id: zirui-shan-2026
    resource: "https://arxiv.org/abs/2607.02361"
    title: "Zirui Shan, Vanessa Echeverria, Yuheng Li, Yi-Shan Tsai, and Roberto Martinez-Maldonado. (2026). Data Comics for Education: Evaluating Effectiveness, Benefits, and the Ethics of AI-Assisted Creation. https://arxiv.org/abs/2607.02361"
    author: Zirui Shan, Vanessa Echeverria, Yuheng Li, Yi-Shan Tsai, and Roberto Martinez-Maldonado
---

# Two-stage data comic creation pattern separating human-led narrative design from human–AI co-creation of visual elements

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 1 claim rests on one study

## Description
The article describes a two-stage production process for building data comics with GenAI assistance. In Stage 1, a researcher extracts key insights and classifies them into Bach et al.'s content relation categories, mapping them onto panel layouts, with reviewers validating choices. In Stage 2, image elements are generated with DALL-E 3 via ChatGPT-4, integrated into pre-defined panel layouts, and assembled with storytelling elements in Canva. The authors state the process separated "human-led narrative design from the human–AI co-creation of visual elements".

## Design Implications

### Context
#### Requirements
- Researcher expertise in data science, visual analytics, and visualisation or dashboard design to extract insights and review outputs
- Established data comic design patterns (Bach et al.) to structure content relation and layout decisions
- GenAI text-to-image tooling (DALL-E 3 via ChatGPT-4) and an assembly tool (Canva)
#### Constraints
- Comics were created by researchers, not students or teachers, so the process is described for expert-led production
- The article does not report effects of the process itself, only of the resulting comics

### Target Learners
- university students from diverse disciplines

### Learning Goals
- interpreting and reasoning with visual data
- comprehending data-driven insights

### Claims
- [Data Comics Higher Correct Rate Than Conventional Visualisations](../claims/data-comics-higher-correct-rate-than-conventional-visualisations.md) [+M]

## Patterns Used
- [Human-Gated AI Collaboration](../patterns/human-gated-ai-collaboration.md): sequencing comic production so humans first fix the narrative—extracting insights, classifying them into Bach et al. categories, and mapping panel layouts with reviewer validation—before any AI output, then letting DALL-E 3 generate only visual elements within those pre-defined layouts, with humans integrating and assembling the final comic

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Extract insights** (analyze): [Data Analysis](../elements/data-analysis.md). The researcher extracts key insights from the data.
2. **Map to panel layouts** (structure): [Graphic Organizers](../elements/graphic-organizers.md). Insights are classified into Bach et al.'s content relation categories and mapped onto panel layouts.
3. **Validate choices** (review): [Peer Review](../elements/peer-review.md). Reviewers validate the classification and layout choices.
4. **Generate visuals** (co-create): [Creating Visual Representations](../elements/creating-visual-representations.md). Image elements for the comic are generated with DALL-E 3 via ChatGPT-4.
5. **Assemble comic** (assemble): [Multi-mode expression](../elements/multi-mode-expression.md). Generated images are integrated into the pre-defined panel layouts and assembled with storytelling elements in Canva.

## Related Designs
- 

## Examples
-

## Key Sources
- Zirui Shan, Vanessa Echeverria, Yuheng Li, Yi-Shan Tsai, and Roberto Martinez-Maldonado. (2026). Data Comics for Education: Evaluating Effectiveness, Benefits, and the Ethics of AI-Assisted Creation. https://arxiv.org/abs/2607.02361
