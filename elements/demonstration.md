---
type: element
id: demonstration
title: Demonstration
description: A demonstration presents a complete or partial model of a skill, process, or solution so learners can observe expert performance before attempting it themselves.
canonical: true
status: review
generated:
  by: claude/unspecified
  at: 2026-04-06
sources:
  - id: sweller-1985
    resource: "https://doi.org/10.1207/s1532690xci0201_3"
    title: "Sweller, J., & Cooper, G. A. (1985). The use of worked examples as a substitute for problem solving in learning algebra. *Cognition and Instruction, 2*(1), 59–89"
    author: "Sweller, J., & Cooper, G. A"
  - id: clark-2016
    resource: "https://doi.org/10.1002/9781119239086"
    title: "Clark, R. C., & Mayer, R. E. (2016). *E-Learning and the Science of Instruction* (4th ed.). Wiley"
    author: "Clark, R. C., & Mayer, R. E"
  - id: van-gog-2010
    resource: "https://doi.org/10.1007/s10648-010-9134-7"
    title: "van Gog, T., & Rummel, N. (2010). Example-based learning: Integrating cognitive and social-cognitive research perspectives. *Educational Psychology Review, 22*(2), 155–174"
    author: "van Gog, T., & Rummel, N"
---

# Demonstration

> **Element** · [All elements](index.md)
> **Evidence** · 23 claims (13 for, 8 mixed, 2 against) · 19 studies (14 causal, 2 review, 2 design, 1 theoretical), `q1`–`q3` · 1 of 19 report an effect size · 20 claims rest on one study

## Description
A demonstration presents a complete or partial model of a skill, process, or solution so learners can observe expert performance before attempting it themselves. The instructor or system makes thinking visible — articulating what is being done and why — rather than simply showing the end result.

## Design Implications

Demonstrations reduce the cognitive burden of initial skill acquisition by giving learners a reference model to study and imitate [Worked examples reduce unnecessary search for novices.](../claims/worked-examples-reduce-novice-search.md) [+M]. Their value depends heavily on how thinking is made visible: narrated or annotated demonstrations that explain reasoning produce better learning than silent ones. Demonstrations should be followed by practice opportunities, since passive observation without application leads to shallow encoding [In one short circuits task, novices learn more from examples alone or examples before problems than from problems alone or problems before examples](../claims/worked-examples-with-practice-improve-transfer.md) [+S].

### Context
#### Requirements
- A clear, accurate model of the target performance
- Narration or annotation that makes reasoning explicit, not just actions ([Think-Aloud](think-aloud.md) or written commentary)
- A follow-on activity that requires learners to apply what they observed ([Practice](practice.md))

#### Constraints
- Passive observation without prompts or practice creates illusions of understanding [In one short circuits task, novices learn more from examples alone or examples before problems than from problems alone or problems before examples](../claims/worked-examples-with-practice-improve-transfer.md) [-S] — learners often overestimate how much they have learned from watching alone
- Less effective for open-ended or creative tasks where there is no single correct approach
- Can anchor learners to a single solution method; pairing with [Non-Examples](non-examples.md) or [Comparing Cases](comparing-cases.md) reduces this risk

### Target Learners
- Novices encountering a skill or process for the first time [Worked examples reduce unnecessary search for novices.](../claims/worked-examples-reduce-novice-search.md) [+M]
- Learners with limited prior knowledge who would otherwise spend effort on unguided search
- Less beneficial for learners with strong prior knowledge, who may find explicit modeling redundant [Worked-example guidance becomes less effective as learner expertise increases.](../claims/worked-examples-less-effective-with-expertise.md) [~M]

### Target Learning Goals
- Procedural skill acquisition: understanding the steps of a process
- Schema formation: building a mental model of task structure
- Metacognitive modeling: learning what expert monitoring and decision-making looks like

### Affordances
- [Worked Examples](../principles/worked-examples.md) — a demonstration applied to a problem-solving context enacts this principle by giving learners a complete solution to study before attempting their own; the worked example *is* the demonstration with added reasoning annotation
- [Explicit Instruction](../principles/direct-instruction.md) — demonstration enacts this principle by having the expert narrate decisions aloud ("I'm choosing this approach because…"), converting tacit knowledge into observable, learnable steps rather than leaving learners to infer intent from outcomes
- [Cognitive Load Management](../principles/cognitive-load-management.md) — by externalizing each step of a task, demonstration lets learners attend to *understanding* the structure rather than holding intermediate states in working memory while simultaneously figuring out what to do next
- [Scaffolding](../principles/scaffolding.md) — a demonstration functions as temporary external structure; the key design decision is when and how to fade it — moving from full worked examples to partial examples to problem-only as competence grows

### Claims
<!-- Claims bearing on this element, each a link to a claim page followed by its evidence tag, e.g. [+M] -->
- [Most 3-year-olds deployed a demonstrated external marking strategy, but none modified it to solve a conceptually similar transfer task](../claims/three-year-olds-copy-but-do-not-modify-external-strategy.md) [+W]
- [Active verbal cues from experts most often prompt nonverbal action from novices, often preceding explanatory information](../claims/verbal-cues-prompt-nonverbal-action.md) [~W]
- [Reinforcement learning modeling revealed avoidance of choices made by demonstrators described as Worst, with description affecting copying rather than observational outcome learning](../claims/rl-avoidance-of-worst-demonstrators.md) [~W]
- [Brain activity was not modulated by demonstrator description, but the copying rate modulated activity in action-observation and decision-making regions for Best demonstrators only](../claims/copying-rate-neural-modulation-best-only.md) [~W]
- [Four interviewed secondary accounting students said they enjoyed the demonstration method because of step-by-step explanation or verbal explanation with examples](../claims/students-enjoy-demonstration-method-step-by-step-explanation.md) [+W]
- [OSPE scores rose from pre-test to post-test after access to QR-code-linked demonstration videos, in pharmacology students in one uncontrolled pre-post study](../claims/qr-code-linked-videos-improve-ospe-performance.md) [+W] — attached 2026-11-04 from Eldhose Anupa et al. (2026), which proposed "QR-code-linked OSPE demonstration video resource"; tests this page's relationship.
- [Students reported greater comprehension and confidence in OSPE techniques after using QR-code-linked demonstration videos](../claims/students-report-videos-improve-ospe-comprehension.md) [+W] — attached 2026-11-04 from Eldhose Anupa et al. (2026), which proposed "QR-code-linked OSPE demonstration video resource"; tests this page's relationship.
- [Preceding worked-example demonstrations increase instructional efficiency in technology-enhanced learning of sectional anatomy](../claims/worked-example-demonstrations-increase-instructional-efficiency.md) [+W]
- [Preceding worked-example demonstrations do not significantly impact perceptions of educational technology usability](../claims/worked-example-demonstrations-no-usability-impact.md) [~W]
- [A mobile-based catheterization video clip raises nursing students' learning motivation, confidence in practice, and class satisfaction versus no additional video access](../claims/mobile-video-boosts-motivation-confidence-satisfaction-nursing.md) [+W] — attached 2026-11-09 from Lee Nam-Ju et al. (2016), which proposed "Urinary catheterization mobile video clip (6 min 30 s, downloadable to any mobile device)"; tests this page's relationship.
- [Fourth-year dental students taught by procedural video or live demonstration did not differ significantly in blind-assessed Adam's clasp fabrication scores](../claims/procedural-video-equivalent-live-demonstration-adams-clasp.md) [~W] — attached 2026-11-09 from Alqahtani ND et al. (2015), which proposed "Twelve-minute procedural video for teaching Adam's Clasp fabrication".
- [Students taught by procedural video rated the clarity of the teaching method's steps higher than live-demonstration students](../claims/video-group-rated-steps-clearer-than-live-demonstration.md) [+W] — attached 2026-11-09 from Alqahtani ND et al. (2015), which proposed "Twelve-minute procedural video for teaching Adam's Clasp fabrication".
- [Medical trainee interns given continued video iPod access to catheterization videos maintain skill competency over 3 months, while control-group competency declines](../claims/video-ipod-access-maintains-catheterization-competency.md) [+W] — attached 2026-11-10 from Hansen M et al. (2011), which proposed "Video iPod delivery of faculty-prepared male and female urinary catheterization videos".
- [Student grades were higher in the 2013 demonstration-rich course than in the conventionally taught 2011 course, and 2013 students rated the course highly](../claims/demonstration-rich-course-grade-improvement-2013.md) [+W] — attached 2026-11-17 from Muhammad Sabieh Anwar (2013), which proposed "A set of nearly a dozen robust in-class physics demonstrations performed during formal lecture time"; tests this page's relationship.
- [Training with video solutions (with or without visual cues) produces significantly better near-transfer performance than visual cues alone in algebra-based physics](../claims/video-solutions-better-near-transfer-than-cues.md) [+W] — attached 2026-11-17 from Tianlong Zu et al. (2015), which proposed "Video solutions: narrated animations demonstrating how to solve a physics problem"; tests this page's relationship.
- [Written evaluations after the demonstration at two Chilean public high schools showed students had a basic understanding of several quantum-related concepts developed in the activity](../claims/written-evaluations-basic-quantum-concept-understanding.md) [+W] — attached 2026-11-18 from María José Carreño et al. (2018), which proposed "Instrument-free 20-minute Bell test demonstration with bowls, foam spheres and blindfolds".
- [Live demonstration produces higher manual construction scores than video-recorded demonstration in orthodontic wire bending](../claims/live-demonstration-higher-bcr-construction-scores-than-video.md) [-W]
- [Procedural grading scores favor live demonstration over video demonstration, but the difference is not statistically significant](../claims/ld-grading-nonsignificant-advantage-dental.md) [~W]
- [Buccal canine retractor construction scores did not differ significantly between students shown a video demonstration and students shown the video followed by a live demonstration](../claims/video-and-combined-demonstration-equal-bcr-construction.md) [~W]
- [Preceding worked-example demonstrations do not significantly impact situational motivation or self-determination in technology-enhanced learning of sectional anatomy](../claims/worked-example-demonstrations-no-motivation-impact.md) [-W]

## Related Elements
- [Practice](practice.md) — the necessary follow-on; demonstration without practice rarely transfers
- [Think-Aloud](think-aloud.md) — the narration method that makes demonstration effective
- [Fading](fading.md) — progressively reduces the completeness of demonstrations as expertise grows
- [Non-Examples](non-examples.md) — contrasting a correct demonstration with a flawed one sharpens discrimination
- [Procedural Information](procedural-information.md) — text or diagram form of the same function

## Patterns That Use This Element
- [Cognitive Apprenticeship](../patterns/cognitive-apprenticeship.md) — modeling phase
- [Four-Component Instructional Design](../patterns/4cid-four-component-instructional-design.md) — worked examples as the demonstration component of learning tasks
- [Gagné's 9 Events](../patterns/gagnes-9-events-of-instruction.md) — "present the content" event

## Examples

**[Use Worked Examples](../strategies/worked-examples-first.md)** — Presents a fully solved problem with step-by-step reasoning, then asks learners to solve a similar problem. The worked example is the demonstration component.

**[Think-Aloud Modeling](../strategies/think-aloud-modeling.md)** — Instructor verbalizes their reasoning while solving a problem or reading a text, making metacognitive moves visible (monitoring confusion, checking work, revising approach).

**[Khan Academy](https://www.khanacademy.org)** — Video demonstrations with narrated step-by-step problem solving, followed by [practice exercises](practice.md) with hints. The hint system itself delivers sub-demonstrations on demand.

**[Codecademy](https://www.codecademy.com)** — Annotated code demonstrations inline with [coding exercises](practice.md); learners see a working example before writing their own version.
- [Video modeling examples with expert narration revealing covert cognitive processing](../strategies/video-modeling-examples-expert-narration.md)
- [Present the professor's completed worksheet after group presentations as cognitive feedback by comparison](../strategies/completed-worksheet-cognitive-feedback-strategy.md)
- [Spaced recall of representationaly rich worked solutions as an in-class activity emphasizing expert practice](../strategies/spaced-recall-worked-solutions-activity.md)

## Key Sources
- Sweller, J., & Cooper, G. A. (1985). The use of worked examples as a substitute for problem solving in learning algebra. *Cognition and Instruction, 2*(1), 59–89. [doi:10.1207/s1532690xci0201_3](https://doi.org/10.1207/s1532690xci0201_3)
- Clark, R. C., & Mayer, R. E. (2016). *E-Learning and the Science of Instruction* (4th ed.). Wiley. [doi:10.1002/9781119239086](https://doi.org/10.1002/9781119239086)
- Bandura, A. (1977). Social learning theory. *Englewood Cliffs, NJ: Prentice Hall.*
- van Gog, T., & Rummel, N. (2010). Example-based learning: Integrating cognitive and social-cognitive research perspectives. *Educational Psychology Review, 22*(2), 155–174. [doi:10.1007/s10648-010-9134-7](https://doi.org/10.1007/s10648-010-9134-7)

