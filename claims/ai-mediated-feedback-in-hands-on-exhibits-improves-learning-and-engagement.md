---
type: claim
title: AI-mediated feedback in hands-on exhibits improves learning and engagement
id: ai-mediated-feedback-in-hands-on-exhibits-improves-learning-and-engagement
status: review
generated:
  by: claude/unspecified
  at: 2026-08-29
evidence_strength: strong
newest_evidence: 2022
sources:
  - id: yannier-et-al-2022
    resource: "https://doi.org/10.1080/10508406.2022.2032071"
    title: "Yannier, N., Crowley, K., Do, Y., Hudson, S. E., & Koedinger, K. R. (2022). Intelligent science exhibits: Transforming hands-on exhibits into mixed-reality learning experiences. *Journal of the Learning Sciences, 31*(3), 335-368. [https://doi.org/10.1080/10508406.2022.2032071](https://doi.org/10.1080/10508406.2022.2032071)"
    author: "Yannier, N., Crowley, K., Do, Y., Hudson, S. E., & Koedinger, K. R."
    q: 3
    i: 3
    n: 32 elementary-school children (median grade 2) for the learning comparison; naturalistic museum-floor logs (~13.5 hours, 104 visits) for the engagement comparison
    kind: causal
    rigour: 2
---

# AI-mediated feedback in hands-on exhibits improves learning and engagement

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q3` · `i3` large · n=32 elementary-school children (median grade 2) for the learning comparison; naturalistic museum-floor logs (~13.5 hours, 104 visits) for the engagement comparison
> **Currency** · newest study 2022 · not yet checked against its sources · not reviewed by a person

A museum exhibit that adds computer-vision sensing and a real-time predict-observe-explain feedback cycle to hands-on tower-building produces substantially better concept learning and engineering transfer than the same physical materials without feedback, without reducing enjoyment, and holds visitors' voluntary attention over four times longer.

## Subclaims
`q3 i3` Children using the intelligent exhibit scored far higher on a posttest explanation of stability principles than children using an unfacilitated version of the same physical materials (M=0.63 vs. M=0.23; t(31)=5.95, p<.001; d=1.45). [→ Yannier et al. 2022](#yannier-et-al-2022)

`q3 i3` Children using the intelligent exhibit improved more on a subsequent, unguided tower-building task than children using the unfacilitated exhibit (M=+0.875 vs. M=−0.50; t(31)=2.44, p=.05; d=0.96) — despite building fewer towers overall, since the unfacilitated group spent more raw time on construction with no corresponding improvement. [→ Yannier et al. 2022](#yannier-et-al-2022)

`q3 i3` In naturalistic museum-floor observation over two weeks, the intelligent exhibit was occupied 56% of open hours versus 27% for the unfacilitated exhibit, with average visit length 4.1 times longer (6.25 vs. 1.51 minutes; t(102)=5.29, p<.001). [→ Yannier et al. 2022](#yannier-et-al-2022)

`q3 i0` Self-reported enjoyment did not differ between the intelligent and unfacilitated conditions (0.87 vs. 0.85 out of 1; p=.7), indicating the guidance did not come at a motivational cost. [→ Yannier et al. 2022](#yannier-et-al-2022)

## Evidence

### Yannier et al. 2022

Yannier, N., Crowley, K., Do, Y., Hudson, S. E., & Koedinger, K. R. (2022). Intelligent science exhibits: Transforming hands-on exhibits into mixed-reality learning experiences. *Journal of the Learning Sciences, 31*(3), 335-368. [https://doi.org/10.1080/10508406.2022.2032071](https://doi.org/10.1080/10508406.2022.2032071)

`q3 · randomized controlled comparison (n=32 children in pairs, random assignment to condition, matched timing, paper posttest) plus a separate naturalistic observational engagement analysis` · `i3 · large, statistically reliable quantified effects on both concept learning (d=1.45) and engineering transfer (d=0.96), plus a 4x engagement-time difference` · `n=32 elementary-school children (median grade 2) for the learning comparison; naturalistic museum-floor logs (~13.5 hours, 104 visits) for the engagement comparison` · `causal · r2`

Elementary-school children (median grade 2) were randomly assigned in pairs to an [Intelligent Mixed-Reality Exhibit](../designs/intelligent-mixed-reality-exhibit.md) — an earthquake table and building blocks augmented with computer-vision sensing and a predict-observe-explain feedback cycle over contrasting cases — or to an unfacilitated version of the identical physical materials with only static signage. The intelligent-exhibit group scored substantially higher on a posttest measuring explanation of stability principles (d=1.45) and on a subsequent unguided tower-building transfer task (d=0.96), with no difference in self-reported enjoyment. A separate naturalistic comparison of open museum hours found the intelligent exhibit held visitors' voluntary attention roughly four times longer than the unfacilitated version.

## Discussion
This is one of the stronger-evidence sources in this ingestion round: a randomized comparison with matched timing, both parametric and non-parametric statistical tests reported, and effect sizes large enough (d>0.8) to be practically as well as statistically significant. The authors report a marginal, non-significant result on the prediction (as opposed to explanation) posttest measure (d=0.62, p=.073) and attribute it honestly to ceiling/binary-guessing effects rather than rounding it up to a positive finding. The naturalistic engagement comparison, while not randomized at the visitor level, is a genuine field measurement (not a lab proxy) and is consistent in direction with the controlled learning result. The chief caveat for generalization is domain specificity: the mechanism (computer-vision-sensed physical outcomes plus a curated explanation menu) is demonstrated for structural-mechanics content where the outcome is reliably machine-sensable, and the engineering cost of building such sensing for other domains is nontrivial.

## Related Claims

- [Manipulatives Improve Math Learning](manipulatives-improve-math-learning.md) — the general claim this finding bears on, with the studies behind it

- [Not all students in connectivist courses could autonomously direct their own learning, and some felt disconnected and demotivated](connectivist-courses-student-agency-problems.md) — the general claim this finding bears on, with the studies behind it
- (none yet linked)
- [In one experiment with 256 undergraduates, computer-based lesson versions that included practice produced significantly higher posttest scores than versions without practice](practice-presence-raises-cbi-posttest-achievement.md) — a broader claim this one bears on
- [Generative (Constructive) engagement by young children produces better learning than attentive (Passive) engagement](constructive-beats-passive-young-children.md) — related
- [Elementary students prefer and can evaluate mechanistic explanations using explanatory power and accuracy criteria](elementary-students-prefer-mechanistic-explanations.md) — related
- [In the Oztoc museum game-exhibit, learning occurs when visitors explain to each other, and a combination of physical blocks and screen-based representation is needed for deeper scientific and engineering practices](oztoc-physical-blocks-plus-screen-representation-deeper-practices.md) — related
- [Personalized ChatGPT-supported feedback in an augmented-reality quantum physics laboratory improved learning outcomes and directed visual attention](chatgpt-ar-lab-feedback-improves-outcomes.md) — related
- [Most surveyed power-and-energy respondents would use a power-specific hands-on AI tutorial, and few rate generic image-based AI examples as very relevant](demand-for-power-specific-hands-on-ai-examples.md) — related
- Adding prediction and discussion to lecture demonstrations significantly improves students' ability to explain the outcomes compared with merely observing — related
- [Physical access to AI-provided material does not automatically produce epistemological access; facilitation converts one into the other](facilitation-converts-physical-to-epistemological-access.md) — reports the opposite
- [Children who watched AI-powered interactive videos with contingent feedback scored 0.32 standard deviations higher on a science post-test than children who watched the non-interactive broadcast version](ai-interactive-video-science-learning-gain.md) — related
- [BKT adaptivity in a mixed-reality Intelligent Science Station improves children's post-test learning of scientific principles compared to random task selection](bkt-adaptivity-mixed-reality-improves-science-learning.md) — related
- [Participants immediately engage with the chart construction, generating wide-ranging nuclear physics questions, with over 1,000 visitors building the chart at one open day](participants-engage-generate-questions.md) — related
- [Feedback from the materials improved performance and gains persisted at posttests](tudge-study2-feedback-improves-retention.md) — related
- [Undergraduate visitors using the AI+AR serious game scored significantly higher on a Blue Calico knowledge post-test than control-group visitors doing a traditional museum visit](dyeverse-posttest-knowledge-gain.md) — a narrower finding that bears on this claim
