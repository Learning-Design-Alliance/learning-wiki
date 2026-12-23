---
type: strategy
id: ive-vs-nive-selection-violent-crowd-training
title: Choose non-immersive setups when only self-reported emotional responses are needed, and immersive setups for high-fidelity stress-inoculation training that must elicit physiological responses
description: "The article derives an applied selection rule from its own findings: both iVEs and niVEs elicited meaningful self-reported emotional responses to violent crowd behavior, but only iVEs also elicited significant physiol..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
sources:
  - id: massimiliano-pascoli-2026
    resource: "https://doi.org/10.1109/TVCG.2026.3747472"
    title: "Massimiliano Pascoli, Fabio Buttussi, and Luca Chittaro. (2026). Psychophysiological Effects of Violent and Non-Violent Crowd Behavior Simulation in Immersive and Non-Immersive Virtual Environments. IEEE Transactions on Visualization and Computer Graphics. https://doi.org/10.1109/TVCG.2026.3747472"
    author: Massimiliano Pascoli, Fabio Buttussi, and Luca Chittaro
---

# Choose non-immersive setups when only self-reported emotional responses are needed, and immersive setups for high-fidelity stress-inoculation training that must elicit physiological responses

> **Strategy** · [All strategies](index.md)
> **Evidence** · 6 claims (6 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 6 claims rest on one study

## Description
The article derives an applied selection rule from its own findings: both iVEs and niVEs elicited meaningful self-reported emotional responses to violent crowd behavior, but only iVEs also elicited significant physiological responses. The authors state that "Setups for niVEs, which are cheaper and more accessible, may be sufficient to induce self-reported negative affect, valence, and higher arousal", while "For high-fidelity training applications, such as emergency preparedness or stress inoculation, iVEs may therefore provide added value". The strategy is thus a cost-fidelity trade-off decision for designers of crowd-management or emergency-response training systems.

## Design Implications

### Context
#### Requirements
- A virtual simulation of the target scenario (here, the Violent Crowd Behavior Application in a train station) with counterbalanced violent and non-violent conditions
- If physiological outcomes matter, an immersive headset setup able to deliver the simulation at stable frame rate (the article ran at 72 fps on a Meta Quest Pro)
#### Constraints
- Physiological stress responses (SDNN, RMSSD) were higher in the niVE in the non-violent condition, suggesting the immersive setup alone elicits higher stress, possibly from discomfort
- The study used seated, passive bystanders with no social interaction except greeting a friend and the final assault; generalization to interactive training is not tested
- The effect of immersivity was not significant for self-reported valence, dominance, social presence, or plausibility measures

### Target Learners
- Adult trainees in crowd management, evacuation, and emergency response

### Target Learning Goals
- Emotional and physiological stress responses to violent crowd incidents
- Preparedness for emergencies involving crowds

## Claims

- [Heart-rate variability (SDNN and RMSSD) was lower with an immersive headset than with a desktop display, which the authors read as higher physiological stress](../claims/hrv-immersivity-sdnn-rmssd.md) [+W]
- [Immersive VR increases self-reported involvement but not presence overall, with no Violence x Immersivity interaction on presence](../claims/ive-increases-involvement-partial-presence.md) [+W]
- [Violent crowds raise self-reported arousal and immersive displays raise arousal independently of violence](../claims/sam-arousal-violence-immersivity.md) [+W]
- [Violent crowd behavior reduces mean BVP amplitude, indicating a stress-related autonomic shift, while the HF interaction showed no significant post hoc differences](../claims/mnbvpa-violence-autonomic-shift.md) [+W]
- [Social presence did not differ significantly across violence or immersivity conditions, supporting the hypothesis of no substantial social presence differences](../claims/social-presence-no-difference-crowd-simulation.md) [+W]
- [Violent crowd behavior reduces perceived realism, general presence, and crowd plausibility compared to non-violent crowd behavior, regardless of immersion](../claims/violent-crowd-reduces-realism-plausibility.md) [+W]

## Related Strategies

- [Select simulator fidelity according to trainee experience level and prefer low-fidelity simulators where equivalent, to use resources efficiently](match-simulator-fidelity-to-trainee-experience-and-budget.md)

## Examples
-

## Key Sources
- Massimiliano Pascoli, Fabio Buttussi, and Luca Chittaro. (2026). Psychophysiological Effects of Violent and Non-Violent Crowd Behavior Simulation in Immersive and Non-Immersive Virtual Environments. IEEE Transactions on Visualization and Computer Graphics. https://doi.org/10.1109/TVCG.2026.3747472
