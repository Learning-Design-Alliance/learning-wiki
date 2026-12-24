---
type: claim
title: "High school students randomly assigned to a geometry tutor that tracked, hinted at and scaffolded a hidden square-root skill separately scored higher on the post-test than students using a control tutor without these changes (d = 0.47)"
description: "High school students randomly assigned to a geometry tutor that tracked, hinted at and scaffolded a hidden square-root skill separately scored higher on the post-test than students using a control tutor without these changes (d = 0.47)"
id: redesigned-tutor-significant-posttest-gains
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-02
evidence_strength: moderate
newest_evidence: 2017
sources:
  - id: liu-and-koedinger-2017
    resource: "https://eric.ed.gov/?id=EJ1155896"
    title: "Liu, R., & Koedinger, K. R. (2017). Closing the loop: Automated data-driven cognitive model discoveries lead to improved instruction and learning gains. Journal of Educational Data Mining, 9(1). https://eric.ed.gov/?id=EJ1155896"
    author: "Liu, R., & Koedinger, K. R."
    q: 3
    i: 2
    kind: causal
    rigour: 2
  - id: liu-and-koedinger-2017-2
    resource: "https://eric.ed.gov/?id=EJ1155896"
    title: "Liu, R., & Koedinger, K. R. (2017). Closing the loop: Automated data-driven cognitive model discoveries lead to improved instruction and learning gains. Journal of Educational Data Mining, 9(1). https://eric.ed.gov/?id=EJ1155896"
    author: "Liu, R., & Koedinger, K. R."
    q: 1
    i: "?"
    kind: causal
    rigour: 2
---

# High school students randomly assigned to a geometry tutor that tracked, hinted at and scaffolded a hidden square-root skill separately scored higher on the post-test than students using a control tutor without these changes (d = 0.47)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q1`–`q3` · `i2` medium
> **Currency** · newest study 2017 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i2` In a randomized classroom experiment, the redesigned condition scored significantly higher on the post-test (mean 0.85 vs 0.73), with Cohen's d = 0.47 and β = 0.09, p = 0.027 controlling for pre-test. [→ Liu and Koedinger 2017](#liu-and-koedinger-2017)
`q1 i?` Across both conditions together, scores rose from pre- to post-test (0.61 to 0.78) [F(1,90)=61.06, p < 0.0001]. [→ Liu and Koedinger 2017 (2)](#liu-and-koedinger-2017-2)

## Evidence

### Liu and Koedinger 2017

Liu, R., & Koedinger, K. R. (2017). Closing the loop: Automated data-driven cognitive model discoveries lead to improved instruction and learning gains. Journal of Educational Data Mining, 9(1). https://eric.ed.gov/?id=EJ1155896

`q3 · i2` · `causal · r2`

Classroom experiment: 115 students randomly assigned at the individual level to control (57) or redesigned (58) tutors; analyses restricted to the 91 students completing pre- and post-test (49 control, 42 redesigned), with no reliable difference in dropout (p = 0.46). Students used the tutor for three class days, and the test had 12 questions. The redesigned tutor tracked "find the area" and "find the radius or side" as separate skills for circles and squares, gave a first hint naming the square root, and scaffolded that step on screen, so the effect cannot be assigned to one of these changes. Its students completed more of the backward problems (13.4 against 5.75 on average). Total time on the tutor did not reliably differ (111.6 against 105.4 minutes, p = 0.07) and did not predict post-test scores (β = 0.015, p = 0.824). A linear regression controlling for pre-test also showed condition significantly predicted post-test (β = 0.09, p = 0.027).

> "Post-test scores were significantly different depending on the condition students were in [F(1,89)=5.04, p = 0.027, Cohen’s d = 0.47]."

### Liu and Koedinger 2017 (2)

Liu, R., & Koedinger, K. R. (2017). Closing the loop: Automated data-driven cognitive model discoveries lead to improved instruction and learning gains. Journal of Educational Data Mining, 9(1). https://eric.ed.gov/?id=EJ1155896

`q1 · i?` · `causal · r2`

One-way repeated measures ANOVA across both conditions showed post-test scores (mean = 0.78) significantly higher than pre-test scores (mean = 0.61), a change over time with no untaught comparison group.

> "Results indicated that students’ test scores were significantly different at the two testing points [F(1,90)=61.06, p < 0.0001]."

## Discussion


## Related Claims
- [The redesigned condition completed more backward circle and square area items while the control completed more forward items, a significant condition-by-item-type interaction](condition-item-type-practice-interaction.md) — related
- [A geometry tutor redesigned around the square-root step raised post-test scores on problems needing a square root, while no reliable difference was detected on the other problems](gains-driven-by-square-root-items.md) — a narrower finding that bears on this claim
- [AI multimodal feedback produces post-test learning gains equivalent to educator feedback after controlling for pre-test performance](ai-multimodal-feedback-equivalent-learning-gains.md) — related
- [In an immediate post-test design, participants with an unrestricted chatbot achieved significantly higher learning deltas than participants with a Socratic chatbot (d = 0.80) or an EEG-adaptive exercise system (d = 0.85)](unrestricted-chatbot-higher-learning-delta-than-socratic-and-adaptive.md) — related
- [Students taught light and sound waves with guided inquiry teaching method scored significantly higher at post-test than students taught with the conventional method](gitm-beats-conventional-light-sound-waves.md) — related
- [In a randomized experiment, personalized paths reduced learning time by 22.0% and improved post-test scores versus a fixed sequence](personalized-paths-experiment-outcomes.md) — related
- [A data-driven redesign of four MathTutor units produced no significant difference in pre-to-post learning gains compared with the Original Tutor](no-learning-gain-difference-data-driven-redesign-crossover.md) — reports the opposite
- [Tenth graders were less often right when working back from an area to a circle's radius or a square's side, which needs a square root, than when finding the area](square-root-difficulty-generalizes-novel-dataset.md) — related
- [Students assigned to the Cognitive Tutor Geometry curriculum scored about 0.19 standard deviations lower on the geometry posttest than students assigned to the district's standard curriculum](cognitive-tutor-geometry-negative-achievement-effect.md) — related
