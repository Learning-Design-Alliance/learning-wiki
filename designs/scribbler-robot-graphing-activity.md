---
type: design
id: scribbler-robot-graphing-activity
title: Scribbler 3 robot real-time kinematic graphing activity
description: A real-time graphing laboratory activity in which students receive a verbal motion description, sketch the corresponding position-time graph, draw it in the s2mmsKinematicGUI software, and send it to a small Scribbler...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: stanley-sobolewski-2018
    resource: "https://scholar.google.com/scholar?q=Effect+of+Robot-Kinematic+Activity+on+CLASS+and+TUG-K+Scores+of+Non-Science+Majors"
    title: "Stanley Sobolewski, Brandon Vought, Kathryn Hagood. (2018). Effect of Robot-Kinematic Activity on CLASS And TUG-K Scores of Non-Science Majors. https://scholar.google.com/scholar?q=Effect+of+Robot-Kinematic+Activity+on+CLASS+and+TUG-K+Scores+of+Non-Science+Majors"
    author: Stanley Sobolewski, Brandon Vought, Kathryn Hagood
---

# Scribbler 3 robot real-time kinematic graphing activity

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 mixed) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A real-time graphing laboratory activity in which students receive a verbal motion description, sketch the corresponding position-time graph, draw it in the s2mmsKinematicGUI software, and send it to a small Scribbler 3 robot that "will move according to the graph you draw". The design goal is instantaneous feedback: students see whether the executed motion matched the graph they imagined. It was tested as a treatment for non-science majors in a two-hour lab session.

## Design Implications

### Context
#### Requirements
- A programmable Scribbler 3 robot, the s2mmsKinematicGUI graphing software, and a computer-to-robot connection so a drawn graph can be executed as motion
#### Constraints
- In this study the activity occupied only half an hour and students drew two graphs, which the authors judged too little and too short to affect TUG-K scores

### Target Learners
- non-science majors in a linked lecture-lab conceptual physics course

### Learning Goals
- constructing and interpreting position-time graphs and matching graphs to imagined motion

### Claims
- [Robot Kinematic Activity No Tug K Effect](../claims/robot-kinematic-activity-no-tug-k-effect.md) [~M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Hear motion description** (prompt): no wiki element named. Receive a verbal motion description to be turned into a graph.
2. **Sketch the graph** (externalize): [Representational Drawing](../elements/representational-drawing.md). Sketch the position-time graph matching the described motion.
3. **Draw in software** (digitize): [Creating Visual Representations](../elements/creating-visual-representations.md). Draw the graph in the s2mmsKinematicGUI software.
4. **Run the robot** (execute): [Act](../elements/act.md). Send the drawn graph to the Scribbler 3 robot to execute as motion.
5. **Check the match** (feedback): [Immediate Feedback](../elements/immediate-feedback.md). See whether the executed motion matched the imagined graph.

## Related Designs
- 

## Examples
-

## Key Sources
- Stanley Sobolewski, Brandon Vought, Kathryn Hagood. (2018). Effect of Robot-Kinematic Activity on CLASS And TUG-K Scores of Non-Science Majors. https://scholar.google.com/scholar?q=Effect+of+Robot-Kinematic+Activity+on+CLASS+and+TUG-K+Scores+of+Non-Science+Majors
