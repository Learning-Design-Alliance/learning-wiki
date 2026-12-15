---
type: design
id: video-based-feedback-training-workflow-surgical
title: Structured 14-day video-based self-training workflow with recorded practice, peer or expert scoring, and standardized feedback checklists
description: A standardized training procedure in which residents receive a teaching video, practice a skill in a multi-camera-equipped training room during a self-scheduled hour, submit their recorded performance, and receive sco...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-06
sources:
  - id: lu-chen-2025
    resource: "https://doi.org/10.1186/s12909-025-08029-2"
    title: "Lu Chen, Gong Bin, Zhang Xiaochen, Wu Chengcheng, Yang Jin. (2025). Effectiveness of video-based peer feedback in self-training for skill acquisition among surgical residents. BMC Medical Education. https://doi.org/10.1186/s12909-025-08029-2"
    author: Lu Chen, Gong Bin, Zhang Xiaochen, Wu Chengcheng, Yang Jin
---

# Structured 14-day video-based self-training workflow with recorded practice, peer or expert scoring, and standardized feedback checklists

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A standardized training procedure in which residents receive a teaching video, practice a skill in a multi-camera-equipped training room during a self-scheduled hour, submit their recorded performance, and receive scores plus feedback on a "standardized marking table (aligned with China's official residency training guidelines)". The 14-day cycle allocated Days 1-3 to video preparation, Days 4-10 to self-practice, and Days 11-14 to "scoring, feedback, and data collection". It was evaluated in the RCT comparing peer versus expert feedback.

## Design Implications

### Context
#### Requirements
- A multi-channel video capture system (three fixed cameras and one forehead-mounted wearable camera) with network storage
- Standardized marking tables and detailed scoring instructions for all feedback providers to ensure consistency and reliability
- Dedicated training room with all models, instruments, materials and instructions, reset before each session
#### Constraints
- Participants were not blinded to the feedback source
- Only three skills with pre-assessment pass rates between 30% and 70% were used, to avoid excessive simplicity or difficulty

### Target Learners
- first-year surgical residents in a standardized residency training program

### Learning Goals
- fundamental clinical skill acquisition (wound dressing change with suture removal, indwelling urinary catheterization, simple interrupted suture)

### Claims
- [Vpf Vef Significant Pre Post Improvement](../claims/vpf-vef-significant-pre-post-improvement.md) [+M]
- [Vpf Superior Wound Dressing Change](../claims/vpf-superior-wound-dressing-change.md) [+M]

## Patterns Used
- [Staged Skill Training: Learn–See–Practice–Prove–Do–Maintain](../patterns/staged-skill-training.md): running its Learn–See–Practice–Prove phases as video preparation, a week of self-practice in the training room, and final scoring against a standardized marking table, adapted to self-scheduled residency training

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Video preparation** (demonstrate): [Demonstration](../elements/demonstration.md). Residents receive a teaching video to prepare for the target clinical skill.
2. **Self-practice** (practice): [Practice](../elements/practice.md). Residents practice the skill alone in the multi-camera-equipped training room during a self-scheduled hour.
3. **Submission** (submit): [Submission](../elements/submission.md). Residents submit their recorded performance for scoring at the end of the practice hour.
4. **Scoring and feedback** (assess & feedback): [Provide Feedback](../elements/provide-feedback.md). Peer or expert scorers rate the recording and residents receive scores plus feedback on the standardized marking table.

## Related Designs
- 

## Examples
-

## Key Sources
- Lu Chen, Gong Bin, Zhang Xiaochen, Wu Chengcheng, Yang Jin. (2025). Effectiveness of video-based peer feedback in self-training for skill acquisition among surgical residents. BMC Medical Education. https://doi.org/10.1186/s12909-025-08029-2
