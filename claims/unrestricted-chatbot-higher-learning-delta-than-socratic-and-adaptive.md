---
type: claim
title: In an immediate post-test design, participants with an unrestricted chatbot achieved significantly higher learning deltas than participants with a Socratic chatbot (d = 0.80) or an EEG-adaptive exercise system (d = 0.85)
description: In an immediate post-test design, participants with an unrestricted chatbot achieved significantly higher learning deltas than participants with a Socratic chatbot (d = 0.80) or an EEG-adaptive exercise system (d = 0.85)
id: unrestricted-chatbot-higher-learning-delta-than-socratic-and-adaptive
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-12-23
sources:
  - id: alexandre-clin-deffarges-2026
    resource: "https://doi.org/10.48550/arxiv.2609.00584"
    title: "Alexandre Clin Deffarges, Nataliya Kosmyna, and Pattie Maes. (2026). Socrates went Nuclear: Comparing Interaction Strategies for AI systems in a Learning Context using Brain Sensing. arXiv preprint arXiv:2609.00584. https://arxiv.org/abs/2609.00584 [doi:10.48550/arxiv.2609.00584](https://doi.org/10.48550/arxiv.2609.00584)"
    author: Alexandre Clin Deffarges, Nataliya Kosmyna, and Pattie Maes
    q: 2
    i: 3
    kind: causal
    rigour: 2
  - id: alexandre-clin-deffarges-2026-2
    resource: "https://arxiv.org/abs/2609.00584"
    title: "Alexandre Clin Deffarges, Nataliya Kosmyna, and Pattie Maes. (2026). Socrates went Nuclear: Comparing Interaction Strategies for AI systems in a Learning Context using Brain Sensing. arXiv preprint arXiv:2609.00584. https://arxiv.org/abs/2609.00584"
    author: Alexandre Clin Deffarges, Nataliya Kosmyna, and Pattie Maes
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# In an immediate post-test design, participants with an unrestricted chatbot achieved significantly higher learning deltas than participants with a Socratic chatbot (d = 0.80) or an EEG-adaptive exercise system (d = 0.85)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q2` · `i3` large
> **Currency** · newest study 2026 · checked against its sources 2026-12-23 (automated, 2 of 2 entries) · not reviewed by a person

## Subclaims
`q2 i3` The unrestricted chatbot condition produced significantly higher learning delta than the Socratic condition (d = 0.80) and the adaptive condition (d = 0.85), against the authors' hypothesis H1. [→ Alexandre Clin Deffarges 2026](#alexandre-clin-deffarges-2026)
`q2 i?` A linear mixed model on 500 per-question change scores confirmed the same pattern: Full significantly outperformed Socratic and Adaptive, which did not differ from each other. [→ Alexandre Clin Deffarges 2026 (2)](#alexandre-clin-deffarges-2026-2)

## Evidence

### Alexandre Clin Deffarges 2026

Alexandre Clin Deffarges, Nataliya Kosmyna, and Pattie Maes. (2026). Socrates went Nuclear: Comparing Interaction Strategies for AI systems in a Learning Context using Brain Sensing. arXiv preprint arXiv:2609.00584. https://arxiv.org/abs/2609.00584 [doi:10.48550/arxiv.2609.00584](https://doi.org/10.48550/arxiv.2609.00584)

`q2 · i3` · `causal · r2`

Controlled experiment with 50 participants randomized by sequential allocation to three modes (17 Full, 17 Socratic, 16 Adaptive). One-way ANOVA on per-participant mean delta showed a significant main effect of mode (F(2,47)=3.948, p=.026); Welch's t-tests gave a large effect of "𝑑= 0.80(large effect)" for Full vs. Socratic and d = 0.85 for Full vs. Adaptive.

> "Full vs. Socratic: 𝑡= 2.345,𝑝=. 025,𝑑= 0.80(large effect). Participants with unrestricted access achieved significantly higher deltas than those in the Socratic condition."

### Alexandre Clin Deffarges 2026 (2)

Alexandre Clin Deffarges, Nataliya Kosmyna, and Pattie Maes. (2026). Socrates went Nuclear: Comparing Interaction Strategies for AI systems in a Learning Context using Brain Sensing. arXiv preprint arXiv:2609.00584. https://arxiv.org/abs/2609.00584

`q2 · i?` · `causal · r2`

Linear mixed model on all 500 per-question learning-delta change scores with participant as random intercept; Socratic/Full estimate = -9.60, p=.009; Adaptive/Full estimate = -8.92, p=.017; Adaptive/Socratic estimate = 0.68, p=.855. No effect size printed for the LMM contrasts.

> "The LMM confirms the same pattern as the ANOVA/Welch analyses : the Full condition significantly outperforms the 2 other conditions, while Socratic and Adaptive do not differ significantly."

## Studies bearing on this claim

<!-- synthesis:start -->
*Does a tutor that answers with guiding questions, rather than giving answers or explanations, produce more learning?* This table gathers the studies behind this claim and the 18 narrower claims that bear on it: **9 distinct studies** (8 causal, 1 quant-synthesis), `q2`–`q3`, 5 of 9 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Alexandre Clin Deffarges 2026](https://doi.org/10.48550/arxiv.2609.00584) | q2 · causal · r2 | i3; i? | this claim; [Socratic participants required nearly twice as many attempts to reach the 80% mastery thre](socratic-more-attempts-many-never-reach-mastery.md) (supports); [Socratic-mode participants progressively disengaged from the chatbot: message counts decli](socratic-mode-progressive-disengagement.md) (supports) |
| [Madeleine Eastwood 2026](https://doi.org/10.48550/arxiv.2609.29995) | q3 · causal · r2 | i? | [Direct conditions descriptively show higher post-task full comprehension than Socratic con](direct-conditions-higher-full-comprehension.md) (supports); [Students rate the Socratic + Full Context AI TA significantly lowest for perceived support](socratic-full-context-ai-ta-lowest-task-completion-rating.md) (supports); [15% of students used an external LLM, with the highest descriptive rate in the Socratic + ](external-llm-use-inadequate-guidance.md) (supports); [Socratic + No Context produces the highest query volume and Direct + No Context the longes](ai-ta-query-volume-and-message-length.md) (qualifies) |
| [Han Xue 2026](https://doi.org/10.3390/bs16071069) | q2 / q3 · causal · r? | i3; i2; i?; i1 | [The customized agent's advantage in short-term task improvement emerges under directive fe](agent-type-outcome-advantage-only-under-directive-feedback.md) (counts against); [Socratic feedback is associated with higher task orientation and comprehension monitoring ](socratic-feedback-comprehension-monitoring-task-orientation.md) (counts against); [Directive feedback is associated with higher cognitive load than Socratic feedback, with n](directive-feedback-higher-cognitive-load.md) (counts against); [Qualitatively, Socratic prompts supported reflective monitoring while directive feedback w](socratic-prompts-reflection-directive-overload-qualitative.md) (counts against) |
| [Hou 2026](https://doi.org/10.48550/arxiv.2609.22993) | q3 · causal · r2 | i? | [A contingent AI tutor places metacognitive demand equal to a question-only tutor and highe](contingent-tutor-metacognitive-demand-matches-withholding-tutor.md) (qualifies); [Frustration under the contingent tutor sat between the answer-on-request assistant and the](contingent-tutor-frustration-between-baselines.md) (qualifies); [A contingent tutor surrendered the full answer in one session in sixteen, against one in s](contingent-scaffolding-surrenders-full-answer-least.md) (qualifies) |
| [Slezak 2011](https://doi.org/10.48550/arxiv.1110.0050) | q2 · causal · r2 | i?; i1 | [On a topic students had already met (work-energy theorem), groups led by a highly skilled ](instructor-quality-matters-with-prior-knowledge.md) (counts against); [Socratic dialogue by a skilled but inefficient teaching assistant underperformed: lengthy,](socratic-dialogue-needs-efficiency-and-summaries.md) (qualifies) |
| Asher 2026 | q3 · causal · r3 | i1 | [Socratic LLM tutoring improved learning on practice-aligned transfer questions by 0.24 SD ](socratic-tutoring-practice-aligned-transfer-benefit.md) (counts against) |
| [Dzikovska 2014](https://doi.org/10.1007/s40593-014-0017-9) | q3 · causal · r2 | i? | [Dynamically generated natural-language feedback was not demonstrated to be superior to a n](beetle-ii-elicit-vs-tell-no-superiority.md) (qualifies) |
| [Chi et al. 2001](https://doi.org/10.1207/s15516709cog2504_1) | q2 · causal · r1 | i? | [Human tutoring has a medium effect over no tutoring, and one small study found no reliable](tutoring-effectiveness-comes-from-scaffolding-and-feedback.md) (qualifies) |
| [VanLehn 2011](https://doi.org/10.1080/00461520.2011.611369) | q3 · quant-synthesis · r? | i2 · medium effect, d=0.79 (human tutoring vs. no tutoring) | [Human tutoring has a medium effect over no tutoring, and one small study found no reliable](tutoring-effectiveness-comes-from-scaffolding-and-feedback.md) (qualifies) |
<!-- synthesis:end -->

## Discussion

## Related Claims

- [Across the reviewed corpus, explanation-first and solution-withholding designs, graduated hints, and test- and rubric-grounded assessment are consistently associated with more positive reported outcomes than unconstrained chat interfaces](genai-design-patterns-outcome-valence.md) — the general claim this finding bears on, with the studies behind it

- [Open AI use gives as good or better supported work, while limits on the AI improve later unaided work in some studies and not in others](genai-supported-performance-independent-divergence.md) — the general claim this finding bears on, with the studies behind it

- [Persistence and performance costs concentrate among participants who used the AI to obtain direct solutions, while hint-users resemble controls](persistence-costs-concentrated-among-direct-solution-users.md) — the general claim this finding bears on, with the studies behind it

- [Intelligent tutoring systems improve achievement over non-individualised instruction](adaptive-learning-improves-outcomes.md) — the general claim this finding bears on, with the studies behind it
- [In the EEG-adaptive mode, mean learning gain per question rose from Δ = 3.16 on Q1 to Δ = 19.97 on Q9, which the authors read as a warm-up effect of an unfamiliar system](adaptive-mode-per-question-delta-increase-warm-up.md) — related
- [No significant difference in perceived learning across the three modes (p = .845), despite the unrestricted mode's nearly double objective learning delta](no-perceived-learning-difference-across-modes.md) — related
- [Socratic-mode participants progressively disengaged from the chatbot: message counts declined after question 5 and EEG engagement fell to its lowest value at question 10](socratic-mode-progressive-disengagement.md) — related
- [Socratic participants required nearly twice as many attempts to reach the 80% mastery threshold as Full participants (d = -2.01), and 58% of the exercises of Socratic participants who abandoned the dialogue mid-way never reached the threshold](socratic-more-attempts-many-never-reach-mastery.md) — related
- [The EEG-adaptive exercise condition produced significantly higher cognitive engagement during training than the unrestricted chatbot condition (p = .018), and was the only condition above the 0.5 baseline](adaptive-mode-higher-eeg-engagement.md) — related
- [Most unrestricted-mode interactions were direct answer retrieval: 52.9% of exercise interactions were copy-paste of the question, and participant answers were linguistically near-identical to chatbot text in 25.3% of cases](unrestricted-mode-answer-retrieval-copy-paste.md) — related
- [Guidance, immediate feedback, and system-directed control showed unadjusted moderator signals that did not survive multiplicity adjustment, making them hypothesis-generating only](design-moderators-unadjusted-only-hypothesis-generating.md) — related
- [The customized agent's advantage in short-term task improvement emerges under directive feedback but not under Socratic feedback](agent-type-outcome-advantage-only-under-directive-feedback.md) — related
- [Socratic feedback is associated with higher task orientation and comprehension monitoring than directive feedback; on feedback regulation it has no main effect, but its effect depends on agent type](socratic-feedback-comprehension-monitoring-task-orientation.md) — reports the opposite
- [Socratic dialogue by a skilled but inefficient teaching assistant underperformed: lengthy, unsummarized checkpoints may leave students without clear understanding](socratic-dialogue-needs-efficiency-and-summaries.md) — related
- [Prompt-literacy guidance was associated with higher transcript-coded rule-following compliance than unrestricted LLM access, mainly in process-over-answer and stepwise-hint behaviors](guided-llm-training-raises-rule-following-compliance.md) — related
- [Human-tutoring transcript analysis informed BEETLE II tactics, including defaulting to the full answer after three unsuccessful elicitation attempts](tutor-tactics-three-attempt-bottom-out.md) — related
- [No significant between-group differences in pre-test, post-test, or improvement (delta) performance scores across the three training mixes](no-between-group-delta-differences-pt-cl-mixes.md) — reports the opposite
- [Intelligent tutoring systems show generally positive effects on learning, whereas naive chatbots delivering pre-digested answers limit reflection and critical engagement](pedagogically-aligned-ai-enhances-outcomes.md) — reports the opposite
- [Direction of effects varies by AI role: tutor/mentor systems favored AI in 5 of 6 studies (83%) and feedback generators in 8 of 10 (80%), versus simulation-only in 1 of 5 (20%)](ai-vp-effect-varies-by-ai-role.md) — related
- [Socratic tutoring raised situational interest and judgments of learning relative to explanation-only conditions](socratic-tutoring-raises-interest-and-jol.md) — reports the opposite
- [Students' perceived ease of use of the Socratic agent decreased significantly while trust did not decline](socratic-agent-ease-of-use-decreased.md) — related
- [Socratic LLM tutoring improved learning on practice-aligned transfer questions by 0.24 SD relative to explanation-only feedback conditions](socratic-tutoring-practice-aligned-transfer-benefit.md) — related
- [Prospective biology teachers in a section using an AI Socratic tutor reached higher overall argumentation quality than a section using peer discussion, in a non-randomised comparison](genai-socratic-tutor-higher-argumentation-quality.md) — related
