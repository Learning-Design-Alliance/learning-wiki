---
type: design
id: mobile-vr-respiratory-biofeedback-game-element
title: Mobile all-in-one VR respiratory biofeedback game with controller-based breath tracking and breath-based locomotion
description: "A serious game running on an all-in-one VR headset in which the hand controller placed on the abdomen detects respiration-induced movements, so that \"the respiration-induced movements of the abdomen can be approximate..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-22
sources:
  - id: rockstroh-2021
    resource: "https://doi.org/10.1007/s10055-020-00471-5"
    title: "Rockstroh, C., Blum, J., & Göritz, A. S. (2021). A mobile VR-based respiratory biofeedback game to foster diaphragmatic breathing. Virtual Reality, 25, 539–552. https://doi.org/10.1007/s10055-020-00471-5"
    author: "Rockstroh, C., Blum, J., & Göritz, A. S"
---

# Mobile all-in-one VR respiratory biofeedback game with controller-based breath tracking and breath-based locomotion

> **Design** · [All designs](index.md)
> **Evidence** · 7 claims (7 for) · 1 study (1 design), `q3` · 1 of 1 report an effect size · 7 claims rest on one study

## Description
A serious game running on an all-in-one VR headset in which the hand controller placed on the abdomen detects respiration-induced movements, so that "the respiration-induced movements of the abdomen can be approximated by the relative positional changes of the controller over time". Breathing is embedded twofold: it is reflected in changes in the restorative virtual environment and drives breath-based locomotion along a fixed path through six levels across two stylized landscape types. Slow inhales (≥ 4 s) followed by slow exhales (preferably 6 s; exhale–inhale ratio of 1.5) yield optimal forward force, making conscious diaphragmatic breathing mandatory to progress.

## Design Implications

### Context
#### Requirements
- An all-in-one VR headset with six-degrees-of-freedom head and hand controller tracking; no external sensors, computer or wires are needed.
#### Constraints
- Artificial locomotion without corresponding real-world movement may increase the risk of simulator sickness, mitigated by minimal speed, calm ambience music and breathing itself; mobile graphics rendering limits artistic possibilities.

### Target Learners
- healthy undergraduate adults learning stress-reduction breathing skills

### Learning Goals
- diaphragmatic breathing skill
- breath awareness
- relaxation and stress reduction
- relaxation-related self-efficacy

### Claims

- [Vr Biofeedback Game Increases Objective Diaphragmatic Breathing](../claims/vr-biofeedback-game-increases-objective-diaphragmatic-breathing.md) [+M]
- [Vr Biofeedback Game Increases Breath Awareness](../claims/vr-biofeedback-game-increases-breath-awareness.md) [+M]
- [Perceived ease of performing diaphragmatic breathing rose over the six sessions, with significant increases only in Sessions 3, 5 and 6](../claims/vr-biofeedback-game-ease-of-diaphragmatic-breathing.md) [+W]
- [Each VR training session increased momentary relaxation from pre-session to post-session, equally across sessions](../claims/vr-biofeedback-game-sessions-increase-momentary-relaxation.md) [+W]
- [Self-rated relaxation-related self-efficacy was higher after the six-session VR training than before it, in one uncontrolled pre-post study.](../claims/vr-biofeedback-game-increases-relaxation-self-efficacy.md) [+W]
- [The six-session VR training reduced perceived stress after training relative to untreated baselines](../claims/vr-biofeedback-game-reduces-perceived-stress.md) [+W]
- [The training reduced personal burnout symptoms but did not affect work-related burnout symptoms](../claims/vr-biofeedback-game-personal-not-work-burnout.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Suit up** (prepare): no wiki element named. Puts on the all-in-one headset with the hand controller resting on the abdomen so respiration-induced movements are tracked.
2. **Breathe slowly** (practice): [Learning Mechanic](../elements/learning-mechanic.md). Performs slow diaphragmatic inhales and exhales at the pace that yields optimal forward force.
3. **See the breath** (feedback): [Provide Feedback](../elements/provide-feedback.md). Watches their breathing reflected in changes in the restorative virtual environment.
4. **Ride the breath** (propel): no wiki element named. Converts breath into forward force that carries them along a fixed path through the landscape.
5. **Clear the levels** (progress): no wiki element named. Sustains conscious diaphragmatic breathing, which the design makes mandatory to advance through the six levels.

## Related Designs
- 

## Examples
-

## Key Sources
- Rockstroh, C., Blum, J., & Göritz, A. S. (2021). A mobile VR-based respiratory biofeedback game to foster diaphragmatic breathing. Virtual Reality, 25, 539–552. https://doi.org/10.1007/s10055-020-00471-5
