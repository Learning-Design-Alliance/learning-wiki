---
type: design
id: seven-dsa-coursework-activities
title: Seven progressive DSA coursework activities spanning linked-list, stack, queue, list, tree, graph and heap
description: The DSA coursework was organised into seven distinct topics forming learning activities that gradually extended in complexity of programmatic concepts.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-29
sources:
  - id: andre-l-c-barczak-2023
    resource: "https://doi.org/10.1007/s11423-023-10277-2"
    title: "Andre L. C. Barczak, Anuradha Mathrani, Binglan Han, Napoleon H. Reyes. (2023). Automated assessment system for programming courses: a case study for teaching data structures and algorithms. Education Tech Research Dev. https://doi.org/10.1007/s11423-023-10277-2"
    author: Andre L. C. Barczak, Anuradha Mathrani, Binglan Han, Napoleon H. Reyes
---

# Seven progressive DSA coursework activities spanning linked-list, stack, queue, list, tree, graph and heap

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The DSA coursework was organised into seven distinct topics forming learning activities that gradually extended in complexity of programmatic concepts. "The DSA coursework was organised into seven distinct topics related to the different data structures, namely linked-list, stack, queue, list, tree, graph and heap." Table 1 details each activity's task (e.g., adding sparse matrices, evaluating RPNs, Dijkstra shortest path, heap sorting) and the automarker functionality for marking it, including stress tests, infinite-loop checks and tolerance-based verification.

## Design Implications

### Context
#### Requirements
- Activities must be pertinent to each topic since different programming skills apply to different topics/sub-topics
- Exercises need a justified pedagogical foundation formalizing skills and notions pertinent to the algorithmic field
#### Constraints
- Activities gradually extended in complexity to challenge students within one second-year course

### Target Learners
- second-year undergraduate computer science students

### Learning Goals
- algorithmic reasoning and programming practice across core data structures

### Claims
- [Bespoke Dsa Automarker Tool](bespoke-dsa-automarker-tool.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Linked-list activity** (practice): [Practice](../elements/practice.md). Complete the first coursework activity, implementing tasks for the linked-list topic, which the automarker then marks.
2. **Stack activity** (practice): [Practice](../elements/practice.md). Work the stack topic's programming task, the second in the progression of coursework activities.
3. **Queue activity** (practice): [Practice](../elements/practice.md). Tackle the queue topic's task as the third activity in the topic sequence.
4. **List activity** (practice): [Practice](../elements/practice.md). Carry out the list topic's coursework task, continuing the progression through the data structures.
5. **Tree activity** (practice): [Practice](../elements/practice.md). Attempt the tree topic's programming task as complexity of the concepts extends.
6. **Graph activity** (practice): [Practice](../elements/practice.md). Solve the graph topic's task, such as computing shortest paths, under the automarker's checks.
7. **Heap activity** (practice): [Practice](../elements/practice.md). Complete the final, most advanced activity on heaps, such as heap sorting, marked by the automarker.

## Related Designs
- 

## Examples
-

## Key Sources
- Andre L. C. Barczak, Anuradha Mathrani, Binglan Han, Napoleon H. Reyes. (2023). Automated assessment system for programming courses: a case study for teaching data structures and algorithms. Education Tech Research Dev. https://doi.org/10.1007/s11423-023-10277-2
