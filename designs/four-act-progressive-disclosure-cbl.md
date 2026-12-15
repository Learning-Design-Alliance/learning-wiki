---
type: design
id: four-act-progressive-disclosure-cbl
title: 4-act progressive-disclosure case structure aligned with occupational poisoning workflow
description: A scripted 4-act CBL model that progressively releases key information with teacher-verified distractor cues.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-04
sources:
  - id: waseem-j-2026
    resource: "https://doi.org/10.2196/103584"
    title: "Waseem J, Ritter Nicola L, McMordie J, Su P, Hu M, Chen C, Xu S. (2026). Generative AI–Assisted Progressive-Disclosure Case-Based Learning for Clinical Reasoning in Occupational Medicine: Quasi-Experimental Study. JMIR Medical Education. https://doi.org/10.2196/103584"
    author: Waseem J, Ritter Nicola L, McMordie J, Su P, Hu M, Chen C, Xu S
---

# 4-act progressive-disclosure case structure aligned with occupational poisoning workflow

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 1 of 1 report an effect size · 2 claims rest on one study

## Description
A scripted 4-act CBL model that progressively releases key information with teacher-verified distractor cues. Act 1 focuses on problem framing and initial hypothesis generation; Act 2 on occupational history elicitation and laboratory cues; Act 3 on field investigation and exposure attribution; Act 4 on management and prevention decision-making.

## Design Implications

### Context
#### Requirements
- Each act provides only the minimum information required for the current task, retaining other cues as to be elicited or verified
#### Constraints
- The intervention's scope is bounded by exploratory reasoning and should not be regarded as a general clinical-reasoning enhancer

### Target Learners
- undergraduate medical students

### Learning Goals
- clinical reasoning, exposure assessment, and epidemiologic thinking in occupational medicine

### Claims
- [Genai Progressive Disclosure Cbl Case Analysis](../claims/genai-progressive-disclosure-cbl-case-analysis.md) [+M]
- [Genai Cbl Reasoning Dimensions](../claims/genai-cbl-reasoning-dimensions.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Act 1: Problem framing** (frame and hypothesize): no wiki element named. Frames the case problem and generates initial hypotheses from the minimum information released.
2. **Act 2: History and lab cues** (elicit and verify): [Progressive Disclosure](../elements/progressive-disclosure.md). Elicits the occupational history and works with laboratory cues released only at this stage.
3. **Act 3: Field investigation** (investigate and attribute): [Inquiry-Based Exploration](../elements/inquiry-based-exploration.md). Conducts the field investigation and attributes the exposure.
4. **Act 4: Management and prevention** (decide and act): [Decision-Making](../elements/decision-making.md). Makes management and prevention decisions for the case.

## Related Designs
- 

## Examples
-

## Key Sources
- Waseem J, Ritter Nicola L, McMordie J, Su P, Hu M, Chen C, Xu S. (2026). Generative AI–Assisted Progressive-Disclosure Case-Based Learning for Clinical Reasoning in Occupational Medicine: Quasi-Experimental Study. JMIR Medical Education. https://doi.org/10.2196/103584
