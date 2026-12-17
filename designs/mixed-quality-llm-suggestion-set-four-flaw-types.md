---
type: design
id: mixed-quality-llm-suggestion-set-four-flaw-types
title: Mixed-quality LLM suggestion set with four deliberate AI flaw types
description: "A structured set of eight GPT-4.1-generated revision suggestions per student proposal, deliberately varying in quality: four sound suggestions (theoretical grounding, data source, analytic approach, writing criteria)..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: yan-tao-2026
    resource: "https://arxiv.org/abs/2609.23936"
    title: "Yan Tao, Jennifer Meyer & René F. Kizilcec. (2026). Think Before You Accept: Can Written Justification Reduce Uncritical Uptake of AI Writing Suggestions? Preprint. Under review. https://arxiv.org/abs/2609.23936"
    author: "Yan Tao, Jennifer Meyer & René F. Kizilcec"
---

# Mixed-quality LLM suggestion set with four deliberate AI flaw types

> **Design** · [All designs](index.md)
> **Evidence** · 5 claims (5 for) · 4 studies (2 theoretical, 1 causal, 1 design), `q2` · 0 of 4 report an effect size · 5 claims rest on one study

## Description
A structured set of eight GPT-4.1-generated revision suggestions per student proposal, deliberately varying in quality: four sound suggestions (theoretical grounding, data source, analytic approach, writing criteria) interleaved with four flawed ones. "Suggestions C, D, F, and H represented four distinct AI flaw types": fabrication (fabricated theory with fictitious references), decontextualization (irrelevant data source), invalid inference (logically incorrect interpretation), and genre mismatch (inappropriate proposal structure). Fidelity checking found 147 of 152 suggestions (96.7%) conformed to the intended design.

## Design Implications

### Context
#### Requirements
- Suggestions must be personalized to the student's draft and presented in a fixed interleaved sequence
#### Constraints
- The suggestion set was more adversarial than real-world use, with half of suggestions flawed, so absolute acceptance rates should not be read as real-world uptake

### Target Learners
- post-secondary students writing data analysis proposals

### Learning Goals
- identifying flaws in AI-generated writing feedback
- practicing critical evaluation of AI suggestions

### Claims

- [Written Justification Reduces Flawed Suggestion Acceptance](../claims/written-justification-reduces-flawed-suggestion-acceptance.md) [+M]
- [GPT-4 grading feedback sounds plausible but frequently contains incorrect or misleading statements](../claims/gpt4-feedback-plausible-but-misleading.md) [+W]
- [Justifications for accepting flawed suggestions were dominated by vague endorsement and heuristic reasoning, and most students who rejected the fabricated suggestion as contradicting their hypothesis did not notice the fabrication](../claims/justifications-reveal-superficial-evaluation-gaps.md) [+W]
- [GenAI feedback limitations require students to exercise evaluative judgement](../claims/genai-limitations-require-evaluative-judgement.md) [+W]
- [AI output errors are frequent: 44.5% fabricated references in drafted research proposals and 5–13% unsafe chatbot medical answers](../claims/ai-output-error-rates-fabricated-unsafe.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Draft proposal** (produce): no wiki element named. Writes a data analysis proposal draft that the suggestion set will be personalized to.
2. **Receive mixed suggestions** (deliver feedback): [Provide Feedback](../elements/provide-feedback.md). Presents eight GPT-4.1-generated revision suggestions, four sound and four flawed, in a fixed interleaved order.
3. **Evaluate each suggestion** (critique): [Resource Evaluation](../elements/resource-evaluation.md). Judges each suggestion's soundness to spot the fabricated, irrelevant, invalid, or mismatched ones.
4. **Accept or reject with justification** (justify): [Justification & Argumentation](../elements/justification-argumentation.md). Records a written justification for each accept-or-reject decision on a suggestion.

## Related Designs
- 

## Examples
-

## Key Sources
- Yan Tao, Jennifer Meyer & René F. Kizilcec. (2026). Think Before You Accept: Can Written Justification Reduce Uncritical Uptake of AI Writing Suggestions? Preprint. Under review. https://arxiv.org/abs/2609.23936
