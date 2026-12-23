---
type: design
id: prescription-writing-serious-game-application
title: Windows-based prescription-writing serious game with 24 validated clinical scenarios and a life-point feedback system
description: "A Windows application developed in this study that presents users with \"Ten pre-selected clinical scenarios, randomly chosen by researchers from a pool of 24\" describing oral-disease cases."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: basirat-m-2026
    resource: "https://doi.org/10.1186/s12909-025-08534-4"
    title: "Basirat M, Rasouli SM, Shahrokhi M, Tabari-Khomeiran R. (2026). Effectiveness of an educational application on dental students prescription knowledge: a quasi-experimental study. BMC Medical Education. https://doi.org/10.1186/s12909-025-08534-4"
    author: Basirat M, Rasouli SM, Shahrokhi M, Tabari-Khomeiran R
---

# Windows-based prescription-writing serious game with 24 validated clinical scenarios and a life-point feedback system

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 1 of 1 report an effect size · 2 claims rest on one study

## Description
A Windows application developed in this study that presents users with "Ten pre-selected clinical scenarios, randomly chosen by researchers from a pool of 24" describing oral-disease cases. Users select the correct medication from four options, attending to drug name, form, dosage and administration method; a wrong answer deducts 10 points from a starting 100-point life bar and displays the reason for the error, and a life bar of zero forces a restart. Scenarios were validated by eight dental experts (CVR 0.75, CVI 0.87).

## Design Implications

### Context
#### Requirements
- Users must complete scenarios by choosing the correct medication from four displayed options, attending to the drug's name, form, dosage and method of administration
#### Constraints
- The article reports that one scenario was removed after content-validity assessment, leaving 24; final-year dental students at one Iranian campus were the tested population

### Target Learners
- final-year (fifth or sixth year) dental students

### Learning Goals
- prescription writing and medication selection for patients with oral and dental conditions, including drug form, dosage and administration method

### Claims
- [Serious Game App Raises Dental Prescription Knowledge](../claims/serious-game-app-raises-dental-prescription-knowledge.md) [+M]
- [High Satisfaction Dental Prescription App](../claims/high-satisfaction-dental-prescription-app.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Scenario draw** (present case): [Problem Scenario](../elements/problem-scenario.md). Deals the user one of ten randomly chosen oral-disease clinical scenarios.
2. **Medication choice** (decide): [Decision-Making](../elements/decision-making.md). User picks the correct medication from four options, weighing drug name, form, dosage and administration method.
3. **Error feedback** (correct): [Provide Feedback](../elements/provide-feedback.md). A wrong choice costs 10 of the 100 life points and displays why it was wrong.
4. **Life-bar gate** (gate progress): no wiki element named. Tracks the running life bar and forces a restart of the scenarios when it hits zero.

## Related Designs
- 

## Examples
-

## Key Sources
- Basirat M, Rasouli SM, Shahrokhi M, Tabari-Khomeiran R. (2026). Effectiveness of an educational application on dental students prescription knowledge: a quasi-experimental study. BMC Medical Education. https://doi.org/10.1186/s12909-025-08534-4
