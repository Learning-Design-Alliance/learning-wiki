---
type: claim
title: "In one experiment, a brief metacognitive reflection prompt reduced acceptance of incorrect AI advice compared with open ChatGPT support alone"
description: "In one experiment, a brief metacognitive reflection prompt reduced acceptance of incorrect AI advice compared with open ChatGPT support alone"
id: reflection-reduces-incorrect-ai-advice-acceptance
status: review
generated:
  by: claude/unspecified
  at: 2026-12-24
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-12-24
sources:
  - id: ren-s-2026
    title: Ren S 2026
    q: 3
    i: "?"
    kind: causal
    rigour: 2
  - id: tao-et-al-2026
    resource: "https://doi.org/10.48550/arxiv.2609.23936"
    title: "Tao, Y., Meyer, J., & Kizilcec, R. F. (2026). Think Before You Accept: Can Written Justification Reduce Uncritical Uptake of AI Writing Suggestions? arXiv. [https://doi.org/10.48550/arxiv.2609.23936](https://doi.org/10.48550/arxiv.2609.23936)"
    author: "Tao, Y., Meyer, J., & Kizilcec, R. F."
    q: 3
    i: "?"
    n: 129 students in a data science course
    kind: causal
    rigour: 2
  - id: buçinca-et-al-2021
    resource: "https://doi.org/10.1145/3449287"
    title: "Buçinca, Z., Malaya, M. B., & Gajos, K. Z. (2021). To Trust or to Think: Cognitive Forcing Functions Can Reduce Overreliance on AI in AI-assisted Decision-making. *Proceedings of the ACM on Human-Computer Interaction, 5*(CSCW1), 1-21. [https://doi.org/10.1145/3449287](https://doi.org/10.1145/3449287)"
    author: "Buçinca, Z., Malaya, M. B., & Gajos, K. Z."
    q: 3
    i: 1
    n: 199 online workers
    kind: causal
    rigour: 2
  - id: vejandla-et-al-2025
    resource: "https://doi.org/10.1038/s41598-025-30506-3"
    title: "Vejandla, S., Ray, A., Sikstrom, L., Ratto, M., Zaheer, J., & Maslej, M. M. (2025). Impacts of cognitive forcing and need for cognition on biased AI-assisted decision making about mental health emergencies. *Scientific Reports, 16*(1), 818. [https://doi.org/10.1038/s41598-025-30506-3](https://doi.org/10.1038/s41598-025-30506-3)"
    author: "Vejandla, S., Ray, A., Sikstrom, L., Ratto, M., Zaheer, J., & Maslej, M. M."
    q: 3
    i: "?"
    n: 373 online workers (Experiment 2)
    kind: causal
    rigour: 2
---

# In one experiment, a brief metacognitive reflection prompt reduced acceptance of incorrect AI advice compared with open ChatGPT support alone

> **Claim** · [All claims](index.md)
> **Evidence** · 4 studies · 4 causal `r2` · `q3` · `i1` small
> **Currency** · newest study 2026 · checked against its sources 2026-12-24 (automated, 4 of 4 entries) · not reviewed by a person

## Subclaims
`q3 i?` Acceptance of incorrect ChatGPT recommendations was 62.4% under open support versus 39.7% under reflection, with reflection substantially reducing the odds of accepting incorrect advice (OR = 0.40). [→ Ren S 2026](#ren-s-2026)
`q3 i?` Requiring students to justify each decision in writing lowered acceptance of flawed AI writing suggestions without lowering acceptance of sound ones. [→ Tao et al. 2026](#tao-et-al-2026)
`q3 i1` Making adults decide first, ask for or wait for AI advice reduced their following of wrong advice on one part of a decision, but not on the overall decision. [→ Buçinca et al. 2021](#bucinca-et-al-2021)
`q3 i?` Delaying AI advice, asking for a first decision or showing advice only on request made no reliable difference to racial bias in adults' decisions under biased AI advice. [→ Vejandla et al. 2025](#vejandla-et-al-2025)

## Evidence

### Ren S 2026

Ren S (2026) College students’ metacognitive awareness of generative-AI reliance: an experimental study of decision confidence and attribution bias. Front. Psychol. 17:1926110. https://doi.org/10.3389/fpsyg.2026.1926110

`q3 · i?` · `causal · r2`

Trial-level logistic mixed-effects model with participant and task random intercepts compared the two AI-assisted conditions (114 participants each). "β =− 0.92" with "odds ratio = 0.40, 95% CI [0.28, 0.56]" for the reflection contrast; descriptively 62.4% vs. 39.7% incorrect-advice acceptance.

> "A logistic mixed-eﬀectsmodelconﬁrmedthisdiﬀerence (β =− 0.92, SE = 0.18, z =− 5.11, p < 0.001, odds ratio = 0.40, 95% CI [0.28, 0.56]), indicating that reﬂection substantially reduced the odds of accepting incorrect AI advice."

### Tao et al. 2026

Tao, Y., Meyer, J., & Kizilcec, R. F. (2026). Think Before You Accept: Can Written Justification Reduce Uncritical Uptake of AI Writing Suggestions? arXiv. [https://doi.org/10.48550/arxiv.2609.23936](https://doi.org/10.48550/arxiv.2609.23936)

`q3 · randomised experiment (preprint)` · `i? · odds ratio 0.269 for accepting flawed suggestions, no standardised effect size reported` · `n=129 students in a data science course` · `causal · r2`

Students in a US data science course received eight AI suggestions on a proposal they had written, half of them deliberately flawed. Those randomised to write a justification for each decision accepted 41% of the flawed suggestions, against 65% for those who only accepted or rejected each one. Acceptance of sound suggestions did not fall (86% and 81%). The intervention was a required written justification of each decision, and the outcome was uptake of writing suggestions, not answers to a decision task.

> "The average acceptance rate of flawed suggestions decreased from 65% to 41% with required decision justification, with no corresponding reduction in the average acceptance of sound suggestions (81% vs. 86%)."

### Buçinca et al. 2021

Buçinca, Z., Malaya, M. B., & Gajos, K. Z. (2021). To Trust or to Think: Cognitive Forcing Functions Can Reduce Overreliance on AI in AI-assisted Decision-making. *Proceedings of the ACM on Human-Computer Interaction, 5*(CSCW1), 1-21. [https://doi.org/10.1145/3449287](https://doi.org/10.1145/3449287)

`q3 · randomised experiment` · `i1 · small effect, d = 0.36` · `n=199 online workers` · `causal · r2`

Online workers replaced the ingredient highest in carbohydrates in pictured meals with a low-carbohydrate one of similar flavour, helped by a simulated AI that was sometimes wrong. Three designs held back the AI's suggestion: showing it only on request, after a first decision, or after a 30-second wait. When the AI was wrong about the main carbohydrate source, people in these designs followed it 48% of the time, against 64% when the suggestion and an explanation were simply shown (d = .36, p = .003). For the overall decision, following the wrong AI did not differ (26% and 30%). These designs delay or gate the advice. None asks for reflection.

> "cognitive forcing significantly reduced overreliance compared to the simple explainable AI approaches"

### Vejandla et al. 2025

Vejandla, S., Ray, A., Sikstrom, L., Ratto, M., Zaheer, J., & Maslej, M. M. (2025). Impacts of cognitive forcing and need for cognition on biased AI-assisted decision making about mental health emergencies. *Scientific Reports, 16*(1), 818. [https://doi.org/10.1038/s41598-025-30506-3](https://doi.org/10.1038/s41598-025-30506-3)

`q3 · randomised experiment` · `i? · odds ratios 0.886 to 1.091, no standardised effect size reported` · `n=373 online workers (Experiment 2)` · `causal · r2`

In the second experiment, online workers decided whether to send police or medical help in eight mental health emergencies, with AI advice that was biased against Black people. They saw the advice at once, after a 30-second delay, after making a first decision, or only on request. No reliable difference in racial bias was detected for any of the three interventions; the condition by race odds ratios ran from 0.886 to 1.091, all non-significant. The interventions slowed or gated the advice, and the outcome was biased decisions, not acceptance of single wrong answers.

> "However, none of the conditions by race interactions were statistically significant (see Table 5)."

## Studies bearing on this claim

<!-- synthesis:start -->
*Does making learners stop, reflect or give their own reasons keep them from accepting wrong AI advice?* This table gathers the studies behind this claim and the 2 narrower claims that bear on it: **5 distinct studies** (4 causal, 1 theoretical), `q1`–`q3`, 1 of 5 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Ren S 2026](https://doi.org/10.3389/fpsyg.2026.1926110) | q3 · causal · r2 | i? | this claim |
| [Tao et al. 2026](https://doi.org/10.48550/arxiv.2609.23936) | q3 · causal · r2 | i? | this claim |
| [Buçinca et al. 2021](https://doi.org/10.1145/3449287) | q3 · causal · r2 | i1 · small effect, d = 0.36; i2 | this claim; [Cognitive forcing interventions benefited participants high in Need for Cognition more tha](nfc-moderates-cognitive-forcing-effectiveness.md) (qualifies) |
| [Vejandla et al. 2025](https://doi.org/10.1038/s41598-025-30506-3) | q3 · causal · r2 | i? | this claim |
| [Sander de Jong 2026](https://doi.org/10.48550/arxiv.2609.27726) | q1 · theoretical · r2 | i? | [Reflective strategies such as cognitive forcing, pre-commitment, and uncertainty communica](reflective-strategies-short-term-only-evidence.md) (qualifies) |
<!-- synthesis:end -->

## Discussion

Problems in the article itself, found on checking this page against it: Printed statistics do not fit together. (1) Table 3's behavioural reliance (0.59 open, 0.47 reflection, defined as the share of all AI trials where the final answer matched ChatGPT) cannot hold with 62.4% acceptance of incorrect advice and 72.4% final accuracy when ChatGPT was right on 66.3% of trials: that accuracy needs about 90% agreement with correct advice, so reliance near 0.8. (2) Signed discrepancies are differences of z-scores standardised across the two AI groups, so equal-sized groups must average to zero, but the printed means are -0.22 and -0.02.

Independent studies show that the kind of intervention matters. Requiring a written reason for each decision lowered acceptance of flawed AI writing suggestions among students, which is the closest match to a reflection prompt. Designs that only delay or gate the advice gave a partial reduction in one online experiment and no reduction in biased decisions in another. None of the three repeats the brief reflection prompt studied here, so its effect still rests on one study.

## Related Claims

- [Expert annotation found nearly 20% of AI interactions contained a definitively incorrect statement, yet 86% of students accepted the AI explanation](ai-peer-interaction-quality-annotations.md) — the general claim this finding bears on, with the studies behind it

- [Evidence suggests over-reliance on generative AI may negatively affect students' self-regulated learning behaviors, potentially harming retention and transfer to novel contexts](genai-overreliance-harms-self-regulated-learning.md) — the general claim this finding bears on, with the studies behind it
- [Better awareness calibration co-occurs with lower incorrect-advice acceptance and lower attribution bias, interpreted associationally only](calibration-negatively-associated-overreliance.md) — related
- [Open ChatGPT support produces stronger self-serving attribution bias than ChatGPT support with reflection](chatgpt-support-attribution-bias.md) — related
- [Open ChatGPT support increases college students' final decision confidence relative to independent decision-making, and reflection attenuates the boost](chatgpt-support-increases-final-confidence.md) — related
- [ChatGPT recommendation accuracy was comparable between the open-support and reflection conditions, ruling out unequal exposure to erroneous advice](comparable-chatgpt-recommendation-accuracy.md) — related
- [Reflection improves correspondence between perceived and behavioral reliance on ChatGPT](reflection-improves-awareness-calibration.md) — related
- [Reflection produced selective rather than blanket rejection of AI: alignment with correct advice stayed high while alignment with incorrect advice dropped](reflection-selective-not-blanket-ai-rejection.md) — related
- [Students frequently accepted misleading AI recommendations (overreliance) while rarely rejecting correct ones (underreliance)](overreliance-frequent-underreliance-rare.md) — related
- [Explaining one's own potentially incorrect ideas can reduce learning, while explaining known-correct content supports it](explaining-own-incorrect-ideas-reduces-learning.md) — related
- [Warning labels alone did not improve performance or reduce reliance on GenAI advice, and students sometimes adopted incorrect AI answers](genai-warning-labels-insufficient-reliance.md) — related
- [Trust and reliance can diverge, and self-reported reliance measures cannot classify calibration without output-quality ground truth](trust-reliance-divergence-measures-not-calibrated.md) — related
- [Physicians need awareness that AI tools can negatively influence their cognitive processes, including over-reliance on AI-generated advice](ai-tools-negative-cognitive-influence-physicians.md) — related
- [A brief AI literacy intervention did not significantly reduce high school students' over-reliance on incorrect ChatGPT recommendations](brief-ai-literacy-intervention-no-over-reliance-reduction.md) — related
- [High school students show widespread over-reliance on ChatGPT recommendations, adopting incorrect advice in 52.1% of trials](widespread-over-reliance-chatgpt-math-puzzles.md) — related
- [A brief hands-on training activity with a small transformer significantly increased CS1 students' attributions of incorrect model output to training data, from 13% to 38%](hands-on-training-shifts-explanations-to-data-centered-reasoning.md) — related
- [A class-specific confidence prompt reduces LLM confidence in incorrect bias judgments but also lowers confidence in correct ones, without changing accuracy](class-specific-confidence-prompt-reduces-incorrect-confidence.md) — related
- [Disaggregating decisions in the interface alone did not reduce wholesale acceptance; requiring an articulation of reasoning was the effective ingredient](disaggregation-alone-does-not-improve-critical-uptake.md) — related
- [Requiring written justification reduces acceptance of flawed AI writing suggestions (65% to 41%) without reducing acceptance of sound suggestions (81% vs. 86%)](written-justification-reduces-flawed-suggestion-acceptance.md) — related
- [Non-clinical adults, like children, are generally open to communicated knowledge and use cues to decide whom to trust](adults-open-communicated-knowledge-cues.md) — related
- [Participants who trusted and preferred the AI interface more made fewer correct decisions when the AI was wrong, which the authors read as a trade-off between acceptability and effectiveness](acceptability-effectiveness-tradeoff-cognitive-forcing.md) — related
- [When AI suggestions were wrong, cognitive forcing functions significantly reduced overreliance compared with simple explainable AI in identifying the main carbohydrate source, but not reliably in the overall decision](cognitive-forcing-reduces-overreliance-on-ai.md) — related
- [AI-literacy training does not fully protect physicians from automation bias when given erroneous AI suggestions](automation-bias-persists-despite-ai-literacy-training.md) — related
- [Independent-first participants were less likely to completely reproduce a misleading AI recommendation in their final plan and rationale](less-complete-reproduction-misleading-advice.md) — related
- [Cognitive forcing functions did not improve overall human+AI team performance compared to simple explainable AI across all task instances](cognitive-forcing-no-overall-performance-gain.md) — the same forcing designs did not raise overall decision performance
