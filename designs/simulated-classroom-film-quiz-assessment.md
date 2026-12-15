---
type: design
id: simulated-classroom-film-quiz-assessment
title: Simulated classroom assessment with educational films, quizzes, and video/EEG monitoring
description: A laboratory analogue of a classroom used to measure learning, attention, and arousal objectively.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-17
sources:
  - id: beebe-2010
    resource: "https://doi.org/10.1016/j.jadohealth.2010.03.005"
    title: "Beebe, D. W., Rose, D., & Amin, R. (2010). Attention, Learning, and Arousal of Experimentally Sleep-Restricted Adolescents in a Simulated Classroom. The Journal of Adolescent Health. https://doi.org/10.1016/j.jadohealth.2010.03.005"
    author: "Beebe, D. W., Rose, D., & Amin, R"
---

# Simulated classroom assessment with educational films, quizzes, and video/EEG monitoring

> **Design** · [All designs](index.md)
> **Evidence** · 5 claims (5 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 5 claims rest on one study

## Description
A laboratory analogue of a classroom used to measure learning, attention, and arousal objectively. Participants were "seated behind a table" viewing "30-minute educational films presented on a 19-inch television ~6 feet away", then completed 12-item multiple-choice quizzes; a subset was video-recorded and EEG-monitored. Inattentive behavior was coded by a condition-blind rater in 30-second epochs as look-aways of ≥3 consecutive seconds.

## Design Implications

### Context
#### Requirements
- Educational films of developmentally-appropriate content (The Western Tradition series)
- Condition-blind behavioral raters and, for arousal, EEG equipment
#### Constraints
- The authors state the technique "has not been previously validated and warrants psychometric attention"

### Target Learners
- adolescents aged 13.9–16.9 years

### Learning Goals
- learning from educational film content
- classroom attention regulation

### Claims

- [Five nights of sleep restriction cause lower quiz performance in a simulated classroom among adolescents](../claims/sleep-restriction-lowers-simulated-classroom-quiz-scores.md) [+W]
- [Sleep restriction increases objectively coded inattentive behaviors in a simulated classroom](../claims/sleep-restriction-increases-inattentive-classroom-behaviors.md) [+W]
- [Sleep restriction lowers tonic arousal (raises EEG theta power) in a simulated classroom, with a medium effect](../claims/sleep-restriction-lowers-tonic-arousal-classroom.md) [+W]
- [Sleepy behaviors (eyes closed, head down) showed medium-sized but non-significant effects of sleep restriction](../claims/sleepy-behaviors-nonsignificant-medium-effects.md) [+W]
- [Experimental sleep restriction causally extends adolescent sleep-loss effects beyond sleepiness to attention and learning](../claims/sleep-restriction-effects-extend-beyond-sleepiness.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Take the seat** (situate): no wiki element named. Sit behind a table facing the television positioned about six feet away.
2. **Watch the film** (view): no wiki element named. View a 30-minute educational film presented on the television.
3. **Complete the quiz** (assess): [Quizzes](../elements/quizzes.md). Answer a 12-item multiple-choice quiz on the film content.
4. **Be monitored** (record): no wiki element named. For a subset, be video-recorded and EEG-monitored across the session.

## Related Designs

- [CytonRK: a custom head-mounted portable EEG recorder for classroom use](cytonrk-portable-eeg-headset.md)

## Examples
-

## Key Sources
- Beebe, D. W., Rose, D., & Amin, R. (2010). Attention, Learning, and Arousal of Experimentally Sleep-Restricted Adolescents in a Simulated Classroom. The Journal of Adolescent Health. https://doi.org/10.1016/j.jadohealth.2010.03.005
