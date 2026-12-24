---
type: claim
title: "Open AI use gives as good or better supported work, while limits on the AI improve later unaided work in some studies and not in others"
description: "Open AI use gives as good or better supported work, while limits on the AI improve later unaided work in some studies and not in others"
id: genai-supported-performance-independent-divergence
status: review
generated:
  by: claude/unspecified
  at: 2026-12-24
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-12-24
sources:
  - id: chen-x-2026
    title: Chen X 2026
    q: 2
    i: "?"
    kind: causal
    rigour: 2
  - id: fan-chang-2026
    resource: "https://doi.org/10.3390/bs16091671"
    title: "Fan, M., & Chang, P. (2026). Telling Students to Evaluate Does Not Make It Happen: Task Stage, Offloading Tendency, and Error Detection in AI-Assisted Student Writing. *Behavioral Sciences, 16*(9), 1671. [https://doi.org/10.3390/bs16091671](https://doi.org/10.3390/bs16091671)"
    author: "Fan, M., & Chang, P."
    q: 3
    i: 1
    n: 639 undergraduates analysed at the main site (744 randomised)
    kind: causal
    rigour: 2
  - id: sankaranarayanan-2026
    resource: "https://doi.org/10.48550/arxiv.2602.20206"
    title: "Sankaranarayanan, S. (2026). Mitigating \"Epistemic Debt\" in Generative AI-Scaffolded Novice Programming using Metacognitive Scripts. arXiv. [https://doi.org/10.48550/arxiv.2602.20206](https://doi.org/10.48550/arxiv.2602.20206)"
    author: Sankaranarayanan, S.
    q: 3
    i: "?"
    n: 78 novice programmers recruited online
    kind: causal
    rigour: 2
  - id: bastani-et-al-2025
    resource: "https://doi.org/10.1073/pnas.2422633122"
    title: "Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., & Mariman, R. (2025). Generative AI without guardrails can harm learning: Evidence from high school mathematics. *Proceedings of the National Academy of Sciences, 122*(26), e2422633122. [https://doi.org/10.1073/pnas.2422633122](https://doi.org/10.1073/pnas.2422633122)"
    author: "Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., & Mariman, R."
    q: 3
    i: "?"
    n: nearly 1,000 high school students in about fifty classes
    kind: causal
    rigour: 3
---

# Open AI use gives as good or better supported work, while limits on the AI improve later unaided work in some studies and not in others

> **Claim** · [All claims](index.md)
> **Evidence** · 4 studies · 4 causal `r2`–`r3` · `q2`–`q3` · `i1` small
> **Currency** · newest study 2026 · checked against its sources 2026-12-24 (automated, 4 of 4 entries) · not reviewed by a person

## Subclaims
`q2 i?` During supported assignments, observed writing means were highest in the open collaboration condition and increased across assignments in all conditions. [→ Chen X 2026](#chen-x-2026)
`q2 i?` At the Week 8 independent no-AI assessment, the bounded-support condition had the highest observed means on all four outcomes. [→ Chen X 2026](#chen-x-2026)
`q3 i1` Letting AI draft did not harm later unaided report writing when students had to evaluate and revise the draft; it beat an arrangement in which AI only commented on the student's own draft. [→ Fan & Chang 2026](#fan-chang-2026)
`q3 i?` In novice programming, unrestricted and scaffolded AI gave similar supported products, but far fewer unrestricted users could repair their code once AI was removed. [→ Sankaranarayanan 2026](#sankaranarayanan-2026)
`q3 i?` In high school mathematics, a hint-only AI tutor gave higher supported scores than an open chat, and on the unaided exam it avoided the open chat's loss without beating no AI. [→ Bastani et al. 2025](#bastani-et-al-2025)

## Evidence

### Chen X 2026

Chen X (2026) Layer-sensitive cognitive offloading in generative AI-assisted writing: supported performance and independent no-AI outcomes. Front. Psychol. 17:1906199. https://doi.org/10.3389/fpsyg.2026.1906199

`q2 · i?` · `causal · r2`

Class-clustered quasi-experimental comparison of three conditions across three intervention assignments in six intact classes (168 students). The article reports that supported-writing means "were highest in open collaboration" on aggregated supported writing quality (open M = 4.02, bounded 3.83, no-AI 3.57).

> "Observed supported-writing means increased across assignments in all conditions and were highest in open collaboration (Table5)."

<!-- merged duplicate entry 2026-10-15:
### Chen X 2026 (2)

Chen X (2026) Layer-sensitive cognitive offloading in generative AI-assisted writing: supported performance and independent no-AI outcomes. Front. Psychol. 17:1906199. https://doi.org/10.3389/fpsyg.2026.1906199

`q2 · i?` · `causal · r2`

Supervised Week 8 independent no-AI near-transfer essay scored blind by two raters; the article reports the bounded condition "had the highest observed Week 8 means" (e.g., writing quality 3.88 vs open 3.59).

> "The bounded condition had the highest observed Week 8 means (Table10)."
-->

### Fan & Chang 2026

Fan, M., & Chang, P. (2026). Telling Students to Evaluate Does Not Make It Happen: Task Stage, Offloading Tendency, and Error Detection in AI-Assisted Student Writing. *Behavioral Sciences, 16*(9), 1671. [https://doi.org/10.3390/bs16091671](https://doi.org/10.3390/bs16091671)

`q3 · randomised experiment` · `i1 · small effect, d = 0.35 for AI drafting over AI evaluating` · `n=639 undergraduates analysed at the main site (744 randomised)` · `causal · r2`

Undergraduates were randomised to one of four ways of sharing report writing with AI over four weekly rounds, then wrote a new report without AI in Week 6. Students who evaluated and revised an AI draft (mean 16.01 of 24) and students who judged AI edits to their own draft (15.92) wrote better unaided reports than students whose own draft was only evaluated by AI (14.59) and students with no AI (14.60). The first group's advantage over the AI-evaluates group was d = 0.35 (95% CI 0.13 to 0.57). The test came straight after the last round, and the arms divided the work by stage, so they are not the same as open and bounded use.

> "Having AI draft outperformed having AI evaluate, d = 0.35, 95% CI [0.13, 0.57], Holm-adjusted p = 0.004; likewise, having AI revise outperformed having AI evaluate, d = 0.36 [0.14, 0.58], p = 0.004"

### Sankaranarayanan 2026

Sankaranarayanan, S. (2026). Mitigating "Epistemic Debt" in Generative AI-Scaffolded Novice Programming using Metacognitive Scripts. arXiv. [https://doi.org/10.48550/arxiv.2602.20206](https://doi.org/10.48550/arxiv.2602.20206)

`q3 · randomised experiment (preprint)` · `i? · Cramér's V = 0.42 for repair across all three groups; none printed for the two AI groups alone` · `n=78 novice programmers recruited online` · `causal · r2`

Novice programmers were randomised to build an app by hand, with unrestricted AI, or with AI that let code in only after they had explained it. No reliable difference was detected between the two AI groups in the quality of the supported product (92.4% and 89.1%, p = .64, d = 0.37). When AI was then removed, 23.1% of the unrestricted group repaired a fault planted in their own app within 30 minutes, against 61.5% of the scaffolded group and 69.2% of the manual group. The task was coding, not writing, and the test followed at once.

> "yet unrestricted AI users suffered a 77% failure rate in a subsequent 30- minute AI-black out maintenance task, compared to only 39% in the scaffolded group."

### Bastani et al. 2025

Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., & Mariman, R. (2025). Generative AI without guardrails can harm learning: Evidence from high school mathematics. *Proceedings of the National Academy of Sciences, 122*(26), e2422633122. [https://doi.org/10.1073/pnas.2422633122](https://doi.org/10.1073/pnas.2422633122)

`q3 · preregistered class-randomised trial` · `i? · no standardised effect size; differences from control on a 0 to 1 score scale only` · `n=nearly 1,000 high school students in about fifty classes` · `causal · r3`

Classes in a Turkish high school were randomised to practise mathematics with a standard GPT-4 chat, with a GPT-4 tutor limited to teacher-designed hints, or with books and notes only, and then sat an exam without help. The limited tutor, not the open chat, gave the highest supported scores: 0.361 above control on a 0 to 1 scale, against 0.137 for the open chat. On the unaided exam the open chat group scored 0.054 below control, while the limited tutor group did not differ from control (-0.004). So limited AI avoided the open chat's loss on the unaided exam but was no better than no AI, and the open chat did not have the highest supported scores.

> "These results imply that GPT Base and GPT Tutor would increase performance on the assisted practice sessions by 48% and 127%, respectively, on average relative to the control arm."

## Studies bearing on this claim

<!-- synthesis:start -->
*Does limiting what the AI does, or making learners work first, leave them better able to work without it than an open chatbot does?* This table gathers the studies behind this claim and the 11 narrower claims that bear on it: **15 distinct studies** (14 causal, 1 theoretical), `q2`–`q4`, 9 of 15 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Chen X 2026](https://doi.org/10.3389/fpsyg.2026.1906199) | q2 · causal · r2 | i?; i3 | this claim; [Bounded AI support outperformed open collaboration on all four Week 8 independent no-AI ou](bounded-beats-open-week8-independent-outcomes.md) (supports) |
| [Fan & Chang 2026](https://doi.org/10.3390/bs16091671) | q3 · causal · r2 | i1 · small effect, d = 0.35 for AI drafting over AI evaluating | this claim |
| [Sankaranarayanan 2026](https://doi.org/10.48550/arxiv.2602.20206) | q3 · causal · r2 | i? | this claim |
| [Bastani et al. 2025](https://doi.org/10.1073/pnas.2422633122) | q3 · causal · r3 | i? | this claim; [Guardrails in the GPT Tutor largely eliminate the negative exam effect, though no positive](gpt-tutor-exam-effect-null.md) (supports) |
| [Wong 2026](https://doi.org/10.1007/s10648-026-10118-7) | q3 · causal · r2 | i2 · medium effect, d = 0.52 and 0.48 | [In one experiment, a regulated 'think first, ChatGPT later' group outperformed both a huma](regulated-ai-outperforms-independent-originality.md) (qualifies) |
| [Kumar et al. 2025](https://doi.org/10.1145/3706598.3714198) | q4 · causal · r3 | i? | [In one experiment, a regulated 'think first, ChatGPT later' group outperformed both a huma](regulated-ai-outperforms-independent-originality.md) (qualifies) |
| [Qin et al. 2025](https://doi.org/10.1145/3706598.3713146) | q3 · causal · r2 | i2 · medium effect, d = 0.747, for overlap with AI ideas | [In one experiment, a regulated 'think first, ChatGPT later' group outperformed both a huma](regulated-ai-outperforms-independent-originality.md) (qualifies) |
| [Janne Rotter 2026](https://doi.org/10.48550/arxiv.2605.15850) | q2 · causal · r? | i2 | [University students given RL-timed GenAI access scored higher on an unassisted post-test t](rl-timed-genai-access-beats-always-allow-posttest.md) (supports) |
| [Mahir Akgun 2025](https://doi.org/10.48550/arxiv.2504.10249) | q3 · causal · r2 | i3 | [Pretesting before accessing ChatGPT significantly improves final test performance compared](pretest-before-chatgpt-improves-final-test.md) (supports) |
| [Ates 2026](https://doi.org/10.1186/s41239-026-00614-9) | q4 · causal · r3 | i1 | [Reflective and hybrid feedback outperform direct GenAI feedback on delayed AI-free transfe](agentic-designs-delayed-ai-free-transfer.md) (supports) |
| [Azimi 2026](https://doi.org/10.48550/arxiv.2609.16784) | q2 · causal · r1 | i? | [A scaffolded AI Study Coach produced no assignment-performance or concept-inventory advant](scaffolded-coach-no-assignment-performance-advantage.md) (counts against) |
| [Mohammad Amanlou 2026](https://doi.org/10.48550/arxiv.2606.01375) | q2 · causal · r2 | i2 | [No reliable difference was detected on a statistics exam two weeks after the course betwee](delayed-final-exam-directional-nonconfirmatory.md) (counts against) |
| [Alexandre Clin Deffarges 2026](https://doi.org/10.48550/arxiv.2609.00584) | q2 · causal · r2 | i3; i? | [In an immediate post-test design, participants with an unrestricted chatbot achieved signi](unrestricted-chatbot-higher-learning-delta-than-socratic-and-adaptive.md) (counts against) |
| [Daiki Nakamura 2026](https://doi.org/10.1007/s10648-026-10224-6) | q2 · theoretical · r3 | i? | [Chatbot access during mathematics practice improved practice performance but lowered subse](chatbot-crutch-unaided-exam-penalty.md) (supports) |
| [Shuai Ma 2025](https://doi.org/10.1145/3706598.3713748) | q2 · causal · r2 | i? | [In a within-subjects study (N=24), learners using DBox achieved significantly higher corre](dbox-higher-test-correctness-than-baseline.md) (supports) |
<!-- synthesis:end -->

## Discussion

The independent trials agree with only part of this pattern. In programming and in mathematics, unrestricted AI left learners weaker without AI than structured AI did, but unrestricted use did not give better supported work. In the writing trial, students who evaluated and revised AI drafts later wrote better unaided than students who only received AI comments, so what the student has to do with the AI text may matter more than how much text the AI supplies. All three tested unaided performance immediately or in the same session.

## Related Claims

- [Across the reviewed corpus, explanation-first and solution-withholding designs, graduated hints, and test- and rubric-grounded assessment are consistently associated with more positive reported outcomes than unconstrained chat interfaces](genai-design-patterns-outcome-valence.md) — the general claim this finding bears on, with the studies behind it

- [Reviews citing one randomised trial (Bastani et al. 2025) report that unrestricted GPT-4 access in high-school mathematics raised assisted practice performance but left students worse off after withdrawal](gpt4-access-harms-learning-after-withdrawal.md) — the general claim this finding bears on, with the studies behind it

- [How genAI is used, not who uses it, predicts whether independent performance declines or improves](persistence-costs-concentrated-among-direct-solution-users.md) — the general claim this finding bears on, with the studies behind it
- [Bounded AI support outperformed open collaboration on all four Week 8 independent no-AI outcomes, though exact wild-cluster p values sat at the 0.050–0.063 boundary](bounded-beats-open-week8-independent-outcomes.md) — related
- [Open collaboration involved more prompts, greater text incorporation, less self-generated text, and deeper idea and reasoning offloading than bounded support](open-collaboration-process-intensity-profile.md) — related
- [Essay quality was highest for AI-generated drafts and lowest with no AI, negatively correlated with ownership, suggesting an ownership-quality tradeoff.](ai-draft-quality-ownership-tradeoff.md) — related
- [Adaptive spaced retrieval practice produced higher end-of-semester posttest performance than learner-directed AI study, but fixed spaced retrieval did not significantly outperform learner-directed study](adaptive-retrieval-posttest-retention-advantage.md) — related
- [Open collaboration exceeded bounded support in offloading at all four layers, with the largest differences at the idea and reasoning layers](open-collaboration-deeper-layer-offloading.md) — related
- [In open-ended writing, both single-generalist and role-specialized duo LLM assistance improved essay quality over no-AI control, with no significant difference between them](llm-writing-quality-single-and-duo-outperform-control.md) — related
- [AI-assisted task performance can rise without corresponding gains in underlying knowledge, metacognitive processing, or independent reasoning](ai-performance-learning-gains-diverge.md) — related
- [LLMs act as catalysts for collaboration by aiding idea generation, organization and peer feedback, and by democratizing access to knowledge in large-class settings](llms-catalyze-collaboration-idea-generation-peer-feedback.md) — related
- [University relearning students who solved problems with a role script (TAU) before instruction outperformed direct-instruction students in all weeks but the first](tau-role-script-outperformed-di-relearning.md) — related
- [Within the bounded condition, stronger coded reflective engagement predicted higher Week 8 independent higher-order thinking](reflective-engagement-predicts-independent-outcomes.md) — related
- [Six of the 10 writing treatments tested in four or more independent comparisons improved students' writing performance](six-of-ten-writing-treatments-effective-grades-6-12.md) — a broader claim this one bears on
- [Writing performance improved with a large effect across all feedback conditions in a digital writing tool](digital-writing-practice-improves-efl-writing-performance.md) — related
- [Guardrails in the GPT Tutor largely eliminate the negative exam effect, though no positive exam effect is observed](gpt-tutor-exam-effect-null.md) — the same open-against-limited contrast in high school mathematics, with the limited tutor no better than no AI
- [A scaffolded AI Study Coach produced no assignment-performance or concept-inventory advantage over unrestricted AI use in a master's programming course pilot](scaffolded-coach-no-assignment-performance-advantage.md) — a small pilot in which scaffolded AI gave no advantage over unrestricted AI
