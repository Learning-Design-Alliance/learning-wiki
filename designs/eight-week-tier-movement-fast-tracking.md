---
type: design
id: eight-week-tier-movement-fast-tracking
title: Eight-week tier movement cycles with fast-tracking and exit rules aligned to report card periods
description: "The study's RTI protocols allowed movement across tiers every 8 weeks in tandem with report card periods."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-01
sources:
  - id: al-otaiba-2015
    resource: "https://www.sree.org"
    title: "Al Otaiba, S., Connor, C. M., Folsom, J. S., Wanzek, J., Greulich, L., Schatschneider, C., & Wagner, R. K. (2015). To Wait in Tier 1 or Intervene Immediately: A Randomized Experiment Examining First Grade Response to Intervention (RTI) in Reading. SREE Spring 2015 Conference. https://www.sree.org"
    author: "Al Otaiba, S., Connor, C. M., Folsom, J. S., Wanzek, J., Greulich, L., Schatschneider, C., & Wagner, R. K"
---

# Eight-week tier movement cycles with fast-tracking and exit rules aligned to report card periods

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The study's RTI protocols allowed movement across tiers every 8 weeks in tandem with report card periods. Students who remained below the 40th percentile on three out of four measures and showed growth slopes below the sample mean moved to a more intensive tier; students successful for two consecutive 8-week periods were exited to a less intensive tier. The design was "unique relative to prior RTI investigations in allowing movement across tiers every 8 weeks ... and in allowing fast tracking to Tier 3 for the most needy students."

## Design Implications

### Context
#### Requirements
- Screening and progress-monitoring assessments administered at each 8-week session
- Local-norm 40th-percentile cut points and sample-mean growth slopes as movement criteria
#### Constraints
- Movement criteria were developed and evaluated in a first-year RTI implementation in one district

### Target Learners
- First-grade students in Tier 1, Tier 2, or Tier 3 reading intervention

### Learning Goals
- Timely intensification of support for non-responders and de-escalation for responders

### Claims

- [Tier3 Immediate Higher Brief Reading](../claims/tier3-immediate-higher-brief-reading.md) [+M]
- [Students initially eligible for Tier 2 in Dynamic RTI had significantly higher reading outcomes than Tier 2-eligible students in Typical RTI who had to wait](../claims/tier2-eligible-dynamic-outperform-waiting-tier2.md) [+W]

## Patterns Used
- [Multi-Tier Prevention with Progress Monitoring](../patterns/multi-tier-prevention-with-progress-monitoring.md): running first-grade reading intervention as a three-tier RTI system in which screening, core instruction, and 8-week progress-monitoring cycles feed decision rules that escalate non-responders (including fast-tracking to Tier 3) and exit responders after two consecutive successful periods

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Screening** (placement): [Assess performance](../elements/assess-performance.md). The learner is screened at each 8-week session against local-norm 40th-percentile cut points to set their tier.
2. **Tier instruction** (core instruction): no wiki element named. The learner receives first-grade reading intervention at the intensity of their assigned tier.
3. **Progress monitoring** (monitoring): [Progress Tracking](../elements/progress-tracking.md). The learner's response is progress-monitored across the 8-week cycle on four measures against sample-mean growth slopes.
4. **Escalation** (intensification): no wiki element named. The learner who remains below the 40th percentile on three of four measures with below-mean growth slopes moves to a more intensive tier, fast-tracked to Tier 3 if most needy.
5. **Exit** (de-escalation): [Fading](../elements/fading.md). The learner successful for two consecutive 8-week periods is exited to a less intensive tier.

## Related Designs

- [Dynamic RTI versus Typical RTI: two models for timing assignment to multi-tier reading intervention](dynamic-vs-typical-rti-assignment-models.md)

## Examples
-

## Key Sources
- Al Otaiba, S., Connor, C. M., Folsom, J. S., Wanzek, J., Greulich, L., Schatschneider, C., & Wagner, R. K. (2015). To Wait in Tier 1 or Intervene Immediately: A Randomized Experiment Examining First Grade Response to Intervention (RTI) in Reading. SREE Spring 2015 Conference. https://www.sree.org
