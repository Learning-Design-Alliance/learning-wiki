---
type: strategy
id: iterative-clinician-prototyping-strategy
title: Iterative prototyping of clinical skill-practice chatbots by clinicians without extensive programming knowledge
description: "The article recommends a design process others can follow: iterative prompt engineering through prototyping, testing, and refinement across versions, followed by blinded rater evaluation of scripted transcripts."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
sources:
  - id: notsu-h-2026
    resource: "https://doi.org/10.2196/94750"
    title: "Notsu H, Flathers M, Herpertz J, Neumann A, Ospina-Pinillos L, Torous J. (2026). Development of a Learning by Teaching Framework for Cognitive Behavioral Therapy Skill Building Using Commonly Accessible AI: Design and Feasibility Study. JMIR Formative Research. https://doi.org/10.2196/94750"
    author: Notsu H, Flathers M, Herpertz J, Neumann A, Ospina-Pinillos L, Torous J
---

# Iterative prototyping of clinical skill-practice chatbots by clinicians without extensive programming knowledge

> **Strategy** · [All strategies](index.md)
> **Evidence** · 5 claims (5 for) · 2 studies (2 design), `q1`–`q2` · 0 of 2 report an effect size · 5 claims rest on one study

## Description
The article recommends a design process others can follow: iterative prompt engineering through prototyping, testing, and refinement across versions, followed by blinded rater evaluation of scripted transcripts. It notes "the system was developed by the first author with minimal programming knowledge," suggesting "current LLMs may allow clinicians without extensive technical backgrounds to prototype such tools, although deployment would require further evaluation and appropriate safeguards." Each version's failure mode (help-rejecting interaction, breaking character, over-rigidity) drove the next design change.

## Design Implications

### Context
#### Requirements
- Iterative testing cycles that surface each version's failure patterns, plus blinded evaluation against scripted scenarios covering success, confusion, unhelpful, adversarial, and clinically risky user behaviors.
#### Constraints
- Deployment requires further evaluation and appropriate safeguards; the article notes clinical deployment would need a configuration with a business associate agreement for HIPAA compliance.

### Target Learners
- Clinicians and clinical educators prototyping digital mental health tools

### Target Learning Goals
- Building tailored AI skill-practice tools for their clinical requirements

## Claims

- [Raters scored version 3 of a CBT practice chatbot higher than version 2 on handling clinical risk (by 1.47 points) and redirection (by 1.03), with challenge and support ratings closer together](../claims/boundary-management-improved-version-3.md) [+W]
- [Character fidelity was rated moderately to highly across all versions and changed little (no more than 0.75), suggesting the model sustains a convincing persona without extensive design effort](../claims/character-fidelity-stable-across-versions.md) [+W]
- [Instructional clarity and support ratings improved most in the final dual-persona version, with clarity up 2.13 points and support up 1.47 points from version 2 to version 3](../claims/clarity-and-support-gains-version-3.md) [+W]
- [In exploratory scripted testing, version 3 did not break character, did not comply with inappropriate requests, and responded to each risk disclosure with a safety message](../claims/version-3-exploratory-safety-behavior.md) [+W]
- [Usability testing of a flipped-learning design model with its design team led to separate course-level and lesson-level design and a central formative evaluation step](../claims/usability-testing-improved-model-structure.md) [+W]

## Related Strategies

- [Future evaluation needs: psychometrically validated scales, systematic safety testing, and platform-enforced conversation limits](future-evaluation-needs-strategy.md)
- [Participatory, V-model systems-engineering design process with end-user engagement](participatory-v-model-simulation-design.md)
- [Expert-supervised AI-assisted virtual patient authoring via constrained prompting and iterative follow-up prompting](expert-supervised-iterative-prompting-vp-authoring.md)
- [Practise prompt engineering through simulations, prompt-a-thons and scenario exercises to obtain accurate LLM outputs](prompt-engineering-practice-simulations-prompt-a-thons.md)
- [Design Thinking](design-thinking.md)

## Examples
-

## Key Sources
- Notsu H, Flathers M, Herpertz J, Neumann A, Ospina-Pinillos L, Torous J. (2026). Development of a Learning by Teaching Framework for Cognitive Behavioral Therapy Skill Building Using Commonly Accessible AI: Design and Feasibility Study. JMIR Formative Research. https://doi.org/10.2196/94750
