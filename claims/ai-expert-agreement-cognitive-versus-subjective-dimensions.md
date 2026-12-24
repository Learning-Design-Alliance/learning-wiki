---
type: claim
title: LLM-based rubric scores agreed with expert ratings at the total-score level and on cognitive-process dimensions, but agreement was low for more subjective dimensions
description: LLM-based rubric scores agreed with expert ratings at the total-score level and on cognitive-process dimensions, but agreement was low for more subjective dimensions
id: ai-expert-agreement-cognitive-versus-subjective-dimensions
aliases: [ai-expert-agreement-cognitive-dimensions]
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-12
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-12-05
sources:
  - id: zhang-hui-2026
    resource: "https://doi.org/10.2196/96819"
    title: "Zhang Hui, Qu Lihui, Zheng Jianmin, Xiong Yi, Bai Hongbo, Ji Ruiying, Liu Guohui, Chen Wanling, Cheng Zirui, Chen Youbang, Yang Chun-tao. (2026). What Platform Scores Miss: Multidimensional Evaluation of AI Teaching Agents in Medical Education. JMIR Medical Education. https://doi.org/10.2196/96819"
    author: Zhang Hui, Qu Lihui, Zheng Jianmin, Xiong Yi, Bai Hongbo, Ji Ruiying, Liu Guohui, Chen Wanling, Cheng Zirui, Chen Youbang, Yang Chun-tao
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# LLM-based rubric scores agreed with expert ratings at the total-score level and on cognitive-process dimensions, but agreement was low for more subjective dimensions

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · checked against its sources 2026-12-05 (automated, 1 of 1 entry) · not reviewed by a person

## Subclaims

`q2 i?` AI and expert total scores correlated positively (r=0.61; ICC=0.51), with agreement strongest on cognitive-process dimensions and near-zero or negative ICC for role-play quality and the two 5-point dimensions. [→ Zhang Hui 2026](#zhang-hui-2026)

`q3 i?` AI and expert total scores were positively correlated (r=0.61; ICC=0.51), with agreement strongest on cognitive-process dimensions and near zero or negative ICC for role-play quality and the two 5-point dimensions. [→ Zhang Hui MM 2026](#zhang-hui-2026)

## Evidence

### Zhang Hui 2026

Zhang Hui, Qu Lihui, Zheng Jianmin, Xiong Yi, Bai Hongbo, Ji Ruiying, Liu Guohui, Chen Wanling, Cheng Zirui, Chen Youbang, Yang Chun-tao. (2026). What Platform Scores Miss: Multidimensional Evaluation of AI Teaching Agents in Medical Education. JMIR Medical Education. https://doi.org/10.2196/96819

`q2 · i?` · `design · r2`

Validation rescoring of a stratified subset of 40 dialogues spanning all 8 agents by a blinded medical-education expert using the identical rubric; the article reports "r=0.61; ICC=0.51" at the total-score level.

> "AI and expert ratings were closely aligned in magnitude (mean totals 79.1 vs 78.5) and were positively correlated at the total-score level (r=0.61; ICC=0.51)."

<!-- merged 2026-11-04 from ai-expert-agreement-cognitive-dimensions: that page's entry for this study, which differed from the one above, kept verbatim.
### Zhang Hui MM 2026

Zhang Hui MM, Qu Lihui PHD, Zheng Jianmin MMgmt, Xiong Yi MSc, Bai Hongbo MSc, Ji Ruiying MSc, Liu Guohui MSc, Chen Wanling MD, Cheng Zirui MD, Chen Youbang MSc, Yang Chun-tao PhD. (2026). What Platform Scores Miss: Multidimensional Evaluation of AI Teaching Agents in Medical Education. JMIR Medical Education. https://doi.org/10.2196/96819

`q3 · i?`

Validation subset of 40 dialogues spanning all 8 agents, independently rescored by a blinded medical-education expert using the identical rubric. Low per-dimension ICC "reflects a ceiling effect rather than rater disagreement."

> "AI and expert ratings were closely aligned in magnitude (mean totals 79.1 vs 78.5) and were positively correlated at the total-score level (r=0.61; ICC=0.51)."
-->

## Discussion

## Related Claims

- [An automated LLM assessor rates 3E clinical communication skills with agreement comparable to individual human raters](llm-assessor-agrees-with-human-raters-3e.md) — the general claim this finding bears on, with the studies behind it

- [An LLM-based AI Evaluator agrees with expert human raters on collaboration transcripts at a level similar to inter-expert agreement](llm-evaluator-agreement-matches-expert-raters.md) — related
- [The automated scoring system's agreement with human raters varied widely by dimension, with information fidelity showing a weak, non-significant correlation](yunyi-human-agreement-varies-by-dimension.md) — related
- [LLM-as-a-Judge scores correlate with blinded human expert judgments, more strongly for Medical Narrative Generation than Story Direction](llm-judge-correlates-human-experts-medgame.md) — related
- [AI-assigned total scores on a handwritten chemistry exam align strongly with TA-assigned totals (R2 = 0.91), while per-problem agreement is lower (R2 = 0.61–0.85)](ai-total-scores-align-with-ta-grades-chemistry-exam.md) — related
- [Platform-generated scores and rubric-based teaching quality produced substantially divergent rankings of the same AI teaching agents](platform-rubric-rankings-diverge-ai-teaching-agents.md) — related
- [In Support & Evidence and Claim & Focus, teacher and AES scores agreed at the lowest and highest rubric points but diverged in the middle, with teachers more likely to score a 2 and the AES a 3](teacher-aes-agree-tails-diverge-middle.md)
- [AI teaching agents differed most on knowledge-related dimensions and least on role-play quality, with adaptive difficulty calibration a shared weakness](agents-differ-knowledge-not-role-performance.md) — related
- [Expert-in-the-loop revision substantially improves medical accuracy and educational quality of generated storylines](expert-revision-improves-generated-medical-storylines.md) — related
- [Expert tutors' lesson-planning and practice-design leaderboards separated AI models, and expert-rated practice design correlated with fewer student answer disputes](expert-leaderboards-separate-ai-tutors.md) — related
- [Students agreed that Learning Analytics SRL rubric scores represented their approach to learning well](students-agree-rubric-scores-represent-approach-to-learning.md) — related
- [LLM-generated total scores showed moderate agreement with faculty ratings of VSP history-taking performance (ICC(2,1)=0.51)](llm-vsp-scoring-moderate-agreement-faculty.md) — related
- [Automated formative scores showed strong rank-order agreement with blinded expert ratings for participation, reflection, and reasoning dimensions](maple-cr-formative-expert-convergence.md) — related
- [LLM-generated scores on multimodal OSPE items correlate strongly with human scores in rank order yet diverge substantially on categorical pass/fail decisions](llm-ospe-rank-agreement-paradox.md) — related
- [AI-generated OPTION-12 ratings of shared decision-making in AI-simulated consultations agree strongly with one human expert's ratings but run slightly higher](ai-human-option12-agreement-feasibility.md) — related
- [ChatGPT LLM scores showed only moderate agreement with human transcript scores.](llm-moderate-agreement-human-scores.md) — related
- [Crowd-sourced rubric scoring by trained laypeople produces scores comparable to expert raters at substantially lower cost](crowd-sourced-assessment-comparable-expert-lower-cost.md) — related
- [Rater agreement for the TEAM Assessment Tool was near or above 0.5 for 8 of 11 questions, with lower agreement on the more subjective composure and morale items](team-tool-rater-agreement-icc.md) — related
- [Item-level scoring consistency is poor for several subjective rubric items, with ICCs near or below 0.4](poor-item-level-icc-subjective-osce-items.md) — related
- [Expert-rated quality of LLM feedback averages 3.98 on a five-point guidance rubric but varies substantially by item (Q9: 4.55; Q15: 3.33)](feedback-guidance-quality-varies-by-item.md) — related
- [LLM-derived rubric scores show strong agreement with expert judgments in a field study of middle school students](llm-rubric-scores-agree-with-expert-judgments.md) — reports the opposite
- [A hosting platform's built-in session-review feature rated every simulated cheater as honest, while rubric-based transcript review discriminated](platform-review-tools-rate-cheaters-honest.md) — related
- [In a haptic dental implant simulator, software-generated scores agreed only moderately to poorly with scores from an expert's rubric, so automated scores need expert oversight](software-expert-score-agreement-poor.md) — related
- [Reflective writing showed stronger cognitive depth than human-AI synergy or transfer, consistent with critical rather than destructive trust](socratic-agent-reflection-cognitive-depth-pattern.md) — related
