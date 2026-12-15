---
type: design
id: written-justification-cognitive-forcing-function
title: Strategic friction via required written justification as a cognitive forcing function for critical AI uptake
description: The article adapts the HCI principle of strategic friction to academic writing by requiring students to articulate the reasoning behind each AI-suggestion adoption decision.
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

# Strategic friction via required written justification as a cognitive forcing function for critical AI uptake

> **Design** · [All designs](index.md)
> **Evidence** · 5 claims (3 for, 2 mixed) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 5 claims rest on one study

## Description
The article adapts the HCI principle of strategic friction to academic writing by requiring students to articulate the reasoning behind each AI-suggestion adoption decision. Building on cognitive forcing functions that interrupt fast, heuristic decision making, the intervention is designed to prompt self-explanation and elicit metacognitive monitoring: "requiring justification may also prompt metacognitive monitoring of students' writing and revision processes". It resembles prompted self-explanation, which supports monitoring of understanding and identification of knowledge gaps.

## Design Implications

### Context
#### Requirements
- Students must make a separate accept/reject decision for each suggestion and provide a brief written justification for each decision
#### Constraints
- The study design isolates the effect of the requirement, not its precise mechanism; the effect of justification cannot be separated from the time and effort it requires

### Target Learners
- upper-division undergraduate and master's students in a data science course

### Learning Goals
- critical evaluation of AI-generated writing feedback
- selective reliance on AI suggestions

### Claims

- [Written Justification Reduces Flawed Suggestion Acceptance](../claims/written-justification-reduces-flawed-suggestion-acceptance.md) [+M]
- [Justifications Reveal Superficial Evaluation Gaps](../claims/justifications-reveal-superficial-evaluation-gaps.md) [~M]
- [Disaggregating decisions in the interface alone did not reduce wholesale acceptance; requiring an articulation of reasoning was the effective ingredient](../claims/disaggregation-alone-does-not-improve-critical-uptake.md) [+M]
- [Friction-based interventions may widen gaps because justification helps students apply domain knowledge they already have but does not support what they lack](../claims/friction-may-widen-domain-knowledge-gaps.md) [~M]
- [Non-selective acceptance of all eight AI suggestions was less frequent in the justification condition (15.6%) than in the selection-only (30.8%) and batch (32.3%) conditions](../claims/justification-reduces-wholesale-acceptance.md) [+M]

## Patterns Used
- [Generate-Compare-Revise Cycles](../patterns/generate-compare-revise-cycles.md): Students commit to their own written draft, then juxtapose it with each AI suggestion, adjudicate accept/reject with a written justification of which is better and why, and revise their text accordingly — running the commit-compare-critique-revise cycle per suggestion

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Receive AI suggestions** (present feedback): [Provide Feedback](../elements/provide-feedback.md). Receive AI-generated writing feedback on their draft.
2. **Per-suggestion decision** (force decision): [Decision-Making](../elements/decision-making.md). Make a separate accept/reject decision for each AI suggestion.
3. **Written justification** (elicit justification): [Justification](../elements/justification.md). Write a brief justification articulating the reasoning behind each adoption decision.

## Related Designs
- 

## Examples
-

## Key Sources
- Yan Tao, Jennifer Meyer & René F. Kizilcec. (2026). Think Before You Accept: Can Written Justification Reduce Uncritical Uptake of AI Writing Suggestions? Preprint. Under review. https://arxiv.org/abs/2609.23936
