---
type: design
id: cc-self-train-adaptive-learning-system
title: "cc-self-train adaptive learning system: a three-layer hook-based engagement observation and scaffolding adjustment mechanism"
description: The adaptive learning system observes learner engagement quality through keyword-heuristic classification of each learner message into six engagement categories with quality scores from 1 to 5, accumulated in a local...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-10
sources:
  - id: zain-naboulsi-2026
    resource: "https://arxiv.org/abs/2604.17460"
    title: "Zain Naboulsi. (2026). Agentic Education: Using Claude Code to Teach Claude Code. arXiv. https://arxiv.org/abs/2604.17460"
    author: Zain Naboulsi
---

# cc-self-train adaptive learning system: a three-layer hook-based engagement observation and scaffolding adjustment mechanism

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The adaptive learning system observes learner engagement quality through keyword-heuristic classification of each learner message into six engagement categories with quality scores from 1 to 5, accumulated in a local learner profile. Layer 1 is a silent Stop hook that fires after every Claude response and computes streak booleans; Layer 2 injects a teaching note into Claude's context at session start based on the productive/unproductive ratio; Layer 3 adjusts the learner's Effective Level at module boundaries. The article describes "a two-timescale system" in which a slow clock adjusts the persona schedule at module boundaries using aggregate statistics while a fast clock triggers scaffolding changes mid-module using sequential patterns, governed by an asymmetric response principle that is quicker to increase scaffolding than to withdraw it.

## Design Implications

### Context
#### Requirements
- Operates entirely through Claude Code's hook system with no external dependencies, no API calls for observation, and no web backend
#### Constraints
- Observation uses keyword heuristics rather than LLM-based classification, so individual classifications are noisy; Effective Level changes occur only at module boundaries; level changes are silent to the student

### Target Learners
- developers learning an agentic AI coding tool through the cc-self-train curriculum

### Learning Goals
- sustained productive engagement and appropriately paced scaffolding during tool-mastery learning

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Session-start note** (guide): [Provide guidance](../elements/provide-guidance.md). Receives a teaching note injected into Claude's context at session start, based on the learner's productive/unproductive ratio.
2. **Module work** (practice): no wiki element named. Works through cc-self-train curriculum modules for the agentic AI coding tool, exchanging messages with Claude under active support.
3. **Engagement scoring** (assess): [Assess performance](../elements/assess-performance.md). Has every message silently classified into six engagement categories with quality scores from 1 to 5, accumulated in a local learner profile.
4. **Mid-module scaffolding shift** (scaffold): [Scaffolding: adjusting support to the child's level of development](../elements/scaffolding-adjusted-support-within-zpd.md). Triggers a scaffolding change mid-module when sequential patterns in the engagement data warrant it, on the fast clock.
5. **Module-boundary level change** (adjust): [Adaptive Difficulty](../elements/adaptive-difficulty.md). Moves to the next module with the Effective Level silently adjusted and the persona schedule reset from aggregate statistics, on the slow clock.

## Principles Applied
- [Adaptive Learning](../principles/adaptive-learning.md)
- [Scaffolding and Fading](../principles/scaffolding-and-fading.md)

## Related Designs

- [Closed-loop three-layer interpretable ITS architecture linking multimodal scoring, expressive diagnostics, and conversational coaching](closed-loop-three-layer-interpretable-its-architecture.md)
- [HeuristicEdu: an SFT-then-GRPO alignment pipeline with a three-component heuristic reward for Socratic tutoring](heuristicedu-sft-grpo-pipeline.md)
- [TANDEM radar-tracking simulation training task with 2x2x2 fully crossed experimental design (N = 350)](tandem-radar-simulation-2x2x2-active-learning-experiment.md)
- [cc-self-train auto-updating sync pipeline](../products/cc-self-train-auto-updating-sync-pipeline.md) — how the course's modules are kept in step with the tool they teach

## Examples
-

## Key Sources
- Zain Naboulsi. (2026). Agentic Education: Using Claude Code to Teach Claude Code. arXiv. https://arxiv.org/abs/2604.17460
