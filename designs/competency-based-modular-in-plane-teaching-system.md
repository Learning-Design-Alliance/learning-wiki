---
type: design
id: competency-based-modular-in-plane-teaching-system
title: Competency-based modular teaching system for the long-axis in-plane technique
description: "The article introduces a competency-based modular teaching system structured in three steps: training minimum required component skills (needle and probe handling, for both hands), integrating those skills with coordi..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-08
sources:
  - id: kikuchi-m-2021
    resource: "https://doi.org/10.1097/MD.0000000000027201"
    title: "Kikuchi M, Asao T, Tokumine J, Lefor AK, Matsushima H, Andoh H, Tanaka K, Kanamoto M, Ideno Y. (2021). A novel system for teaching the in-plane vascular access technique: a simulation study. Medicine. https://doi.org/10.1097/MD.0000000000027201"
    author: Kikuchi M, Asao T, Tokumine J, Lefor AK, Matsushima H, Andoh H, Tanaka K, Kanamoto M, Ideno Y
---

# Competency-based modular teaching system for the long-axis in-plane technique

> **Design** · [All designs](index.md)
> **Evidence** · 5 claims (3 for, 2 mixed) · 2 studies (1 causal, 1 design), `q2`–`q3` · 0 of 2 report an effect size · 5 claims rest on one study

## Description
The article introduces a competency-based modular teaching system structured in three steps: training minimum required component skills (needle and probe handling, for both hands), integrating those skills with coordinated two-hand motion, and advanced training on simulated vessels varying in depth, size, and direction. Trainees "could repeatedly practice each component skill until it is mastered, and then integrate them as a complete skill set". Evaluation follows integration, and trainees who fail enter feedback-loop training. "Progression is based on acquiring competency in each component and not on time pent practicing the skill", distinguishing it from time-based training.

## Design Implications

### Context
#### Requirements
- Component skills must be mastered and pass evaluation before progression; trainees who fail enter feedback-loop training to acquire the necessary skill
#### Constraints
- Real-time feedback from an instructor cannot be obtained when the system is used for self-learning; difficulty maintaining motivation is an inherent drawback of self-learning systems, per the authors

### Target Learners
- senior physicians
- residents
- nurses novices to the in-plane technique

### Learning Goals
- performing the long-axis in-plane approach for ultrasound-guided vascular access with needle tip visualization and puncture accuracy

### Claims

- [Modular System Increased Puncture Success Rate](../claims/modular-system-increased-puncture-success-rate.md) [+M]
- [Needle Tip Accuracy Improved Shaft Not](../claims/needle-tip-accuracy-improved-shaft-not.md) [+M]
- [Needle Tip Visualization Improved After Training](../claims/needle-tip-visualization-improved-after-training.md) [+M]
- [Pre-test success rates differed by professional role, while puncture accuracy rose from pre-test to post-test for participants after the system, in a single-group pre-post study](../claims/background-skill-level-may-not-affect-acquired-skill.md) [~W]
- [Procedure timing improved for probe positioning but not consistently for time to successful puncture](../claims/timing-improves-start-to-touch-not-puncture-time.md) [~W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Component skill training** (Build basics): [Part-task practice](../elements/part-task-practice.md). Trains the minimum required component skills of needle and probe handling, for both hands, in isolation.
2. **Skill integration** (Combine parts): [Whole-task performance](../elements/whole-task-performance.md). Integrates the mastered component skills into coordinated two-hand motion as a complete skill set.
3. **Advanced simulated training** (Extend difficulty): [Simulation](../elements/simulation.md). Practices the integrated skill on simulated vessels that vary in depth, size, and direction.
4. **Evaluation** (Check mastery): [Assess performance](../elements/assess-performance.md). Evaluates whether each component skill is mastered before allowing progression to the next step.
5. **Feedback-loop training** (Remediate failures): [Provide Feedback](../elements/provide-feedback.md). Sends trainees who fail evaluation into feedback-loop training to acquire the necessary skill.

## Principles Applied
- [Competency-Based Assessment](../principles/competency-based-assessment.md)

## Related Designs

- [Endoscope-equipped simulator with simultaneous endoscopic and ultrasound recording](endoscope-simulator-recording-system-in-plane.md)

## Examples
-

## Key Sources
- Kikuchi M, Asao T, Tokumine J, Lefor AK, Matsushima H, Andoh H, Tanaka K, Kanamoto M, Ideno Y. (2021). A novel system for teaching the in-plane vascular access technique: a simulation study. Medicine. https://doi.org/10.1097/MD.0000000000027201
