---
type: design
id: ksx-four-stage-challenge-sequence
title: Four-stage knowledge challenge sequence synchronized with MOOC learning modules
description: "Each KSX knowledge challenge follows a fixed sequence of four stages: proposal (students submit solutions and earn contribution points), offering (approved stocks are sold in a single-day sealed-bid IPO auction), trad..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-08
sources:
  - id: heusler-andreas-2019
    resource: "https://doi.org/10.1371/journal.pone.0223064"
    title: "Heusler Andreas, Molitor Dominik, Spann Martin. (2019). Knowledge Stock Exchanges increase student success in Massive Open Online Courses. PLoS ONE. https://doi.org/10.1371/journal.pone.0223064"
    author: Heusler Andreas, Molitor Dominik, Spann Martin
---

# Four-stage knowledge challenge sequence synchronized with MOOC learning modules

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
Each KSX knowledge challenge follows a fixed sequence of four stages: proposal (students submit solutions and earn contribution points), offering (approved stocks are sold in a single-day sealed-bid IPO auction), trading (continuous LMSR trading with a five percent-edit-rule allowing shareholders to improve stock content), and evaluation (a judge grades stocks and payoffs are distributed). The article recommends connecting each MOOC learning module with a corresponding challenge so the market progresses with the course, and notes the per-challenge payoff lets students learn trading tactics.

## Design Implications

### Context
#### Requirements
- A precise task description for each challenge, since sourcing solutions requires it
- Supervisor approval of proposed solutions before they become tradable stocks
#### Constraints
- Each challenge with its set of solutions is treated as a separate market, so challenges are independent of one another

### Target Learners
- Adult MOOC participants in higher education

### Learning Goals
- Iterative improvement of knowledge artifacts
- Peer evaluation and market-based quality signaling

### Claims
- Knowledge Stock Exchange Vsm Variant [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Proposal** (submit solutions): [Submission](../elements/submission.md). Students submit solutions to the knowledge challenge and earn contribution points.
2. **Offering** (IPO auction): no wiki element named. Approved solution stocks are sold to participants in a single-day sealed-bid IPO auction.
3. **Trading** (market trading): [Model Revision](../elements/model-revision.md). Shareholders trade continuously and may improve stock content under the five percent-edit-rule.
4. **Evaluation** (graded payoffs): [Assess performance](../elements/assess-performance.md). A judge grades the stocks and payoffs are distributed to participants.

## Related Designs
- 

## Examples
-

## Key Sources
- Heusler Andreas, Molitor Dominik, Spann Martin. (2019). Knowledge Stock Exchanges increase student success in Massive Open Online Courses. PLoS ONE. https://doi.org/10.1371/journal.pone.0223064
