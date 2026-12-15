---
type: design
id: sms-daily-microlearning-message-pattern
title: "SMS microlearning pattern: one concise daily message pairing a peer-performance statistic with teaching points and curated resource links"
description: This pattern delivers brief, focused educational content via one text message per day over a fixed series (13 days in this pilot).
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-05
sources:
  - id: dhanani-zehra-mbbs-2025
    resource: "https://doi.org/10.2196/73821"
    title: "Dhanani Zehra MBBS, Dronamraju Veena MD, Garfield Jamie MD. (2025). Text Message (SMS) Microlearning for Tobacco Use Disorder: Pre-Post Pilot Study of Clinician Confidence. JMIR Medical Education. https://doi.org/10.2196/73821"
    author: Dhanani Zehra MBBS, Dronamraju Veena MD, Garfield Jamie MD
---

# SMS microlearning pattern: one concise daily message pairing a peer-performance statistic with teaching points and curated resource links

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
This pattern delivers brief, focused educational content via one text message per day over a fixed series (13 days in this pilot). Each message "began with the mean performance on the survey of the particular teaching point in question, provided information or management recommendations, and concluded with live links to reference materials and additional reading." Messages were generated from knowledge gaps identified in a formative survey, and the platform tracked link engagement and subscription status. The authors describe the format as low friction, working on any device and easy to consume between tasks.

## Design Implications

### Context
#### Requirements
- A formative needs assessment to identify local knowledge gaps and inform message topics and sequencing
- A commercial SMS platform with privacy compliance and engagement tracking
#### Constraints
- Results may not generalize to settings without reliable SMS access or to clinicians with different baseline training

### Target Learners
- busy clinicians (residents, fellows, faculty, advanced practice providers) at an academic medical center

### Learning Goals
- foundational competencies in tobacco use disorder management, including pharmacotherapy, counseling approaches, and management in special populations

### Claims
- [Sms Microlearning Increased Tobacco Confidence Pilot](../claims/sms-microlearning-increased-tobacco-confidence-pilot.md) [+W]
- [Sms Microlearning Link Engagement 67 Percent](../claims/sms-microlearning-link-engagement-67-percent.md) [+W]

## Patterns Used
- [Spaced Learning](../patterns/spaced-learning.md): distributing brief teaching messages as one daily SMS over a fixed 13-day series rather than a single massed session

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Needs assessment** (Diagnose gaps): [Formative Assessment](../elements/formative-assessment.md). Run a formative survey of clinicians to identify local knowledge gaps that determine message topics and sequencing.
2. **Daily teaching message** (Teach concisely): [Provide guidance](../elements/provide-guidance.md). Send one brief SMS per day over 13 days, opening with peer performance data and giving teaching points and management recommendations.
3. **Curated resources** (Extend reading): no wiki element named. Close each message with live links to reference materials and additional reading learners can pursue.
4. **Engagement tracking** (Monitor uptake): no wiki element named. Track link engagement and subscription status on the SMS platform to gauge learner response.

## Principles Applied
- [Spaced Learning](../principles/spaced-learning.md)
- [Formative Assessment](../principles/formative-assessment.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Dhanani Zehra MBBS, Dronamraju Veena MD, Garfield Jamie MD. (2025). Text Message (SMS) Microlearning for Tobacco Use Disorder: Pre-Post Pilot Study of Clinician Confidence. JMIR Medical Education. https://doi.org/10.2196/73821
