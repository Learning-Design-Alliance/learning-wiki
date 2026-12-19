---
type: design
id: video-modeling-pedagogy-douglas-brown
title: Video modeling pedagogy with dynamic particle models
description: "Video modeling, a pedagogical approach by Douglas Brown, couples computer model building with traditional video analysis: students build dynamic particle models driven by data from video analysis and test their mental..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: loo-kang-wee-2015
    resource: "http://iwant2study.org/ospsg/index.php/interactive-resources/physics/02-newtonian-mechanics/01-kinematics/174-projectile-motion"
    title: "Loo Kang WEE, Charles CHEW, Giam Hwee GOH, Samuel TAN, Tat Leong LEE. (2015). Using Tracker as a Pedagogical Tool for Understanding Projectile Motion. http://iwant2study.org/ospsg/index.php/interactive-resources/physics/02-newtonian-mechanics/01-kinematics/174-projectile-motion"
    author: Loo Kang WEE, Charles CHEW, Giam Hwee GOH, Samuel TAN, Tat Leong LEE
---

# Video modeling pedagogy with dynamic particle models

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q1` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
Video modeling, a pedagogical approach by Douglas Brown, couples computer model building with traditional video analysis: students build dynamic particle models driven by data from video analysis and test their mental models "by juxtaposing their mental models against the analysis of real life videos". In this article the approach lets students refute impetus-style misconceptions of projectile motion by iteratively improving models until they match the real video, producing what the authors call Eureka experiences.

## Design Implications

### Context
#### Requirements
- The article states that only after the determination of the variables through video analysis can the pedagogical advantage of video modeling be tapped, so model values must come from prior video analysis.
#### Constraints
- The misconceptions addressed are those the article discusses: a non-zero x-direction force, a positive y-direction force, and significant air resistance at low velocity.

### Target Learners
- GCE Advanced Level and Ordinary Level physics students in Singapore junior colleges and high schools

### Learning Goals
- testing and refining personal theories of motion against real-world evidence
- overcoming projectile motion misconceptions

### Claims
- [Dynamic Particle Model Refutes Impetus Misconceptions](../claims/dynamic-particle-model-refutes-impetus-misconceptions.md) [+W]
- Air Drag Negligible Low Velocity Projectile [+M]

## Patterns Used
- [Modeling Cycle](../patterns/modeling-cycle.md): students construct dynamic particle models of projectile motion, use them to generate predictions, and iteratively compare and revise the model against real video-analysis data until discrepancies (impetus-style misconceptions) are resolved

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Video analysis** (grounding): [Data Analysis](../elements/data-analysis.md). Analyze real-life projectile videos to determine the variables that must drive the model.
2. **Model building** (construction): [Simulation](../elements/simulation.md). Build dynamic particle models of projectile motion driven by the video-analysis data.
3. **Prediction** (predicting): [Prediction](../elements/prediction.md). Use the constructed models to generate predictions about the motion.
4. **Juxtaposition with video** (testing): [Evidence-Based Reasoning](../elements/evidence-based-reasoning.md). Juxtapose their mental models against the analysis of the real-life video.
5. **Iterative model revision** (refinement): [Model Revision](../elements/model-revision.md). Improve the model iteratively until it matches the real video and impetus-style discrepancies are resolved.

## Related Designs
- 

## Examples
-

## Key Sources
- Loo Kang WEE, Charles CHEW, Giam Hwee GOH, Samuel TAN, Tat Leong LEE. (2015). Using Tracker as a Pedagogical Tool for Understanding Projectile Motion. http://iwant2study.org/ospsg/index.php/interactive-resources/physics/02-newtonian-mechanics/01-kinematics/174-projectile-motion
