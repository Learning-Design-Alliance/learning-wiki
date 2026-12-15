---
type: design
id: dutch-pre-university-final-examination-system
title: Dutch pre-university final examination system with school-specific and central examination parts
description: The Dutch secondary final examination system awards a diploma on the combined results of multiple subject examinations.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-12
sources:
  - id: pw-van-rijn-2012
    resource: "https://doi.org/10.1080/0969594X.2011.591289"
    title: "P.W. van Rijn, A.A. Béguin & H.H.F.M. Verstralen. (2012). Educational measurement issues and implications of high stakes decision making in final examinations in secondary education in the Netherlands. Assessment in Education: Principles, Policy & Practice. https://doi.org/10.1080/0969594X.2011.591289"
    author: "P.W. van Rijn, A.A. Béguin & H.H.F.M. Verstralen"
---

# Dutch pre-university final examination system with school-specific and central examination parts

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 mixed) · 1 study (1 associational), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The Dutch secondary final examination system awards a diploma on the combined results of multiple subject examinations. "The examinations in the final year consist of a school-specific part and a central part", with the central part developed by Cito under supervision of the College voor Examens. Final grades per subject average school and central grades on a 1.0 to 10.0 scale, are rounded to integers, and a statutory decision rule produces a pass or fail; students take 6 to 14 subjects across four subject profiles.

## Design Implications

### Context
#### Requirements
- Operates under a statutory pass/fail decision rule applied to the list of final grades, and central examinations whose reliability is estimated and published each year.
#### Constraints
- The article states reliability estimates cannot be computed for the school-specific part, and that its analysis is restricted to grades because school examinations differ substantially in composition between schools.

### Target Learners
- pre-university secondary education students in the Netherlands

### Learning Goals
- award of a secondary education diploma and admittance to higher education

### Claims
- [Additional Requirements Increase Failing Percentages](../claims/additional-requirements-increase-failing-percentages.md) [~M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **School-specific examinations** (assess): [Summative Assessment](../elements/summative-assessment.md). Take the school-set examinations in each of their final-year subjects.
2. **Central examination** (assess): [Final Exam](../elements/final-exam.md). Sit the centrally developed examination for each subject.
3. **Grade averaging** (aggregate): no wiki element named. Have school and central grades averaged per subject on the 1.0 to 10.0 scale and rounded to integers.
4. **Pass or fail decision** (decide): no wiki element named. Have the statutory decision rule applied to their list of final grades.
5. **Diploma award** (certify): no wiki element named. Receive the secondary education diploma that grants admittance to higher education.

## Related Designs
- 

## Examples
-

## Key Sources
- P.W. van Rijn, A.A. Béguin & H.H.F.M. Verstralen. (2012). Educational measurement issues and implications of high stakes decision making in final examinations in secondary education in the Netherlands. Assessment in Education: Principles, Policy & Practice. https://doi.org/10.1080/0969594X.2011.591289
