---
type: design
id: e-learning-system-dual-mapping-clinical-reasoning
title: E-learning system implementing the cognitive representation approach with simulated cases, dual-mapping tool, and scaffolding
description: "An e-learning system with three main functions: \"a simulated exploratory problem context for learners to interact with the problem and obtain relevant information, a cognitive representation tool that helps learners t..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-10
sources:
  - id: wu-bian-2014
    resource: "https://doi.org/10.3402/meo.v19.25940"
    title: "Wu Bian, Wang Minhong, Johnson Janice M., Grotzer Tina A. (2014). Improving the learning of clinical reasoning through computer-based cognitive representation. Medical Education Online. https://doi.org/10.3402/meo.v19.25940"
    author: Wu Bian, Wang Minhong, Johnson Janice M., Grotzer Tina A
---

# E-learning system implementing the cognitive representation approach with simulated cases, dual-mapping tool, and scaffolding

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
An e-learning system with three main functions: "a simulated exploratory problem context for learners to interact with the problem and obtain relevant information, a cognitive representation tool that helps learners to articulate and represent their problem-solving and knowledge-construction processes, and scaffolding and coaching support". The simulated context works as an interactive virtual patient with case information categorized into patient history, physical examinations, lab tests, imaging records, patient state, and prescription history. A learning flowchart decomposes the process into iterative tasks including performing clinical actions, identifying critical information, recalling and updating knowledge, generating and justifying hypotheses, and making a diagnostic conclusion.

## Design Implications

### Context
#### Requirements
- Face-to-face introduction and demonstration videos before independent use
- A sample case for demonstration and pre-study practice
- Domain experts and an instructor to select and adapt cases
#### Constraints
- The instructor was available to provide only limited support during the 4-week self-study period

### Target Learners
- Senior medical students (Year 3 to Year 5) with little practice with clinical problems

### Learning Goals
- Clinical reasoning in nephrology (kidney disease cases)
- Hypothesis generation, justification, and diagnosis
- Conceptual knowledge construction

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Introduction and demonstration** (orients): [Demonstration](../elements/demonstration.md). Learners are introduced to the system face-to-face and watch demonstration videos before using it independently.
2. **Pre-study practice** (practices): [Guided Practice](../elements/guided-practice.md). Learners try a sample case to practice with the system before studying the real cases.
3. **Explore the simulated case** (investigates): [Simulation](../elements/simulation.md). Learners interact with an interactive virtual patient, obtaining case information such as history, exams, lab tests, and imaging.
4. **Represent thinking** (externalizes): [Creating Visual Representations](../elements/creating-visual-representations.md). Learners use the cognitive representation tool to articulate and represent their problem-solving and knowledge-construction processes.
5. **Iterative reasoning tasks** (reasons): no wiki element named. Following the learning flowchart, learners perform clinical actions, identify critical information, recall and update knowledge, and generate and justify hypotheses.
6. **Diagnostic conclusion** (concludes): [Decision-Making](../elements/decision-making.md). Learners make a diagnostic conclusion for the case.
7. **Scaffolding and coaching** (supports): [Provide guidance](../elements/provide-guidance.md). The system and the limited instructor support provide scaffolding and coaching during the 4-week self-study period.

## Principles Applied
- [Scaffolding](../principles/scaffolding.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Wu Bian, Wang Minhong, Johnson Janice M., Grotzer Tina A. (2014). Improving the learning of clinical reasoning through computer-based cognitive representation. Medical Education Online. https://doi.org/10.3402/meo.v19.25940
