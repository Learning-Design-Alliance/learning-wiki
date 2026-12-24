---
type: strategy
id: eye-tracking-experience-assessment-for-targeted-training
title: Use eye-tracking-based experience discrimination to identify radiologists who would benefit from additional training and to support knowledge transfer of search patterns
description: The article recommends deploying its encoding-plus-classification approach as an objective evaluation tool that can inform targeted interventions and training strategies in radiology education.
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-07
sources:
  - id: stanford-martinez-2025
    resource: "https://doi.org/10.2196/53928"
    title: "Stanford Martinez, Carolina Ramirez-Tamayo, Syed Hasib Akhter Faruqui, Kal Clark, Adel Alaeddini, Nicholas Czarnek, Aarushi Aggarwal, Sahra Emamzadeh, Jeffrey R Mock, Edward J Golob. (2025). Discrimination of Radiologists' Experience Level Using Eye-Tracking Technology and Machine Learning: Case Study. JMIR Formative Research. https://doi.org/10.2196/53928"
    author: Stanford Martinez, Carolina Ramirez-Tamayo, Syed Hasib Akhter Faruqui, Kal Clark, Adel Alaeddini, Nicholas Czarnek, Aarushi Aggarwal, Sahra Emamzadeh, Jeffrey R Mock, Edward J Golob
---

# Use eye-tracking-based experience discrimination to identify radiologists who would benefit from additional training and to support knowledge transfer of search patterns

> **Strategy** · [All strategies](index.md)
> **Evidence** · 5 claims (5 for) · 2 studies (2 associational), `q2` · 0 of 2 report an effect size · 5 claims rest on one study

## Description
The article recommends deploying its encoding-plus-classification approach as an objective evaluation tool that can inform targeted interventions and training strategies in radiology education. The authors state the approach "can be extended for use in fields ranging from medical to educational" and that transmission of expertise from more-experienced to less-experienced individuals can be facilitated, streamlining learning and yielding more efficient and accurate search patterns. They also suggest future integration into real-time training tools for professions requiring visual expertise.

## Design Implications

### Context
#### Requirements
- Eye-tracking hardware in a reading-room-like setting; encoded fixation data and trained classifiers
#### Constraints
- The authors state the current evidence rests on small samples (2 and 8 participants) and plan to augment the research by increasing the number of radiologists to demonstrate generalizability

### Target Learners
- radiology residents and trainees
- professionals in fields requiring visual expertise such as aviation and ground transportation

### Target Learning Goals
- improving visual search patterns
- reducing perceptual errors in medical diagnosis
- tracking competency progression over time

## Claims

- [Machine-learning classifiers using spatiotemporal encoded eye-fixation features outperform those using traditional gaze features in discriminating radiologists' experience levels, with aggregated gains across AUC, accuracy, F1-score, sensitivity, and specificity](../claims/spatiotemporal-encoding-outperforms-traditional-gaze-features.md) [+M]
- [In the EyeLink experiment, classifiers consuming the original encoded fixation data achieved AUC scores consistently above 0.98 across all classifiers, while traditional features performed as low as roughly 0.522](../claims/eyelink-encoded-auc-above-098.md) [+M]
- [The more experienced radiologist showed a more uniformly distributed visual search pattern across the chest x-ray, while the less-experienced radiologist focused on regions suspected of abnormality](../claims/faculty-uniform-versus-trainee-focused-search-pattern.md) [+M]
- [In the larger Tobii experiment with 8 participants, encoded features generally outperformed traditional features, though the performance gap was less pronounced than in the EyeLink study](../claims/tobii-encoded-outperforms-traditional-less-pronounced.md) [+W]
- [Experts show fewer and longer fixations than residents during ECG interpretation, indicating more targeted visual search](../claims/experts-fewer-longer-fixations-ecg.md) [+W]

## Related Strategies

- [Use the four-pattern classification of fraction arithmetic performance, obtainable from accuracy data alone, as a diagnostic tool in educational settings](accuracy-only-fraction-arithmetic-diagnostic.md)
- [Use k-mer gaze patterns to assess a trainee's current stage of expertise during skill training](gaze-pattern-expertise-stage-assessment.md)
- [Use eye-tracking as a screening method to sample students and target interventions in classrooms](et-classroom-screening-for-interventions.md)
- [Plan teacher training in device handling and Educational Data Mining before deploying eye tracking in natural educational settings](teacher-training-edm-eye-tracking-deployment.md)

## Examples
-

## Key Sources
- Stanford Martinez, Carolina Ramirez-Tamayo, Syed Hasib Akhter Faruqui, Kal Clark, Adel Alaeddini, Nicholas Czarnek, Aarushi Aggarwal, Sahra Emamzadeh, Jeffrey R Mock, Edward J Golob. (2025). Discrimination of Radiologists' Experience Level Using Eye-Tracking Technology and Machine Learning: Case Study. JMIR Formative Research. https://doi.org/10.2196/53928
