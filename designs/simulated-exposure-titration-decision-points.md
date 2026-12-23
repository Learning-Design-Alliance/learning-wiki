---
type: design
id: simulated-exposure-titration-decision-points
title: Simulated graduated-exposure titration with hierarchy-constrained decision points
description: "This pattern embeds graduated-exposure practice inside a simulated clinical session: the learner repeatedly chooses whether to \"increase exposure difficulty (select an item higher on the hierarchy), decrease the diffi..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: kemp-j-2026
    resource: "https://doi.org/10.2196/80087"
    title: "Kemp J, Rosen A, Kim H, Adams Larsen M, Benito K, Freeman J, Machan J, Tuerk P. (2026). Enhancing Therapist Training in the Delivery of Exposure Therapy for Individuals with Anxiety Disorders Using Virtual Reality Simulation: Randomized Feasibility Trial. JMIR Medical Education. https://doi.org/10.2196/80087"
    author: Kemp J, Rosen A, Kim H, Adams Larsen M, Benito K, Freeman J, Machan J, Tuerk P
---

# Simulated graduated-exposure titration with hierarchy-constrained decision points

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 1 claim rests on one study

## Description
This pattern embeds graduated-exposure practice inside a simulated clinical session: the learner repeatedly chooses whether to "increase exposure difficulty (select an item higher on the hierarchy), decrease the difficulty (select a lower item), or keep it the same." Available options are "restricted to tasks within 2 hierarchy positions above or below the current task," which the article says prevented unrealistic jumps and subtly guided learners toward the gradual titration that characterizes optimal exposure delivery. Patient verbalizations every 15 seconds and state-keyed animations supply the distress cues on which decisions rest, and a post-session feedback graph reviews each decision.

## Design Implications

### Context
#### Requirements
- A preconstructed ordered exposure hierarchy with a distress (SUDS) model that habituates over time under continuous exposure
#### Constraints
- Decisions occur at fixed decision points in a pre-programmed branching structure rather than free-form interaction

### Target Learners
- Therapists in training to deliver exposure therapy

### Learning Goals
- Deliver exposure with gradual, distress-informed titration
- Block avoidance and progress through a fear hierarchy

### Claims
- [Setvr Experiential Improves Self Efficacy Beliefs Not Knowledge](../claims/setvr-experiential-improves-self-efficacy-beliefs-not-knowledge.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Enter simulation** (situate): [Graded Exposure](../elements/graded-exposure.md). Practices graduated exposure inside a simulated clinical session with a virtual patient.
2. **Monitor distress** (observe): no wiki element named. Reads patient verbalizations and state-keyed animations for the distress cues that ground each choice.
3. **Titrate difficulty** (decide): [Decision-Making](../elements/decision-making.md). Repeatedly chooses whether to increase, decrease, or keep exposure difficulty at fixed decision points.
4. **Review decisions** (review): [Provide Feedback](../elements/provide-feedback.md). Sees a post-session feedback graph that reviews each titration decision.

## Related Designs
- 

## Examples
-

## Key Sources
- Kemp J, Rosen A, Kim H, Adams Larsen M, Benito K, Freeman J, Machan J, Tuerk P. (2026). Enhancing Therapist Training in the Delivery of Exposure Therapy for Individuals with Anxiety Disorders Using Virtual Reality Simulation: Randomized Feasibility Trial. JMIR Medical Education. https://doi.org/10.2196/80087
