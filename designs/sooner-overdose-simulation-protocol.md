---
type: design
id: sooner-overdose-simulation-protocol
title: SOONER high-fidelity opioid overdose simulation protocol
description: A three-component simulation protocol — standardized video briefing, a staged near-fatal overdose scenario using a Laerdal SimMan® ALS manikin in a staged bedroom, and a PEARLS-adapted debriefing — based on 2015 Ameri...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-07
sources:
  - id: whittall-jonathan-p-2022
    resource: "https://doi.org/10.1371/journal.pone.0270829"
    title: "Whittall Jonathan P., Orkin Aaron M., Handford Curtis, Klaiman Michelle, Leece Pamela, Charles Mercy, Wright Amy, Turner Suzanne, Morrison Laurie J., Strike Carol, Campbell Douglas M. (2022). Resuscitation simulation among people who are likely to witness opioid overdose: Experiences from the SOONER Trial. PLoS ONE. https://doi.org/10.1371/journal.pone.0270829"
    author: Whittall Jonathan P., Orkin Aaron M., Handford Curtis, Klaiman Michelle, Leece Pamela, Charles Mercy, Wright Amy, Turner Suzanne, Morrison Laurie J., Strike Carol, Campbell Douglas M
---

# SOONER high-fidelity opioid overdose simulation protocol

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A three-component simulation protocol — standardized video briefing, a staged near-fatal overdose scenario using a Laerdal SimMan® ALS manikin in a staged bedroom, and a PEARLS-adapted debriefing — based on 2015 American Heart Association bystander resuscitation recommendations. Scenario design and testing was "done with community members who had lived experience with opioid overdose", and performance was video-recorded and scored by two clinicians blinded to allocation.

## Design Implications

### Context
#### Requirements
- Successful resuscitation required participants to administer intranasal naloxone and perform chest compressions, with recognition, positioning, EMS activation and organization also evaluated
#### Constraints
- Designed to mimic a very near-fatal overdose; without prompt intervention the simulated patient would proceed to cardiac arrest and death

### Target Learners
- Non-clinicians at high risk of experiencing or witnessing opioid overdose, aged over 16

### Learning Goals
- Navigating the bystander resuscitation algorithm for opioid overdose

### Claims
- 

## Patterns Used
- [Prebrief-Enact-Debrief Simulation Session](../patterns/prebrief-enact-debrief-simulation-session.md): running the overdose training as a standardized video briefing, an enacted near-fatal overdose scenario on a manikin, and a PEARLS-adapted debriefing

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Video prebrief** (Prepare): no wiki element named. Watches a standardized video briefing that sets up the overdose response before the scenario.
2. **Overdose scenario enactment** (Enact): [Simulation](../elements/simulation.md). Responds to a near-fatal overdose on a SimMan ALS manikin in a staged bedroom, administering intranasal naloxone and performing chest compressions.
3. **PEARLS-adapted debrief** (Reflect): [Debrief](../elements/debrief.md). Examines what happened in the enacted scenario through a PEARLS-adapted debriefing.
4. **Scored performance review** (Assess): [Assess performance](../elements/assess-performance.md). Has the video-recorded resuscitation performance scored by two clinicians blinded to allocation.

## Related Designs
- 

## Examples
-

## Key Sources
- Whittall Jonathan P., Orkin Aaron M., Handford Curtis, Klaiman Michelle, Leece Pamela, Charles Mercy, Wright Amy, Turner Suzanne, Morrison Laurie J., Strike Carol, Campbell Douglas M. (2022). Resuscitation simulation among people who are likely to witness opioid overdose: Experiences from the SOONER Trial. PLoS ONE. https://doi.org/10.1371/journal.pone.0270829
