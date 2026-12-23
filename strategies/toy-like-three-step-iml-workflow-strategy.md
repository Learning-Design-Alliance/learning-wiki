---
type: strategy
id: toy-like-three-step-iml-workflow-strategy
title: Use a streamlined three-step, toy-like tangible ML workflow (record data, train, evaluate) to lower barriers for novices
description: "The article recommends designing IML experiences that reduce reliance on GUIs by restricting the workflow to \"three essential steps: providing training data, training the model with the provided data, and evaluating t..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
sources:
  - id: wataru-kawabe-2025
    resource: "https://arxiv.org/abs/2508.00252"
    title: "Wataru Kawabe, Hiroto Fukuda, Akihisa Shitara, Yuri Nakao, and Yusuke Sugano. (2025). TofuML: A Spatio-Physical Interactive Machine Learning Device for Interactive Exploration of Machine Learning for Novices. https://arxiv.org/abs/2508.00252"
    author: Wataru Kawabe, Hiroto Fukuda, Akihisa Shitara, Yuri Nakao, and Yusuke Sugano
---

# Use a streamlined three-step, toy-like tangible ML workflow (record data, train, evaluate) to lower barriers for novices

> **Strategy** · [All strategies](index.md)
> **Evidence** · 4 claims (3 for, 1 mixed) · 1 study (1 qualitative), `q2` · 0 of 1 report an effect size · 4 claims rest on one study

## Description
The article recommends designing IML experiences that reduce reliance on GUIs by restricting the workflow to "three essential steps: providing training data, training the model with the provided data, and evaluating the performance of the trained model". TofuML implements this with a hand-held cuboid device and paper mat so users specify output actions by physical positioning, expressing model outputs through movement, vibration, and lights rather than only on-screen probabilities.

## Design Implications

### Context
#### Requirements
- A resource-constrained but real-time-capable device plus an interaction space that maps ML functions to physical locations
- Training fast enough that it finishes without making users wait for a minute
#### Constraints
- The authors state the comparative study excluded quantitative model-performance assessment because participants defined their own tasks
- Hardware-specific issues such as difficult-to-perceive vibration and durability affected the experience

### Target Learners
- non-expert general users
- young children
- users without prior AI/ML experience

### Target Learning Goals
- experiencing the core ML creation process
- developing intuitive understanding of ML concepts
- generating personal AI application ideas

## Claims

- [After using a hands-on machine learning device, some museum visitors described concrete, data-driven uses of AI and said they could create simple AI if development were made this easy](../claims/attitude-shift-data-driven-ai-ideas.md) [+W]
- [After training a sound classifier with a hands-on device, several museum visitors said they had learned that the quality and quantity of training data affect how well a model works](../claims/novices-realize-data-quality-quantity-matters.md) [+W]
- [In interviews, some participants found a physical machine learning device's movement satisfying, while one felt more irritation when it failed than with the screen version](../claims/physical-embodiment-engagement-and-frustration.md) [~W]
- [In a laboratory comparison, participants preferred the physical TofuML over a functionally matched GUI version on engagement-related dimensions but not ease of use](../claims/tofuml-preferred-over-gui-engagement.md) [+W]

## Related Strategies
- 

## Examples
-

## Key Sources
- Wataru Kawabe, Hiroto Fukuda, Akihisa Shitara, Yuri Nakao, and Yusuke Sugano. (2025). TofuML: A Spatio-Physical Interactive Machine Learning Device for Interactive Exploration of Machine Learning for Novices. https://arxiv.org/abs/2508.00252
