---
type: design
id: four-activity-vr-emergency-training-arc
title: "Four-activity VR training arc: onboarding, avatar history-taking, algorithm tutorial, then a stressor-laden timed assessment with detailed feedback and unlimited repetition"
description: The VR package is structured as four distinct activities within the virtual environment.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-22
sources:
  - id: abbas-jonathan-r-2025
    resource: "https://doi.org/10.1186/s12893-024-02736-1"
    title: "Abbas Jonathan R., Younis Noorulanne, Johnstone Emily, Rajai Azita, Isba Rachel, Payton Antony, McGrath Brendan A., Tolley Neil, Bruce Iain A. (2025). Use of virtual reality to remotely train healthcare professionals in paediatric emergency tracheostomy skills: protocol for a multi-centre, non-inferiority educational interventional study with historical controls. BMC Surgery 25:25. https://doi.org/10.1186/s12893-024-02736-1"
    author: Abbas Jonathan R., Younis Noorulanne, Johnstone Emily, Rajai Azita, Isba Rachel, Payton Antony, McGrath Brendan A., Tolley Neil, Bruce Iain A
---

# Four-activity VR training arc: onboarding, avatar history-taking, algorithm tutorial, then a stressor-laden timed assessment with detailed feedback and unlimited repetition

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The VR package is structured as four distinct activities within the virtual environment. Onboarding teaches controller interactions and movement; history taking involves a verbal conversation with an AI avatar of the patient's mother to gather information such as tracheostomy insertion date, last suction, allergies, and fasting status; the algorithm tutorial is a stress-free guided, step-by-step walkthrough aligned with the national algorithm card; and the algorithm simulation assessment exposes the user to an emergency with added triggers to simulate high pressure conditions. After assessment, "detailed feedback is provided including the number and sequence of steps performed along with the time taken", and users can repeat the tutorial and assessment until they feel competent.

## Design Implications

### Context
#### Requirements
- An AI avatar capable of verbal question-and-response interaction for the history-taking activity
- Assistive prompts in the tutorial and their removal in the assessment, with a timeframe for the assessment
#### Constraints
- The tutorial scene contains no elements of stress; stressors are introduced only in the assessment section

### Target Learners
- Healthcare staff
- Healthcare students

### Learning Goals
- Following the NTSP blocked tracheostomy emergency algorithm under time pressure
- Taking a relevant clinical history to determine whether the procedure can proceed

### Claims
- Vr Paediatric Tracheostomy Training Package Vrevo [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Onboarding** (Orient): [Procedural Information](../elements/procedural-information.md). Teaches controller interactions and movement in the virtual environment.
2. **Avatar history-taking** (Elicit history): [Simulation](../elements/simulation.md). Runs a verbal question-and-response conversation with the AI avatar of the patient's mother to gather tracheostomy-relevant history.
3. **Algorithm tutorial** (Guide): [Guided Practice](../elements/guided-practice.md). Walks the user through the national algorithm step by step, stress-free, with assistive prompts.
4. **Algorithm simulation assessment** (Assess): [Performance-Based Assessment](../elements/performance-based-assessment.md). Exposes the user to a timed tracheostomy emergency with added triggers to simulate high pressure conditions.
5. **Detailed feedback** (Feedback): [Provide Feedback](../elements/provide-feedback.md). Reports the number and sequence of steps performed along with the time taken.
6. **Repetition** (Practice): [Practice](../elements/practice.md). Lets users repeat the tutorial and assessment until they feel competent.

## Related Designs
- 

## Examples
-

## Key Sources
- Abbas Jonathan R., Younis Noorulanne, Johnstone Emily, Rajai Azita, Isba Rachel, Payton Antony, McGrath Brendan A., Tolley Neil, Bruce Iain A. (2025). Use of virtual reality to remotely train healthcare professionals in paediatric emergency tracheostomy skills: protocol for a multi-centre, non-inferiority educational interventional study with historical controls. BMC Surgery 25:25. https://doi.org/10.1186/s12893-024-02736-1
