---
type: design
id: element-dynamic-pairing-co-orchestration-ecosystem
title: A co-orchestration technology ecosystem combining intelligent tutoring systems, peer tutoring, and a teacher-facing orchestration tool.
description: The article describes a technology ecosystem for dynamic combinations of individual and collaborative learning.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-12
sources:
  - id: kexin-bella-yang-2026
    resource: "https://doi.org/10.1145/3816902"
    title: "Kexin Bella Yang, Menghan Liu, Liyi Xu, Nikol Rummel, and Vincent Aleven. (2026). Balancing Teacher and Student Agency: Co-Orchestration Tool Design Supporting Real-Time Dynamic Pairing. https://doi.org/10.1145/3816902"
    author: Kexin Bella Yang, Menghan Liu, Liyi Xu, Nikol Rummel, and Vincent Aleven
---

# A co-orchestration technology ecosystem combining intelligent tutoring systems, peer tutoring, and a teacher-facing orchestration tool.

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article describes a technology ecosystem for dynamic combinations of individual and collaborative learning. It consists of "two intelligent tutoring systems and a teacher-facing co-orchestration tool that allows dynamic pairing." The orchestration tool helps teachers make real-time, data-informed decisions about when students should switch between learning modes, using rule-based pairing suggestions based on Bayesian Knowledge Tracing, knowledge distance, and student struggle status.

## Design Implications

### Context
#### Requirements
- An ITS for individual algebra practice, a peer-tutoring system for collaborative work, and a teacher-facing tool with access to real-time learning analytics.
#### Constraints
- Designed for algebra and equation-solving content.

### Target Learners
- K-12 mathematics students

### Learning Goals
- algebra equation solving
- peer tutoring
- collaborative problem-solving

### Claims

- [After pairing, both groups favored saving progress over abrupt transitions and trusted data-informed future pairing over student-only ratings.](../claims/claim-post-pairing-progress-and-data-informed-pairing.md) [+W]
- [During pairing, both teachers and students favored shared decision-making over full student control for roles, partners, and collaboration content.](../claims/claim-shared-control-roles-and-content.md) [+W]

## Patterns Used
- [AI Tutoring](../patterns/ai-tutoring.md): running individual algebra practice through step-based ITSs, with the orchestration tool deciding when peer (human) tutoring takes over

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Individual ITS practice** (practice individually): no wiki element named. Practice algebra equation solving individually in the intelligent tutoring system.
2. **Data-informed pairing decision** (assess readiness): no wiki element named. Let the orchestration tool turn knowledge-tracing data into real-time pairing suggestions for the teacher.
3. **Shared pairing decisions** (share control): [Collaborative Decision-Making](../elements/collaborative-decision-making.md). Share with the teacher the decisions about roles, partners, and collaboration content.
4. **Peer-tutoring collaboration** (collaborate): [Peer Teaching](../elements/peer-teaching.md). Switch into the peer-tutoring system to work on the algebra content together.
5. **Save progress and re-pair** (transition): no wiki element named. Save progress when leaving paired work so the next pairing can be data-informed rather than abrupt.

## Related Designs

- [A three-stage design space for hybrid control in dynamic pairing: before, during, and after pairing up.](theory-three-stage-hybrid-control-design-space.md)
- [Intelligent tutoring systems as three-model architectures operationalizing formative assessment](its-three-core-components-architecture.md)
- [Intelligent tutoring system for fractions used in individual, collaborative, and combined learning conditions](fractions-its-collaborative-combined-conditions-element.md)

## Examples
-

## Key Sources
- Kexin Bella Yang, Menghan Liu, Liyi Xu, Nikol Rummel, and Vincent Aleven. (2026). Balancing Teacher and Student Agency: Co-Orchestration Tool Design Supporting Real-Time Dynamic Pairing. https://doi.org/10.1145/3816902
