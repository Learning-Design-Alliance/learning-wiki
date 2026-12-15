---
type: design
id: java-cross-curriculum-experiment-tool
title: Java as the shared experimental tool across the programming curriculum, with the object-oriented course moved to the third semester
description: "The revised plan offers object-oriented programming in the third semester \"ahead of the old plan\", using Java with 3 credits (36 theory hours, 36 experiment hours) instead of the previous 54 theory and 28 experiment h..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: guowu-yuan-2021
    resource: "https://doi.org/10.1109/TMI.2021.3068404"
    title: "Guowu Yuan, Bing Kong, Haiyan Ding, Jixian Zhang, Yang Zhao. (2021). Teaching Reform and Exploration on Object-Oriented Programming. https://doi.org/10.1109/TMI.2021.3068404"
    author: Guowu Yuan, Bing Kong, Haiyan Ding, Jixian Zhang, Yang Zhao
---

# Java as the shared experimental tool across the programming curriculum, with the object-oriented course moved to the third semester

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The revised plan offers object-oriented programming in the third semester "ahead of the old plan", using Java with 3 credits (36 theory hours, 36 experiment hours) instead of the previous 54 theory and 28 experiment hours. Java is positioned as the experiment tool for later courses: Table I maps Java APIs (ArrayList/LinkedList, Thread/Runnable, JDBC, TCP Socket, etc.) to data structures, operating systems, databases and computer networks, and Table II schedules at least one programming-related course in every semester of the four years.

## Design Implications

### Context
#### Requirements
- Programming courses offered in each semester so the third-semester Java course supports subsequent courses
#### Constraints
- Describes one institution's (Yunnan University) curriculum; effects on later-course performance are not evaluated

### Target Learners
- computer science and technology undergraduates

### Learning Goals
- object-oriented design and programming skill reinforced throughout the curriculum

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Third-semester OOP with Java** (foundation): [Practice](../elements/practice.md). Takes the object-oriented programming course in the third semester, using Java with 36 theory and 36 experiment hours.
2. **Java across later courses** (transfer): [Application of Knowledge](../elements/application-of-knowledge.md). Uses Java APIs such as ArrayList/LinkedList, Thread/Runnable, JDBC and TCP Socket as the experiment tool in data structures, operating systems, databases and computer networks.
3. **Programming every semester** (reinforcement): [Spaced Repetition](../elements/spaced-repetition.md). Continues with at least one programming-related course in every semester of the four years.

## Related Designs
- 

## Examples
-

## Key Sources
- Guowu Yuan, Bing Kong, Haiyan Ding, Jixian Zhang, Yang Zhao. (2021). Teaching Reform and Exploration on Object-Oriented Programming. https://doi.org/10.1109/TMI.2021.3068404
