---
type: design
id: combined-2d-3d-imaging-learning-model
title: "Combined 2D+3D imaging learning model: \"2D + 3D → 3D → 2D\""
description: "The article contrasts a classical learning model, \"2D → 3D → 2D\", in which trainees must imagine 3D structures from 2D cross-sectional images, a \"long and difficult\" process that often yields inaccurate 3D structures,..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-09
sources:
  - id: lin-chen-2019
    resource: "https://doi.org/10.1007/s10916-019-1157-0"
    title: "Lin Chen, Gao Junyi, Zheng Hua, Zhao Jun, Yang Hua, Zheng Yue, Cao Yihan, Chen Yufei, Wu Guoliang, Lin Guole, Yu Jianchun, Li Hanzhong, Pan Hui, Liao Quan, Zhao Yupei. (2019). When to Introduce Three-Dimensional Visualization Technology into Surgical Residency: A Randomized Controlled Trial. Journal of Medical Systems. https://doi.org/10.1007/s10916-019-1157-0"
    author: Lin Chen, Gao Junyi, Zheng Hua, Zhao Jun, Yang Hua, Zheng Yue, Cao Yihan, Chen Yufei, Wu Guoliang, Lin Guole, Yu Jianchun, Li Hanzhong, Pan Hui, Liao Quan, Zhao Yupei
---

# Combined 2D+3D imaging learning model: "2D + 3D → 3D → 2D"

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (1 for, 1 mixed) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article contrasts a classical learning model, "2D → 3D → 2D", in which trainees must imagine 3D structures from 2D cross-sectional images, a "long and difficult" process that often yields inaccurate 3D structures, with a new model, "2D + 3D → 3D → 2D". In the new model, combined 2D and 3D images allow structures to be corrected "in both a timely and repeated manner", producing accurate 3D structures that are then applied in clinical practice. The authors speculate that introducing this model at PGY1 may improve the anatomy-imaging-surgery learning curve.

## Design Implications

### Context
#### Requirements
- Requires 3D reconstructed images generated from the same CT cases as the 2D images, as provided by the multi-touch visualization touchscreen table used in the study
#### Constraints
- The model's benefit was observed for junior (PGY1) residents; senior residents showed no significant differences between modalities
- The authors state the hypothesis needs further confirmation with novel standard training courses combining 2D and 3D technology

### Target Learners
- surgical residents, especially junior (PGY1) residents

### Learning Goals
- anatomy learning
- imaging reasoning
- establishing accurate 3D anatomical structures from 2D images

### Claims
- [3D Images Improve Pgy1 Imaging Reasoning](../claims/3d-images-improve-pgy1-imaging-reasoning.md) [+M]
- [Pgy2 3D Score Advantage Senior None](../claims/pgy2-3d-score-advantage-senior-none.md) [~M]

## Patterns Used
- [Dual-Perspective Modeling (cycling between embedded and external viewpoints)](../patterns/dual-perspective-modeling.md): cycling junior residents between the 2D cross-sectional images they encounter clinically and external 3D reconstructions of the same CT cases, so the two frames can be mapped onto each other and their 3D anatomical structures corrected repeatedly before being applied back to 2D images in practice

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Combined 2D+3D viewing** (anchor): [Visual Imagery](../elements/visual-imagery.md). View 2D cross-sectional images together with 3D reconstructions of the same CT cases.
2. **Frame mapping** (map): [Perspective-Taking](../elements/perspective-taking.md). Map the 2D and 3D frames onto each other to build 3D anatomical structures.
3. **Structure correction** (revise): [Model Revision](../elements/model-revision.md). Correct their 3D anatomical structures in a timely and repeated manner.
4. **Clinical application** (apply): [Practice](../elements/practice.md). Apply the accurate 3D structures back to 2D images in clinical practice.

## Related Designs
- 

## Examples
-

## Key Sources
- Lin Chen, Gao Junyi, Zheng Hua, Zhao Jun, Yang Hua, Zheng Yue, Cao Yihan, Chen Yufei, Wu Guoliang, Lin Guole, Yu Jianchun, Li Hanzhong, Pan Hui, Liao Quan, Zhao Yupei. (2019). When to Introduce Three-Dimensional Visualization Technology into Surgical Residency: A Randomized Controlled Trial. Journal of Medical Systems. https://doi.org/10.1007/s10916-019-1157-0
