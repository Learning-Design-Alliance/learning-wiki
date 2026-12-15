---
type: design
id: three-week-simulation-experiment-module-structure
title: Three-week module structure distributing simulation, experiment, and comparison work across days
description: "Each module in the set \"lasts for 3 weeks (21 weeks total for the whole set)\", with work distributed across days: an introduction with starter code and theory reading, homework in which students code models and design..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-18
sources:
  - id: sergey-v-samsonau-2018
    resource: "https://arxiv.org/abs/1804.09264"
    title: "Sergey V. Samsonau. (2018). Computer simulations combined with experiments for calculus-based physics laboratory course. arXiv preprint. https://arxiv.org/abs/1804.09264"
    author: Sergey V. Samsonau
---

# Three-week module structure distributing simulation, experiment, and comparison work across days

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (1 for, 1 mixed) · 2 studies (2 causal), `q2` · 0 of 2 report an effect size · 2 claims rest on one study

## Description
Each module in the set "lasts for 3 weeks (21 weeks total for the whole set)", with work distributed across days: an introduction with starter code and theory reading, homework in which students code models and design experiments, an experimental session, and a final day for comparing, redesigning, and redoing work. Some modules let students schedule freely with instructor-provided starter code on the first days. The pattern fits a 40-minute weekly class slot plus out-of-class work.

## Design Implications

### Context
#### Requirements
- Students need time allocated outside the classroom for coding, reading, and data analysis
- A limited lab schedule motivated the design
#### Constraints
- Grain: operates at the level of a multi-week lab unit within a year-long physics course

### Target Learners
- advanced high school physics students
- college physics students

### Learning Goals
- iterating between modeling and experimentation
- managing an extended open-ended project

### Claims

- [Distributing mathematics practice over three days instead of one helped seventh graders at one and six weeks, but third graders only at one week](../claims/distributed-math-practice-grade3-grade7-classroom.md) [+W]
- [Distributing pre-class video links three days versus two weeks in advance produced no significant difference in viewing rates](../claims/link-timing-no-significant-viewing-difference.md) [~W]

## Patterns Used
- [Simulate-Then-Authenticate](../patterns/simulate-then-authenticate.md): running its theory→model→real-experiment arc across the module's days: theory reading with starter code in the introduction, students coding models as simulation homework, then an experimental session checking the models against reality
- [Generate-Compare-Revise Cycles](../patterns/generate-compare-revise-cycles.md): the final day's comparing, redesigning, and redoing work, where students juxtapose their coded models with experimental results and revise them

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Introduction** (orient): [Assigned Readings](../elements/assigned-readings.md). Opens each module with theory reading and instructor-provided starter code.
2. **Model-building homework** (build): [Simulation](../elements/simulation.md). Students code models as simulation homework and design experiments.
3. **Experimental session** (test): [Experimentation](../elements/experimentation.md). An experimental session checks the students' coded models against reality.
4. **Final comparison day** (revise): [Model Revision](../elements/model-revision.md). Students compare, redesign, and redo their work.

## Related Designs
- 

## Examples
-

## Key Sources
- Sergey V. Samsonau. (2018). Computer simulations combined with experiments for calculus-based physics laboratory course. arXiv preprint. https://arxiv.org/abs/1804.09264
