---
type: design
id: three-elements-effective-training-realism-control-feedback
title: "Three elements of effective training: realistic exposure, fine control of stimuli, and fine performance feedback"
description: "The article proposes that effective training depends on three major elements: exposure to realistic training scenarios and stimuli, fine control over training stimuli and scenarios (including adjusting difficulty to t..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-17
sources:
  - id: lugrin-j-l-2016
    resource: "https://doi.org/10.3389/fict.2016.00026"
    title: "Lugrin J-L, Latoschik ME, Habel M, Roth D, Seufert C and Grafe S (2016) Breaking Bad Behaviors: A New Tool for Learning Classroom Management Using Virtual Reality. Front. ICT 3:26. https://doi.org/10.3389/fict.2016.00026"
    author: Lugrin J-L, Latoschik ME, Habel M, Roth D, Seufert C and Grafe S
---

# Three elements of effective training: realistic exposure, fine control of stimuli, and fine performance feedback

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q1` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The article proposes that effective training depends on three major elements: exposure to realistic training scenarios and stimuli, fine control over training stimuli and scenarios (including adjusting difficulty to the trainee's current competence and repeating identical stimuli), and fine performance feedback that is fine-grained, unambiguous, and timely. The authors note a compromise between realism and control in real classrooms, where "the unpredictability of a real classroom greatly diminishes any control over the exact nature and difficulty of training stimuli". They designed 3B to combine all three elements in an immersive VR simulation.

## Design Implications

### Context
#### Requirements
- Control of stimuli and provision of feedback would ideally occur in a closed real-time loop between trainer and trainee
#### Constraints
- In real classrooms, feedback is largely restricted to deferred reviews decoupled from the actual situational context

### Target Learners
- Trainee teachers learning classroom management

### Learning Goals
- Adjusting behavior to achieve better results through realistic practice with controlled stimuli and timely feedback

### Claims
- [A first evaluation of 3B confirms its conformance to critical usability requirements including safety and comfort, believability, simplicity, acceptability, extensibility, affordability, and mobility](../claims/3b-first-evaluation-confirms-usability-requirements.md) [+W] — a usability evaluation of the 3B system, not of training outcomes

## Patterns Used
- [Practice with Simulated People](../patterns/practice-with-simulated-people.md): a virtual classroom gives realistic stimuli while keeping fine control over difficulty and repetition, with immediate fine-grained feedback
- [Deliberate Practice](../principles/deliberate-practice.md): difficulty matched to the trainee's current competence, repeated identical stimuli and unambiguous, timely feedback

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Realistic exposure** (immerse): [Simulation](../elements/simulation.md). Faces realistic classroom scenarios and stimuli in the immersive VR simulation.
2. **Controlled practice** (practice): [Practice](../elements/practice.md). Practices classroom management with difficulty matched to current competence and identical stimuli repeated.
3. **Fine feedback** (feedback): [Immediate Feedback](../elements/immediate-feedback.md). Receives fine-grained, unambiguous, timely feedback in a closed real-time loop.

## Related Designs
- [3B: Breaking Bad Behaviors](../products/3b-breaking-bad-behaviors.md) — the virtual classroom built to combine the three elements

## Examples
-

## Key Sources
- Lugrin J-L, Latoschik ME, Habel M, Roth D, Seufert C and Grafe S (2016) Breaking Bad Behaviors: A New Tool for Learning Classroom Management Using Virtual Reality. Front. ICT 3:26. https://doi.org/10.3389/fict.2016.00026
