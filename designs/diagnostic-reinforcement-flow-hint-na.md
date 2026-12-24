---
type: design
id: diagnostic-reinforcement-flow-hint-na
title: Diagnostic-then-reinforcement flow with hint and No Answer options as metacognitive axis
description: "The article's core pedagogical pattern is a flow chart in which a first diagnostic multiple-choice question (correct answer, at least three incorrect answers, a NA option, and a hint option) routes students: correct a..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-28
sources:
  - id: rodríguez-rincón-2025
    resource: "https://doi.org/10.1007/s11423-025-10516-8"
    title: "Rodríguez Rincón, Y., Munárriz, A., Campión Arrastia, M. J., & Goicoechea López-Vailo, M. I. (2025). Instructional design for tutoring on interactive platforms: creating educational interventions overcoming the digital gap. Education Tech Research Dev. https://doi.org/10.1007/s11423-025-10516-8"
    author: "Rodríguez Rincón, Y., Munárriz, A., Campión Arrastia, M. J., & Goicoechea López-Vailo, M. I"
---

# Diagnostic-then-reinforcement flow with hint and No Answer options as metacognitive axis

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 2 studies (1 causal, 1 associational), `q2` · 0 of 2 report an effect size · 2 claims rest on one study

## Description
The article's core pedagogical pattern is a flow chart in which a first diagnostic multiple-choice question (correct answer, at least three incorrect answers, a NA option, and a hint option) routes students: correct answers advance to the next concept; incorrect or NA answers trigger a tutoring process with theory and exercises of progressive difficulty; the hint option displays a theoretical orientation followed by a second diagnostic question of similar difficulty. The article states that "Both hint and NA answer options constitute the metacognitive axis of the model since they allow learners to reflect on whether they have adequate control over the concepts to be reinforced."

## Design Implications

### Context
#### Requirements
- Diagnostic questions must integrate all theories related to the concept so competence can be demonstrated with a single question
- Students must complete all exercises correctly before advancing to the next concept
#### Constraints
- The hint should be a mere orientation and should not include the theory itself

### Target Learners
- university students needing quantitative reinforcement

### Learning Goals
- quantitative concept mastery
- metacognitive self-assessment

### Claims

- [Students given POED two-tier diagnostic feedback read supplementary materials after incorrect answers and then answered correctly, while POEE students tended to retry and repeat errors](../claims/poed-diagnostic-feedback-drives-supplementary-material-use.md) [+M]
- [Process mining shows low performers access solutions more and transition to hints after incorrect submissions more than high performers](../claims/process-mining-transitions-differ-by-quartile.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Diagnostic question** (diagnose): [Multiple-choice retrieval practice questions with competitive alternatives](../elements/multiple-choice-retrieval-questions-with-competitive-alternatives.md). Answer a single diagnostic multiple-choice question that integrates all theories of the concept, with NA and hint options.
2. **Hint orientation** (orient): [Hints](../elements/hints.md). Request a hint that gives a theoretical orientation without presenting the theory itself.
3. **Second diagnostic question** (recheck): [Multiple-choice retrieval practice questions with competitive alternatives](../elements/multiple-choice-retrieval-questions-with-competitive-alternatives.md). Answer a second diagnostic question of similar difficulty after taking the hint.
4. **Tutoring theory** (reteach): [Provide guidance](../elements/provide-guidance.md). Enter a tutoring process that presents the theory after an incorrect or NA answer.
5. **Progressive exercises** (practice): [Adaptive Mastery Learning](../elements/adaptive-mastery-learning.md). Work through exercises of progressive difficulty until every one is answered correctly.
6. **Advance to next concept** (advance): no wiki element named. Move on to the next concept once the diagnostic question is answered correctly.

## Related Designs
- 

## Examples
-

## Key Sources
- Rodríguez Rincón, Y., Munárriz, A., Campión Arrastia, M. J., & Goicoechea López-Vailo, M. I. (2025). Instructional design for tutoring on interactive platforms: creating educational interventions overcoming the digital gap. Education Tech Research Dev. https://doi.org/10.1007/s11423-025-10516-8
