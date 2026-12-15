---
type: design
id: sequenced-pdh-concept-buildup-pattern
title: "Sequenced build-up from tuning curve to locking: observing the cavity reflection phase shift before implementing Pound-Drever-Hall feedback"
description: "The experiment is structured as a cumulative sequence: students first observe the oscillator tuning curve, then the cavity resonance and coupling conditions, then the real and imaginary parts of the reflection coeffic..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-23
sources:
  - id: c-e-liekhus-schmaltz-and-j-d-d-martin-2011
    resource: "https://arxiv.org/abs/1108.0960"
    title: "C. E. Liekhus-Schmaltz and J. D. D. Martin. (2011). Understanding Pound-Drever-Hall locking using voltage controlled radio-frequency oscillators: An undergraduate experiment. arXiv. https://arxiv.org/abs/1108.0960"
    author: C. E. Liekhus-Schmaltz and J. D. D. Martin
---

# Sequenced build-up from tuning curve to locking: observing the cavity reflection phase shift before implementing Pound-Drever-Hall feedback

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The experiment is structured as a cumulative sequence: students first observe the oscillator tuning curve, then the cavity resonance and coupling conditions, then the real and imaginary parts of the reflection coefficient via mixing, then modulation sidebands, and finally implement the Pound-Drever-Hall technique. The article states that directly observing the phase shift "reinforces" the basis of the technique, since this observation is difficult in the optical domain due to short wavelengths.

## Design Implications

### Context
#### Requirements
- RF equipment that permits direct observation of the cavity reflection phase shift with an unmodulated source
- An adjustable delay line or phase shifter to set the reference phase for observing Re(Γ) and Im(Γ)
#### Constraints
- In an abbreviated single session the authors omit the investigation of voltage controlled oscillator modulation and the Pound-Drever-Hall error signal, locking instead with the interferometric technique

### Target Learners
- senior undergraduate physics students

### Learning Goals
- understanding the phase change in the cavity reflection coefficient that underlies Pound-Drever-Hall locking
- connecting frequency modulation to sideband generation

### Claims
- Pdh Error Signal Theory Agreement Discrepancies [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Oscillator tuning curve** (observe): [Observation](../elements/observation.md). Students first observe the oscillator tuning curve.
2. **Cavity resonance and coupling** (observe): [Observation](../elements/observation.md). Students then observe the cavity resonance and coupling conditions.
3. **Reflection coefficient quadratures** (observe): [Observation](../elements/observation.md). Students observe the real and imaginary parts of the reflection coefficient via mixing.
4. **Modulation sidebands** (observe): no wiki element named. Students observe modulation sidebands, connecting frequency modulation to sideband generation.
5. **Pound-Drever-Hall locking** (implement): [Act](../elements/act.md). Students finally implement the Pound-Drever-Hall technique (locking interferometrically in an abbreviated session).

## Related Designs
- 

## Examples
-

## Key Sources
- C. E. Liekhus-Schmaltz and J. D. D. Martin. (2011). Understanding Pound-Drever-Hall locking using voltage controlled radio-frequency oscillators: An undergraduate experiment. arXiv. https://arxiv.org/abs/1108.0960
