---
type: design
id: dynamic-vs-typical-rti-assignment-models
title: "Dynamic RTI versus Typical RTI: two models for timing assignment to multi-tier reading intervention"
description: The article contrasts two assignment models for multi-tier reading intervention.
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

# Dynamic RTI versus Typical RTI: two models for timing assignment to multi-tier reading intervention

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (3 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 3 claims rest on one study

## Description
The article contrasts two assignment models for multi-tier reading intervention. Dynamic RTI "immediately refers grade 1 students with the weakest skills to the most intensive intervention supports (Tier 2 or Tier 3)", whereas Typical RTI "starts all students in Tier 1 and after 8 weeks, decides whether students who did not respond to general instruction in Tier 1 should move to Tier 2". The experiment randomly assigned matched pairs of students within classrooms to one of the two models, holding everything else constant except the timing of supplemental intervention.

## Design Implications

### Context
#### Requirements
- Initial screening in September using teacher reports and multiple screeners with local-norm cut points (below the 40th percentile at the school level)
- Periodic progress monitoring allowing movement across tiers every 8 weeks
#### Constraints
- Studied in seven schools in a mid-size southeastern city during their first year of RTI implementation, with less than 3% Limited English Proficient students

### Target Learners
- First-grade struggling readers

### Learning Goals
- Word reading, decoding, and reading comprehension growth in first grade

### Claims

- [Dynamic Rti Beats Typical Rti Spring Reading](../claims/dynamic-rti-beats-typical-rti-spring-reading.md) [+M]
- [Students initially eligible for Tier 2 in Dynamic RTI had significantly higher reading outcomes than Tier 2-eligible students in Typical RTI who had to wait](../claims/tier2-eligible-dynamic-outperform-waiting-tier2.md) [+W]
- [Students initially eligible for Tier 3 who received Tier 3 intervention immediately achieved higher Brief Reading scores than Tier 3-eligible students who waited until Session 3](../claims/tier3-immediate-higher-brief-reading.md) [+W]

## Patterns Used
- [Multi-Tier Prevention with Progress Monitoring](../patterns/multi-tier-prevention-with-progress-monitoring.md): The design's two RTI models both run the pattern's phases in a first-grade reading setting — universal September screening flags at-risk readers, all students receive core Tier 1 instruction, progress monitoring recurs on a fixed 8-week schedule, and non-responders are escalated to Tier 2 or Tier 3 small-group/intensive intervention — with the design varying only the timing of that escalation

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Universal September screening** (identify risk): [Assess performance](../elements/assess-performance.md). Screens all first graders with teacher reports and multiple screeners against local-norm cut points to flag at-risk readers.
2. **Tier 1 core instruction** (instruct): no wiki element named. Has every student receive core Tier 1 reading instruction.
3. **Eight-week progress monitoring** (monitor): [Formative Assessment](../elements/formative-assessment.md). Tracks each student's response on a fixed 8-week schedule so tiers can change.
4. **Tier escalation** (escalate): no wiki element named. Moves non-responders into Tier 2 or Tier 3 small-group/intensive intervention — immediately under Dynamic RTI, after 8 weeks under Typical RTI.

## Related Designs

- [Eight-week tier movement cycles with fast-tracking and exit rules aligned to report card periods](eight-week-tier-movement-fast-tracking.md)
- [Response to Intervention (RTI) tiered literacy programme with needs analysis, intervention menu and progress tracking tools](rti-tiered-literacy-programme-curee-afa.md)

## Examples
-

## Key Sources
- Al Otaiba, S., Connor, C. M., Folsom, J. S., Wanzek, J., Greulich, L., Schatschneider, C., & Wagner, R. K. (2015). To Wait in Tier 1 or Intervene Immediately: A Randomized Experiment Examining First Grade Response to Intervention (RTI) in Reading. SREE Spring 2015 Conference. https://www.sree.org
