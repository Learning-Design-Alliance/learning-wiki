---
type: design
id: ovarian-cancer-advance-care-planning-website
title: Ovarian cancer advance care planning website with personalized Learning Library, advance directive tool, palliative care decision tool, and symptom tracking
description: A HIPAA-compliant educational website for women with ovarian cancer whose primary goal was increasing advance care planning by encouraging completion of an advance healthcare directive and consultation with palliative...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-22
sources:
  - id: mcclellan-ma-2016
    resource: "https://doi.org/10.1080/10447318.2016.1140528"
    title: "McClellan MA, Karumur RP, Vogel RI, Petzel SV, Cragg J, Chan D, Jacko JA, Sainfort F, Geller MA. (2016). Designing an Educational Website to Improve Quality of Supportive Oncology Care for Women with Ovarian Cancer: An Expert Usability Review and Analysis. International Journal of Human-Computer Interaction. https://doi.org/10.1080/10447318.2016.1140528"
    author: McClellan MA, Karumur RP, Vogel RI, Petzel SV, Cragg J, Chan D, Jacko JA, Sainfort F, Geller MA
---

# Ovarian cancer advance care planning website with personalized Learning Library, advance directive tool, palliative care decision tool, and symptom tracking

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A HIPAA-compliant educational website for women with ovarian cancer whose primary goal was increasing advance care planning by encouraging completion of an advance healthcare directive and consultation with palliative care. Its "Basic modules included a Learning Library with information on various topics personalized to the user's disease phase (newly diagnosed, remission, recurrent disease) and desired level of information; a tool guiding users through completing their own advance healthcare directive; a Palliative Care decision tool"; plus an Action Plan, Distress Thermometer, Journal, Discussion Forum, and a Question-for-your-Provider form. It was built on ASP.NET 4.0 with SQL Server 2008 and evaluated in a randomized clinical trial.

## Design Implications

### Context
#### Requirements
- Secure handling of private health information with adherence to HIPAA rules, since the website captures private health information
- Personalization to the user's disease phase and desired level of information, described as an important factor in the success of patient education programs
#### Constraints
- The article states few cancer websites incorporate personalization and none would be considered a true management suite for ovarian cancer

### Target Learners
- Women with Stage III/IV or recurrent epithelial ovarian, primary peritoneal or fallopian tube cancer, mostly older adults

### Learning Goals
- Advance care planning, including completing an advance healthcare directive and consulting palliative care
- Understanding personalized cancer and treatment information and tracking emotional and cancer-related symptoms

### Claims
- [Initial Review 63 Percent Lowest Categories](../claims/initial-review-63-percent-lowest-categories.md) [+M]
- [Usability Score Improved 63 To 73](../claims/usability-score-improved-63-to-73.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Personalized Learning Library** (inform): [Adaptive Learning](../elements/adaptive-learning.md). Read cancer information topics matched to disease phase and desired level of information.
2. **Advance Directive Tool** (guide): [Provide guidance](../elements/provide-guidance.md). Complete their own advance healthcare directive with step-by-step tool guidance.
3. **Palliative Care Decision** (decide): [Decision-Making](../elements/decision-making.md). Weigh consultation with palliative care using the decision tool.
4. **Symptom and Emotion Tracking** (monitor): no wiki element named. Track emotional and cancer-related symptoms in the Action Plan, Distress Thermometer and Journal.
5. **Forum and Provider Question** (engage): [Question Formulation](../elements/question-formulation.md). Discuss with peers and prepare a question to ask their provider.

## Principles Applied
- [Personalization](../principles/personalization.md)

## Related Designs
- 

## Examples
-

## Key Sources
- McClellan MA, Karumur RP, Vogel RI, Petzel SV, Cragg J, Chan D, Jacko JA, Sainfort F, Geller MA. (2016). Designing an Educational Website to Improve Quality of Supportive Oncology Care for Women with Ovarian Cancer: An Expert Usability Review and Analysis. International Journal of Human-Computer Interaction. https://doi.org/10.1080/10447318.2016.1140528
