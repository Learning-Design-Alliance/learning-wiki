---
type: design
id: ultra-brief-affective-prompts-interpretability
title: Use ultra-brief affective prompts to enrich the psychological interpretability of passive physiological data at minimal participant burden
description: "The article's design guidance is that a single open-ended affective question, answered in the participant's own words, can complement passive wearable sensing by supplying psychological context the sensors cannot reco..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-10
sources:
  - id: tamunotonye-harry-johanna-hidalgo-matthew
    resource: "https://arxiv.org/abs/2605.14360"
    title: "Tamunotonye Harry, Johanna Hidalgo, Matthew Price, Yuanyuan Feng, Kathryn Stanton, Connie Tompkins, Peter Sheridan Dodds, Mikaela Irene Fudolig, Laura Bloomfield, and Christopher Danforth. 2026. A Formative Study of Brief Affective Text as a Complement to Wearable Sensing for Longitudinal Student Health Monitoring. Proc. ACM Interact. Mob. Wearable Ubiquitous Technol. 10, 4, Article 219 (December 2026). https://arxiv.org/abs/2605.14360"
---

# Use ultra-brief affective prompts to enrich the psychological interpretability of passive physiological data at minimal participant burden

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 2 studies (2 associational), `q2` · 0 of 2 report an effect size · 1 claim rests on one study

## Description
The article's design guidance is that a single open-ended affective question, answered in the participant's own words, can complement passive wearable sensing by supplying psychological context the sensors cannot recover. Responses were extremely short — the median was three words — yet still associated with within-person variation in sleep and activity outcomes. The article concludes that "ultra-brief affective prompts enrich the psychological interpretability of passive physiological data at minimal burden", positioning this as a lightweight alternative to infrastructure-intensive sensor-language models.

## Design Implications

### Context
#### Requirements
- A single open-ended concern prompt integrated into an existing study protocol (here, a bimonthly ecological momentary assessment delivered via a study mobile application), paired with concurrent wearable outcome data aggregated over the same two-week window.
#### Constraints
- The concern prompt is negatively valenced by construction, selectively surfacing worry and distress; the authors state findings should be read within that scope.
- The bimonthly interval is a design constraint representing a middle point in the burden-versus-sensitivity tradeoff, not an optimum established by the study.
- Associations are formative and exploratory; none survived correction for multiple comparisons.

### Target Learners
- university students
- first-year university students in longitudinal health monitoring studies

### Learning Goals
- psychological context for physiological monitoring
- early detection of distress
- timely clinical outreach

### Claims
- [Brief Concern Text Associates Within Person Wearable Outcomes](../claims/brief-concern-text-associates-within-person-wearable-outcomes.md) [+W]
- [Topic Classification Null Affective More Signal](../claims/topic-classification-null-affective-more-signal.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Passive sensing** (Monitors physiology): no wiki element named. Wear the study wearable so physiological outcome data accrue passively over each two-week window.
2. **Affective check-in** (Surfaces affect): [Check In](../elements/check-in.md). Answer a single open-ended concern question in their own words every two months via the study mobile application.
3. **Contextualize & detect** (Interprets signals): no wiki element named. Have their few-word worry answers paired with wearable outcomes so the sensor data gain psychological context and distress can be caught early for outreach.

## Related Designs

- [Wearable GSR and heart rate physiological collection system on Raspberry Pi](raspberry-pi-gsr-hr-physiological-collection-system.md)

## Examples
-

## Key Sources
- Tamunotonye Harry, Johanna Hidalgo, Matthew Price, Yuanyuan Feng, Kathryn Stanton, Connie Tompkins, Peter Sheridan Dodds, Mikaela Irene Fudolig, Laura Bloomfield, and Christopher Danforth. 2026. A Formative Study of Brief Affective Text as a Complement to Wearable Sensing for Longitudinal Student Health Monitoring. Proc. ACM Interact. Mob. Wearable Ubiquitous Technol. 10, 4, Article 219 (December 2026). https://arxiv.org/abs/2605.14360
