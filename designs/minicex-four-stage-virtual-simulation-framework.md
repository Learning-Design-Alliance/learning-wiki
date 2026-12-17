---
type: design
id: minicex-four-stage-virtual-simulation-framework
title: Mini-CEX-guided four-stage virtual simulation training framework (one platform, four modules, three levels, three projects)
description: "The article proposes an organizing framework in which the Mini-CEX competency-based assessment model guides a four-stage clinical skills pathway: theoretical instruction, faculty demonstration, virtual simulation prac..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-04
sources:
  - id: li-wei-2026
    resource: "https://doi.org/10.1186/s12909-026-09115-9"
    title: "Li Wei, He Changyun, Li Yangyi, Jiao Qibin, Wu Yanlin, Ji Zhonghao, Zhang Junchen, Zhu Zhitao, Li Xiaojie. (2026). Integrating Mini-CEX into a four-stage virtual simulation platform for clinical skills training: development and student evaluation. BMC Medical Education. https://doi.org/10.1186/s12909-026-09115-9"
    author: Li Wei, He Changyun, Li Yangyi, Jiao Qibin, Wu Yanlin, Ji Zhonghao, Zhang Junchen, Zhu Zhitao, Li Xiaojie
---

# Mini-CEX-guided four-stage virtual simulation training framework (one platform, four modules, three levels, three projects)

> **Design** · [All designs](index.md)
> **Evidence** · 7 claims (6 for, 1 against) · 5 studies (3 causal, 1 associational, 1 design), `q1`–`q3` · 3 of 5 report an effect size · 7 claims rest on one study

## Description
The article proposes an organizing framework in which the Mini-CEX competency-based assessment model guides a four-stage clinical skills pathway: theoretical instruction, faculty demonstration, virtual simulation practice, and bedside clinical training. Its construction is summarized as "one platform, four modules, three levels, and three projects", with the four modules spanning medical theoretical knowledge, clinical skills demonstration, virtual simulation experimental operation, and bedside clinical practice. The framework aims to provide a closed-loop learning feedback mechanism integrating teaching resources, processes, and evaluation.

## Design Implications

### Context
#### Requirements
- Dedicated personnel responsible for daily operation and maintenance of the platform to ensure system stability and continuity of teaching activities
#### Constraints
- Virtual environments' haptic feedback and resistance simulation still differ from real clinical settings

### Target Learners
- final-year clinical medicine interns

### Learning Goals
- clinical skills competence
- clinical reasoning
- procedural competence

### Claims

- [High Student Acceptance Minicex Four Stage Virtual Simulation](../claims/high-student-acceptance-minicex-four-stage-virtual-simulation.md) [+W]
- [AI-Mentor pilot improves overall clinical competence on Mini-CEX from pretest to posttest](../claims/ai-mentor-pilot-improves-overall-mini-cex.md) [+W]
- [AI-Mentor pilot yields the largest gains in reasoning-aligned Mini-CEX domains, notably clinical judgment](../claims/ai-mentor-largest-gains-reasoning-domains.md) [+W]
- [AI-assisted PBL-CBL combined teaching yields higher Mini-CEX scores than lecture-based teaching in interviewing, physical examination, clinical judgment and communication, with no statistically significant difference in humanistic qualities/professionalism or organization/efficiency](../claims/ai-pbl-cbl-improves-mini-cex-clinical-reasoning-domains.md) [+W]
- [AI simulated-patient practice improved Mini-CEX medical interviewing and organization/efficiency scores, with no significant difference detected in professionalism, clinical judgment, counseling, or overall competence](../claims/ai-simulated-patient-minicex-domains-gynecology.md) [+W]
- [The study's single-center, no-control-group, cross-sectional design limits attribution of positive perceptions to the Mini-CEX integration](../claims/single-center-no-control-design-limits-attribution.md) [-W]
- [Integrated online-PBL-CBL teaching improves overall Mini-CEX clinical competence but not its individual sub-dimensions](../claims/online-pbl-cbl-minicex-overall-competence-gain.md) [+W]

## Patterns Used
- [Staged Skill Training: Learn–See–Practice–Prove–Do–Maintain](../patterns/staged-skill-training.md): Sequencing final-year interns' clinical skills training through the framework's four modules—didactic theory, faculty demonstration, virtual simulation practice with feedback, and bedside clinical training—culminating in Mini-CEX performance assessment against a fixed standard, which runs the pattern's Learn–See–Practice–Prove–Do phases adapted to a clinical internship setting

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Theoretical instruction** (build foundations): no wiki element named. Delivers the medical theoretical knowledge module that grounds the clinical skills pathway.
2. **Faculty demonstration** (model skills): [Demonstration](../elements/demonstration.md). Has faculty demonstrate clinical skills for interns to observe before attempting them.
3. **Virtual simulation practice** (simulated practice): [Simulation](../elements/simulation.md). Has interns operate virtual simulation experiments and receive feedback on their performance.
4. **Bedside clinical training** (authentic application): no wiki element named. Moves interns into bedside clinical practice with real patients.
5. **Mini-CEX assessment** (assess competence): [Performance-Based Assessment](../elements/performance-based-assessment.md). Culminates the pathway in Mini-CEX performance assessment of clinical skills competence.

## Principles Applied
- [Competency-Based Assessment](../principles/competency-based-assessment.md)

## Related Designs

- [End-to-end case study simulation pattern spanning the radiotherapy patient pathway within a single module](end-to-end-case-study-phantom-module-pattern.md)
- [AI-human collaborative closed-loop teaching model combining virtual-case practice, formative feedback, process data and mentor debriefing](ai-human-collaborative-closed-loop-teaching-model.md)

## Examples
-

## Key Sources
- Li Wei, He Changyun, Li Yangyi, Jiao Qibin, Wu Yanlin, Ji Zhonghao, Zhang Junchen, Zhu Zhitao, Li Xiaojie. (2026). Integrating Mini-CEX into a four-stage virtual simulation platform for clinical skills training: development and student evaluation. BMC Medical Education. https://doi.org/10.1186/s12909-026-09115-9
