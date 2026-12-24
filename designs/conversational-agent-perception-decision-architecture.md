---
type: design
id: conversational-agent-perception-decision-architecture
title: Hierarchical perception-analysis-decision-execution conversational-agent architecture with shared LLM backend
description: The article proposes a modular conversational-agent framework in which a perception-analysis-decision-execution loop supports style-conditioned interaction in a serious game.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: ting-tian-2026
    resource: "https://doi.org/10.3390/info17111117"
    title: "Ting Tian, Shuo Tan, Xiaoyu Ren and Jingya Li. (2026). Exploring the Role of Conversational Agents in Immersive Cultural Heritage Serious Games: A User Study of Agent Interaction Styles. Information 17(11), 1117. https://doi.org/10.3390/info17111117"
    author: Ting Tian, Shuo Tan, Xiaoyu Ren and Jingya Li
---

# Hierarchical perception-analysis-decision-execution conversational-agent architecture with shared LLM backend

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (1 for, 1 mixed) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 2 claims rest on one study

## Description
The article proposes a modular conversational-agent framework in which a perception-analysis-decision-execution loop supports style-conditioned interaction in a serious game. As printed: "The system used a hierarchical perception-analysis-decision-execution architecture driven by a shared Deepseek v4 flash foundation model." The NLU module extracts intents and entities, the UST builds a five-dimensional user-state vector, the EPM classifies emotion, the DM performs policy and persona control, and the RG generates responses through a template/dynamic-LLM content router with NLI consistency checking. Module validation on independent development tests reported, for example, NLU accuracy of 77.3% on a 22-sample seven-intent test and EPM seven-class accuracy of 90.5%.

## Design Implications

### Context
#### Requirements
- Independent system prompts and task-specific prompt templates differentiate module functions without requiring separately trained models
- Cultural heritage content grounded in a dedicated knowledge base reviewed by the local cultural heritage authority
#### Constraints
- Policy selection and cross-style switching were an architectural provision, not activated as an experimental manipulation

### Target Learners
- adult game players in immersive cultural heritage environments

### Learning Goals
- contextualized cultural heritage learning
- adaptive dialog support during exploration

### Claims
- [Agent Conditions Outperform No Agent Ueq Heritage Game](../claims/agent-conditions-outperform-no-agent-ueq-heritage-game.md) [+M]
- [Exploratory Player Type Matching Ueq Advantage](../claims/exploratory-player-type-matching-ueq-advantage.md) [~M]

## Related Designs
- 

## Examples
-

## Key Sources
- Ting Tian, Shuo Tan, Xiaoyu Ren and Jingya Li. (2026). Exploring the Role of Conversational Agents in Immersive Cultural Heritage Serious Games: A User Study of Agent Interaction Styles. Information 17(11), 1117. https://doi.org/10.3390/info17111117
