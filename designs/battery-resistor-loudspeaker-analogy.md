---
type: design
id: battery-resistor-loudspeaker-analogy
title: Battery-resistor-loudspeaker analogy for measurement uncertainty
description: The article proposes a thought experiment in which measurement noise is modeled as a random voltage source in series with an ideal battery, feeding an ideal resistive loudspeaker, so the uncertainty becomes literally...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: gabriel-l-a-de-sousa-george-c-cardoso-2018
    resource: "https://arxiv.org/abs/1611.03425v6"
    title: "Gabriel L. A. de Sousa & George C. Cardoso. (2018). A battery-resistor analogy for further insights on measurement uncertainties. https://arxiv.org/abs/1611.03425v6"
    author: "Gabriel L. A. de Sousa & George C. Cardoso"
---

# Battery-resistor-loudspeaker analogy for measurement uncertainty

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article proposes a thought experiment in which measurement noise is modeled as a random voltage source in series with an ideal battery, feeding an ideal resistive loudspeaker, so the uncertainty becomes literally audible. In this framework "the acoustic power of the noise is the variance of quantity being measured", while the statistical distribution of the noise corresponds to the timbre of the sound. The circuit lets introductory laboratory students derive the variance as mean noise power, the quadrature addition of uncorrelated uncertainties, and the square-root-of-n scaling of the uncertainty of the mean from basic electric-power arguments rather than advanced statistics.

## Design Implications

### Context
#### Requirements
- Rudimentary concepts of electric power and summation notation, which the article names as the only background knowledge needed to follow the arguments.
#### Constraints
- The analogies are directly valid for sums and differences of quantities with uncertainties; propagation through an arbitrary function requires extending the power argument via partial derivatives or finite differences.

### Target Learners
- introductory laboratory students

### Learning Goals
- physical intuition about measurement uncertainties
- interpreting standard deviation and uncertainty of the mean
- adding uncertainties of uncorrelated quantities

### Claims
- Variance Is Mean Power Of Fluctuations [+W]
- Uncorrelated Uncertainties Add Quadratically [+W]
- Sd Interpretation Depends On Noise Distribution [+W]
- Uncertainty Of Mean Insensitive To Noise Distribution [+W]

## Patterns Used
- [Teaching with Analogies](../patterns/teaching-with-analogies.md): mapping the familiar electric-power circuit onto abstract uncertainty concepts (acoustic power↔variance, timbre↔distribution) so students derive variance, quadrature addition, and sqrt-n scaling, while the constraints state where the analogy breaks down

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Meet the circuit analogy** (anchor): [Analogies](../elements/analogies.md). Encounter measurement noise modeled as a random voltage source in series with an ideal battery feeding a resistive loudspeaker.
2. **Hear the uncertainty** (concretize): no wiki element named. Experience the uncertainty as audible sound, with acoustic power standing for variance and timbre for the noise distribution.
3. **Derive variance as mean power** (derive): no wiki element named. Derive the variance of the measured quantity as the mean power of the noise using basic electric-power arguments.
4. **Add uncorrelated uncertainties** (extend): no wiki element named. Derive the quadrature addition rule for uncorrelated uncertainties from the same power argument.
5. **Scale the uncertainty of the mean** (extend): no wiki element named. Derive the square-root-of-n scaling of the uncertainty of the mean from electric-power reasoning.

## Principles Applied
- [Analogical Reasoning](../principles/analogical-reasoning.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Gabriel L. A. de Sousa & George C. Cardoso. (2018). A battery-resistor analogy for further insights on measurement uncertainties. https://arxiv.org/abs/1611.03425v6
