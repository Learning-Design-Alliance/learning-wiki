---
type: design
id: tiered-training-admission-graded-practice
title: Tiered training system progressing from admission assessment through graded practice to supervised independent operation
description: "The program's tiered training pattern comprises \"a three-level model comprising admission assessment, graded practice, and supervised operation—that ensures skills meet standards before clinical practice\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-04
sources:
  - id: tan-zhanpeng-2026
    resource: "https://doi.org/10.1186/s12909-026-09076-z"
    title: "Tan Zhanpeng, Lai Fang, Li Xiaoya, Li Deyang, Li Hui, Liu Shiyi, Yang Suyi, Yan Chunjiang, Li Guowei, He Fengxian, Zeng Ruifeng, Li Huanmei. (2026). Application of the PDCA cycle management in quality improvement of endotracheal intubation in emergency department among standardised training residents. BMC Medical Education. https://doi.org/10.1186/s12909-026-09076-z"
    author: Tan Zhanpeng, Lai Fang, Li Xiaoya, Li Deyang, Li Hui, Liu Shiyi, Yang Suyi, Yan Chunjiang, Li Guowei, He Fengxian, Zeng Ruifeng, Li Huanmei
---

# Tiered training system progressing from admission assessment through graded practice to supervised independent operation

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The program's tiered training pattern comprises "a three-level model comprising admission assessment, graded practice, and supervised operation—that ensures skills meet standards before clinical practice". Trainees must pass three simulation assessments (≥90% success, under 5 min, ≤1 complication) before clinical work, then serve as first assistant for 5 supervised intubations, then as main operator after scoring at least 80 on the Operation Score Sheet, with the first three cases supervised by a senior physician.

## Design Implications

### Context
#### Requirements
- High-fidelity simulators (Laerdal SimMan) for monthly scenario drills
- Faculty supervision providing real-time feedback at each stage
- Structured assessment tools such as the Operation Score Sheet
#### Constraints
- The authors note differences exist between simulation and actual clinical practice, which could limit skill transfer

### Target Learners
- standardised training residents in emergency medicine

### Learning Goals
- procedural skill proficiency in endotracheal intubation
- decision-making under pressure
- patient safety during supervised practice

### Claims
- Pdca Increases Etl First Pass Success Str [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Admission assessment** (entry screening): [Assess performance](../elements/assess-performance.md). Assesses trainees at entry as the first level of the tiered model.
2. **Graded simulation practice** (skill building): [Simulation](../elements/simulation.md). Drills intubation scenarios monthly on high-fidelity simulators.
3. **Proficiency gate** (certify readiness): [Performance-Based Assessment](../elements/performance-based-assessment.md). Requires passing three simulation assessments at set success, time, and complication criteria before clinical work.
4. **First assistant** (guided assisting): [Guided Practice](../elements/guided-practice.md). Has trainees serve as first assistant for five supervised intubations.
5. **Supervised main operator** (independent operation): [Whole-task performance](../elements/whole-task-performance.md). Moves trainees to main operator after scoring at least 80, with the first three cases supervised by a senior physician.

## Related Designs

- [Tiered laparoscopic training curriculum with proficiency-based stratification and hierarchical skill progression](tiered-laparoscopic-training-curriculum-pattern.md)
- [IG-IBD Master program three-phase competency-based IUS training curriculum](ig-ibd-master-program-ius-training-curriculum.md)

## Examples
-

## Key Sources
- Tan Zhanpeng, Lai Fang, Li Xiaoya, Li Deyang, Li Hui, Liu Shiyi, Yang Suyi, Yan Chunjiang, Li Guowei, He Fengxian, Zeng Ruifeng, Li Huanmei. (2026). Application of the PDCA cycle management in quality improvement of endotracheal intubation in emergency department among standardised training residents. BMC Medical Education. https://doi.org/10.1186/s12909-026-09076-z
