---
type: strategy
id: lab-built-program-modification-homework-strategy
title: Teach computation via guided lab-built programs that students independently alter to solve modified homework problems, checked against a provided test case before a graded case.
description: The implementation philosophy held that students learn computation by writing a program in a TA-guided laboratory, then altering their own lab-developed program on homework to solve a modified problem, mirroring how r...
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-16
sources:
  - id: caballero-2012
    resource: "https://arxiv.org/abs/1107.5216"
    title: "Caballero, M. D., Schatz, M. F., and Kohlmyer, M. A. (2012). Implementing and assessing computational modeling in introductory mechanics. arXiv. https://arxiv.org/abs/1107.5216"
    author: Caballero, M. D., Schatz, M. F., and Kohlmyer, M. A
---

# Teach computation via guided lab-built programs that students independently alter to solve modified homework problems, checked against a provided test case before a graded case.

> **Strategy** · [All strategies](index.md)
> **Evidence** · 4 claims (4 for) · 2 studies (2 design), `q2`–`q3` · 0 of 2 report an effect size · 2 claims rest on one study

## Description
The implementation philosophy held that students learn computation by writing a program in a TA-guided laboratory, then altering their own lab-developed program on homework to solve a modified problem, mirroring how research scientists reuse code. Each assignment embedded a test case with a given solution that students checked their program against before solving the grading case, which helped students debug and instilled confidence. Eleven of thirteen labs contained computational activities, with one computational homework problem per week.

## Design Implications

### Context
#### Requirements
- Deployable across large lecture sections without assuming prior programming experience
- A lab environment where TAs can check students' completed code before independent homework
#### Constraints
- Weekly online grading covered only final results; grading code for structure and syntax at scale would require additional TA work

### Target Learners
- introductory calculus-based mechanics students, roughly half with no programming experience

### Target Learning Goals
- using Newton's second law iteratively to predict the motion of physical systems with computation

## Claims

- [In a large introductory mechanics course, the majority of students (60.4%) successfully completed a proctored computational modeling evaluation on a novel central force problem after a semester of computational homework.](../claims/computational-evaluation-majority-success-intro-mechanics.md) [+W]
- [Students performed as well on computational modeling homework as on analytic homework, with no statistical difference (84.6% vs. 85.8%).](../claims/analytic-vs-computational-homework-equal-success.md) [+W]
- [Updating momentum with Newton's second law was rarely the fatal difficulty: 69.7% of students with erroneous programs wrote the second law update correctly.](../claims/newton-second-law-update-rarely-the-error.md) [+W]
- [Prior programming experience did not predict success on the proctored computational evaluation.](../claims/prior-programming-experience-no-advantage.md) [+W]

## Related Patterns
- [Use-Modify-Create Progression](../patterns/use-modify-create-progression.md): carries out Modify

## Related Strategies

- [Include a fully solved test case before the graded case in computational homework to support debugging and build confidence](test-case-before-grading-case-homework.md)
- [Provide worked examples during seatwork and homework to increase exposure to problem solving and reduce learning time](worked-examples-seatwork-homework-problem-solving.md)
- [Instructors facing low FCI scores in a reformed curriculum may add homework problems and lab activities more aligned with the assessment's scope.](add-aligned-homework-labs-to-improve-fci.md)
- [Focus computational-modeling instruction on debugging practice, including qualitative analysis, not only correcting procedural mistakes](teach-debugging-and-qualitative-habits-of-mind.md)
- [Relativity lab exercises in which students check whether other metrics fulfill the Einstein equations by modifying the given program sequences](relativity-lab-metric-checking-exercises.md)

## Examples
-

## Key Sources
- Caballero, M. D., Schatz, M. F., and Kohlmyer, M. A. (2012). Implementing and assessing computational modeling in introductory mechanics. arXiv. https://arxiv.org/abs/1107.5216. [doi:10.1103/physrevstper.8.020106](https://doi.org/10.1103/physrevstper.8.020106)
