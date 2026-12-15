---
type: design
id: pbl-ai-guardrails-policy-set
title: AI guardrails policy set for PBL courses
description: "A five-part guardrail package governing student GenAI use in PBL courses: tool restrictions, data protection, disclosure and validation, code provenance, and equity of access."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-12
sources:
  - id: micky-c-nnamdi-2026
    resource: "https://arxiv.org/abs/2503.16558"
    title: "Micky C. Nnamdi, J. Ben Tamo, Benoit Marteau, Wenqi Shi, May D. Wang. (2026). Advancing Problem-Based Learning in Biomedical Engineering in the Era of Generative AI. arXiv. https://arxiv.org/abs/2503.16558"
    author: Micky C. Nnamdi, J. Ben Tamo, Benoit Marteau, Wenqi Shi, May D. Wang
---

# AI guardrails policy set for PBL courses

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 qualitative), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A five-part guardrail package governing student GenAI use in PBL courses: tool restrictions, data protection, disclosure and validation, code provenance, and equity of access. The article states that "Teams documented when and how they used AI tools, validated AI outputs for accuracy and bias, and anchored all literature claims in primary sources rather than AI-generated text." Approved tools (e.g., Copilot, Zoom AI Companion, Teams Premium) were provided to ensure equitable access, AI-assisted code segments were marked with comments, and no PII or protected health information could be submitted to any AI tool.

## Design Implications

### Context
#### Requirements
- Institutional AI-use guidance permitting GenAI under privacy and security review
- Disclosure logs documenting when and how AI tools were used
#### Constraints
- Banned software or tools such as DeepSeek were prohibited; only institutionally approved tools were allowed

### Target Learners
- undergraduate and graduate students in biomedical AI courses

### Learning Goals
- responsible and ethical AI use
- reproducible and transparent computational practice

### Claims

- [Privacy and data protection was a critical governance theme, raised by over half the expert panel](../claims/privacy-data-protection-genai-governance-theme.md) [+W]
- [Universities converge on privacy-oriented data guardrails, warning against entering sensitive data into consumer AI tools and encouraging institutionally approved services](../claims/genai-privacy-data-guardrails-convergence.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Approved tool access** (restrict tools): no wiki element named. Work only within institutionally approved AI tools, provided to ensure equitable access.
2. **Data protection** (protect data): no wiki element named. Keep personal and protected health information out of every AI tool.
3. **AI-use disclosure** (document use): no wiki element named. Log when and how AI tools were used.
4. **Output validation** (validate outputs): [Resource Evaluation](../elements/resource-evaluation.md). Check AI outputs for accuracy and bias before relying on them.
5. **Primary-source anchoring** (ground claims): no wiki element named. Anchor all literature claims in primary sources rather than AI-generated text.
6. **Code provenance** (mark provenance): no wiki element named. Mark AI-assisted code segments with comments.

## Related Designs

- [Aligned Generative AI Course Policy framework for deciding allowed and unallowed GenAI use per task](aligned-generative-ai-course-policy-framework.md)

## Examples
-

## Key Sources
- Micky C. Nnamdi, J. Ben Tamo, Benoit Marteau, Wenqi Shi, May D. Wang. (2026). Advancing Problem-Based Learning in Biomedical Engineering in the Era of Generative AI. arXiv. https://arxiv.org/abs/2503.16558
