---
type: claim
title: "In one small programming study, students who taught a ChatGPT teachable agent achieved greater knowledge gains than students who learned the same material from online videos"
description: "In one small programming study, students who taught a ChatGPT teachable agent achieved greater knowledge gains than students who learned the same material from online videos"
id: chatgpt-teachable-agent-knowledge-gains
status: review
generated:
  by: claude/unspecified
  at: 2026-12-24
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-12-24
sources:
  - id: angxuan-chen-2024
    resource: "https://doi.org/10.48550/arxiv.2412.15226"
    title: "Angxuan Chen, Yuang Wei, Huixiao Le, Yan Zhang. (2024). Learning-by-Teaching with ChatGPT: The Effect of Teachable ChatGPT Agent on Programming Education. arXiv. https://arxiv.org/abs/2412.15226 [doi:10.48550/arxiv.2412.15226](https://doi.org/10.48550/arxiv.2412.15226)"
    author: Angxuan Chen, Yuang Wei, Huixiao Le, Yan Zhang
    q: 2
    i: 3
    kind: causal
    rigour: 1
  - id: xu-et-al-2026
    resource: "https://doi.org/10.1145/3772318.3790298"
    title: "Xu, Z., Zhang, J., Tang, A., & Lee, Y.-C. (2026). Who You Explain To Matters: Learning by Explaining to Conversational Agents with Different Pedagogical Roles. *Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems*, 1-24. [https://doi.org/10.1145/3772318.3790298](https://doi.org/10.1145/3772318.3790298)"
    author: "Xu, Z., Zhang, J., Tang, A., & Lee, Y.-C."
    q: 2
    i: 1
    n: 96 online adults
    kind: causal
    rigour: 2
  - id: jin-et-al-2025
    resource: "https://doi.org/10.48550/arxiv.2504.00636"
    title: "Jin, L., Lin, B., Hong, M., Zhang, K., & So, H.-J. (2025). Exploring the Impact of an LLM-Powered Teachable Agent on Learning Gains and Cognitive Load in Music Education. arXiv. [https://doi.org/10.48550/arxiv.2504.00636](https://doi.org/10.48550/arxiv.2504.00636)"
    author: "Jin, L., Lin, B., Hong, M., Zhang, K., & So, H.-J."
    q: 2
    i: 3
    n: 28 university students
    kind: causal
    rigour: 1
---

# In one small programming study, students who taught a ChatGPT teachable agent achieved greater knowledge gains than students who learned the same material from online videos

> **Claim** · [All claims](index.md)
> **Evidence** · 3 studies · 3 causal `r1`–`r2` · `q2` · `i1`–`i3`
> **Currency** · newest study 2026 · checked against its sources 2026-12-24 (automated, 3 of 3 entries) · not reviewed by a person

## Subclaims
`q2 i3` In a controlled experiment on the eight queens puzzle, the experimental group that taught a ChatGPT agent scored significantly higher on the knowledge post-test than the video-only control group (adjusted means 11.86 vs 10.53, η2 = 0.74). [→ Angxuan Chen 2024](#angxuan-chen-2024)
`q2 i1` Explaining economics to a chatbot tutee did not lead to reliably higher test scores than explaining it to an unresponsive chatbot. [→ Xu et al. 2026](#xu-et-al-2026)
`q2 i3` In a very small music study, students who worked with a language-model tutee scored higher on a theory test than students who analysed the music alone. [→ Jin et al. 2025](#jin-et-al-2025)

## Evidence

### Angxuan Chen 2024

Angxuan Chen, Yuang Wei, Huixiao Le, Yan Zhang. (2024). Learning-by-Teaching with ChatGPT: The Effect of Teachable ChatGPT Agent on Programming Education. arXiv. https://arxiv.org/abs/2412.15226 [doi:10.48550/arxiv.2412.15226](https://doi.org/10.48550/arxiv.2412.15226)

`q2 · i3` · `causal · r1`

ANCOVA with pre-test scores as covariate compared students who taught a gpt-4 teachable agent with students who learned from online videos; the experimental group "had a higher adjusted average score than CG (11.86 > 10.53)", with F = 35.54 and η2 = 0.74. Checked against the arXiv full text on 2026-10-15: Table 2 prints η2 = 0.74 for this two-group contrast (EG n = 20, CG n = 21), but it does not square with the paper's own figures. F = 35.54 on 1 and 38 degrees of freedom implies a partial η2 of about 0.48, and the unadjusted means and SDs (11.90, SD 2.09, against 10.76, SD 1.02) imply a d of about 0.7. So the effect is probably large or medium-to-large, but the printed 0.74 overstates it.

> "The ANCOV A results showed that the three groups were significantly different in knowledge test scores (F = 35.54, p < 0.05, η2 = 0.74) (as shown in Table 2) that EG had a higher adjusted average score than CG (11.86 > 10.53)."

### Xu et al. 2026

Xu, Z., Zhang, J., Tang, A., & Lee, Y.-C. (2026). Who You Explain To Matters: Learning by Explaining to Conversational Agents with Different Pedagogical Roles. *Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems*, 1-24. [https://doi.org/10.1145/3772318.3790298](https://doi.org/10.1145/3772318.3790298)

`q2 · randomised experiment` · `i1 · small and not significant, partial eta squared = 0.05 across four groups` · `n=96 online adults` · `causal · r2`

Adults studied a text on supply and demand and were then randomised to explain a case to a chatbot acting as a novice they had to teach, a peer or a challenger, or to a control chatbot that only acknowledged what they wrote. With pretest scores controlled, scores on a 20-item test did not differ between the four groups (F(3, 91) = 1.54, p = .21, partial eta squared = 0.05). Raw means were 16.83 after teaching the novice and 15.04 in the control group. The control group also explained the material, so the study tests the value of a responsive tutee, not of teaching over watching videos.

> "The results showed no statistically significant difference among the four conditions, 𝐹(3, 91) = 1.54,𝑝 =.21,𝜂2 𝑝 = 0.05"

### Jin et al. 2025

Jin, L., Lin, B., Hong, M., Zhang, K., & So, H.-J. (2025). Exploring the Impact of an LLM-Powered Teachable Agent on Learning Gains and Cognitive Load in Music Education. arXiv. [https://doi.org/10.48550/arxiv.2504.00636](https://doi.org/10.48550/arxiv.2504.00636)

`q2 · small controlled experiment (workshop preprint)` · `i3 · large effect, eta squared = 0.35` · `n=28 university students` · `causal · r1`

University students with some music training had the same two days of teaching and then analysed a Mozart sonata, either in dialogue with a language-model tutee or alone with the teaching materials and recorded lecture videos. Adjusted posttest scores were higher with the tutee (59.65 against 46.94, p < .001, eta squared = 0.35). Four of the 16 control students dropped out, and how students were assigned is not stated. The comparison was independent analysis of a music score with lecture videos to refer to, not a lesson taught by video.

> "The adjusted mean post-test scores were 59.65 (𝑆𝐸 = 1.69) for the experimental group and 46.94 (𝑆𝐸 = 2.00) for the control group."

## Discussion

Problems in the article itself, found on checking this page against it: The printed eta squared values cannot be right: with 41 students in two groups, F = 35.54, 7.39, 4.32, 37.26 and 18.97 imply partial eta squared of about 0.48, 0.16, 0.10, 0.50 and 0.33, not the printed 0.74, 0.37, 0.26, 0.75 and 0.61.

The two studies with a gain are very small (41 and 28 students) and compare teaching a chatbot with watching videos or working alone. When the control group also had to explain the material, a chatbot tutee gave no reliable test advantage. The benefit may therefore come from explaining, not from having an AI tutee, but the null result had 24 people per group and is not evidence that the two are equal.

## Related Claims

- [Learning By Teaching Improves Tutor Learning](learning-by-teaching-improves-tutor-learning.md) — the general claim this finding bears on, with the studies behind it

- [Discussion promotes more active thinking than lecture, though lecture is no worse for transmitting information](discussion-promotes-more-active-thought-than-lecture.md) — the general claim this finding bears on, with the studies behind it
- [University students who taught a ChatGPT agent after watching instructional videos scored higher on pseudocode clearness and readability, but not correctness, than students who had only the videos](chatgpt-teachable-agent-code-clearness-readability.md) — related
- [Students teaching the ChatGPT agent passed the online judge with fewer code submission attempts than control students](chatgpt-teachable-agent-fewer-submission-attempts.md) — related
- [Teaching a ChatGPT agent does not significantly improve code correctness compared with writing code independently from videos](chatgpt-teachable-agent-no-correctness-gain.md) — related
- [Teaching a ChatGPT agent improves students' self-regulated learning, specifically self-efficacy and use of cognitive strategies](chatgpt-teaching-self-efficacy-cognitive-strategies.md) — related
- [Teaching a ChatGPT agent does not significantly change students' test anxiety](chatgpt-teaching-test-anxiety-no-difference.md) — related
- [Learners receiving ChatGPT-generated hints showed statistically significant learning gains compared to a no-hint control in an online mathematics tutoring experiment](chatgpt-hints-significant-gains-versus-control.md) — related
- [Fourth-graders whose teachers chose to add a teachable agent to the standard science curriculum gained more on curriculum tests and on hierarchical reasoning tests than students taught with the curriculum alone](ta-improves-basic-and-added-value-gains-fourth-grade.md) — a narrower finding that bears on this claim
- [TAIA produced higher adjusted post-test scientific achievement than worksheet-supported inquiry, controlling for pre-test and ICT competency](taia-higher-posttest-achievement-rural.md) — related
- [Conversational-agent prompts during peer dialogue improved computer science students' outcomes at both the individual and the dyad level, according to an editorial summary of one experiment](conversational-agent-prompts-improve-individual-and-dyad-outcomes.md) — related
- [In one-to-one laboratory sessions, flipped teaching with structured interaction led to higher post-test scores than lecture-based teaching or a video lecture with spontaneous interaction](structured-interaction-flipped-classroom-improves-learning.md) — related
- [Young primary school students can act as successful tutors of a teachable agent](young-students-successful-agent-tutors.md) — related
- [Preservice teachers who took the video lectures gained more knowledge on all three topics than a non-randomised control group that only took the tests](video-lecture-overall-effectiveness.md) — related
- [A chatbot-based self-directed learning program for mechanical ventilation nursing raises nursing students' clinical reasoning competency more than video lectures alone](chatbot-sdl-raises-clinical-reasoning-competency.md) — related
- [ChatGPT-assisted learners report higher posttest learning motivation and self-efficacy than video-only learners](chatgpt-assisted-learning-raises-motivation-self-efficacy.md) — related
- [ChatGPT-assisted and video-only groups show no significant difference in theoretical knowledge test scores before operational learning](no-group-difference-theoretical-knowledge-pretest.md) — related
- [ChatGPT-assisted students excelled in advanced topics such as recursion and dynamic programming, scoring 15-20% higher than the TA-only group](chatgpt-assisted-advanced-topics-15-20-percent-higher.md) — related
- [Students who analyzed music with the LLM-based teachable agent Chat Melody achieved significantly higher adjusted post-test scores than students who analyzed independently](chat-melody-higher-music-theory-posttest.md) — a narrower finding that bears on this claim
- [Students who worked with the teachable agent reported lower mental effort than students who worked alone, while the difference in reported mental load was not significant](chat-melody-mental-effort-not-mental-load.md) — related
- [In a small trial with 14 working adults, those who discussed lectures with the Feynman Bot had a higher mean learning gain than passive learners, with no significance test reported](feynman-bot-higher-learning-gain.md) — a narrower finding that bears on this claim
- [In basic programming courses, students using ChatGPT-assisted flipped learning achieved a significantly greater mean normalized learning gain than students using video-based flipped learning](chatgpt-flipped-higher-normalized-learning-gain.md) — related
- [Teaching a basic LLM tutee produced knowledge-telling rather than knowledge-building](basic-llm-tutee-yields-knowledge-telling.md) — learners who taught a basic chatbot mostly repeated what they knew
