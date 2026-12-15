---
type: design
id: compensatory-admission-weighting-aptitude-test
title: Use a compensatory admission procedure weighting an aptitude test so applicants can offset weaker school-leaving grades with strength on the test
description: "The article describes and evaluates a compensatory local admission procedure in which \"a ranking formula was used that is given in the methods section\", combining the school-leaving GPA with the TMS score so that \"pot..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-09
sources:
  - id: kadmon-guni-2016
    resource: "http://www.egms.de/en/journals/zma/2016-33/zma001006.shtml"
    title: "Kadmon Guni, Kadmon Martina. (2016). Academic Performance of Students with the Highest and Mediocre School-leaving Grades: Does the Aptitude Test for Medical Studies (TMS) Balance Their Prognoses? GMS Journal for Medical Education 33(1):Doc7. http://www.egms.de/en/journals/zma/2016-33/zma001006.shtml"
    author: Kadmon Guni, Kadmon Martina
---

# Use a compensatory admission procedure weighting an aptitude test so applicants can offset weaker school-leaving grades with strength on the test

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (3 for) · 1 study (1 associational), `q2` · 0 of 1 report an effect size · 3 claims rest on one study

## Description
The article describes and evaluates a compensatory local admission procedure in which "a ranking formula was used that is given in the methods section", combining the school-leaving GPA with the TMS score so that "potentially able applicants to compensate for poor school-leaving grades by strength in the TMS as an additional measure of merit". Unlike additive credit schemes, the compensatory formula lets strength on one instrument offset weakness on the other. The study's regression and continuity results support this weighting.

## Design Implications

### Context
#### Requirements
- The aptitude test must be administered and scored (TMS standardised with mean 100, SD 10) and combined with the school-leaving GPA in a ranking formula
- Only better than average TMS scores were considered in the formula as implemented
#### Constraints
- The article states the observed absence of a clear GPA relationship "may be restricted to the study groups and cannot be generalised at this stage"
- German law requires the school-leaving grade to carry substantial weight in admission decisions

### Target Learners
- Applicants to undergraduate medical training with a wide range of school-leaving grades

### Learning Goals
- Selection of applicants with potential for academic success and continuity in the medical program

### Claims
- [Tms Predicts Preclinical Performance Better Than Gpa](../claims/tms-predicts-preclinical-performance-better-than-gpa.md) [+M]
- [Tms Predicts Study Continuity Gpa Does Not](../claims/tms-predicts-study-continuity-gpa-does-not.md) [+M]
- [Mediocre Leavers High Tms Match Best Leavers](../claims/mediocre-leavers-high-tms-match-best-leavers.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **School-leaving grades** (credential): no wiki element named. Supplies the school-leaving GPA as the first measure of merit.
2. **Aptitude test** (assessment): [Assess performance](../elements/assess-performance.md). Sits the standardised TMS as an additional measure of merit.
3. **Compensatory ranking** (weighting): no wiki element named. A ranking formula combines both scores so strength on one offsets weakness on the other.
4. **Selection** (admission): no wiki element named. Admits applicants to undergraduate medical training by the weighted ranking.

## Related Designs
- 

## Examples
-

## Key Sources
- Kadmon Guni, Kadmon Martina. (2016). Academic Performance of Students with the Highest and Mediocre School-leaving Grades: Does the Aptitude Test for Medical Studies (TMS) Balance Their Prognoses? GMS Journal for Medical Education 33(1):Doc7. http://www.egms.de/en/journals/zma/2016-33/zma001006.shtml
