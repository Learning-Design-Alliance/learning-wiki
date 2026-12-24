---
type: claim
title: "In an RCT reviewed here, adding AI-generated feedback to a GenAI virtual patient improved medical students' clinical decision-making relative to simulation alone"
description: "In an RCT reviewed here, adding AI-generated feedback to a GenAI virtual patient improved medical students' clinical decision-making relative to simulation alone"
id: ai-feedback-improves-clinical-decision-making-rct
aliases: [llm-feedback-improves-cdm-history-taking]
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-31
evidence_strength: weak
newest_evidence: 2026
source_checked: 2026-12-05
sources:
  - id: jiang-juming-2026
    resource: "https://doi.org/10.2196/82756"
    title: "Jiang Juming, Ye Megan Zichen, Kwok Tyrone Tai-On, Wong Janet Yuen Ha. (2026). GenAI-Supported Virtual Patients in Health Care Education: Systematic Review. Journal of Medical Internet Research. https://doi.org/10.2196/82756"
    author: Jiang Juming, Ye Megan Zichen, Kwok Tyrone Tai-On, Wong Janet Yuen Ha
    q: 2
    i: "?"
    kind: review
    rigour: 3
  - id: brügge-emilia-2024
    resource: "https://doi.org/10.1186/s12909-024-06399-7"
    title: "Brügge Emilia, Ricchizzi Sarah, Arenbeck Malin, Keller Marius Niklas, Schur Lina, Stummer Walter, Holling Markus, Lu Max Hao, Darici Dogus. (2024). Large language models improve clinical decision making of medical students through patient simulation and structured feedback: a randomized controlled trial. BMC Medical Education. https://doi.org/10.1186/s12909-024-06399-7"
    author: Brügge Emilia, Ricchizzi Sarah, Arenbeck Malin, Keller Marius Niklas, Schur Lina, Stummer Walter, Holling Markus, Lu Max Hao, Darici Dogus
    q: 2
    i: 3
    kind: causal
    rigour: 2
---

# In an RCT reviewed here, adding AI-generated feedback to a GenAI virtual patient improved medical students' clinical decision-making relative to simulation alone

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 1 causal `r2`, 1 review `r3` · `q2` · `i3` large
> **Currency** · newest study 2026 · checked against its sources 2026-12-05 (automated, 2 of 2 entries) · not reviewed by a person

## Subclaims

`q2 i?` The feedback group (AI simulation plus AI feedback) scored significantly higher overall than the conversation-only control group, particularly in creating context and gathering information. [→ Jiang Juming 2026](#jiang-juming-2026)

`q2 i3` After four AI-simulated patient scenarios, medical students who received ChatGPT-generated feedback outperformed the control group on CRI-HTI clinical decision-making scores. [→ Brügge Emilia 2024](#brugge-emilia-2024)

## Evidence

### Jiang Juming 2026

Jiang Juming, Ye Megan Zichen, Kwok Tyrone Tai-On, Wong Janet Yuen Ha. (2026). GenAI-Supported Virtual Patients in Health Care Education: Systematic Review. Journal of Medical Internet Research. https://doi.org/10.2196/82756

`q2 · i?` · `review · r3`

RCT reported in the review's Table 3 (control n=11, feedback n=10, 4 sessions of 6 minutes) comparing AI simulation only with AI simulation plus AI feedback; the review reports the feedback group "scored significantly higher overall". No effect size is printed.

> "By the end, the feedback group scored significantly higher overall, particularly in creating context and gathering information during clinical decision-making."

### Brügge Emilia 2024

Brügge Emilia, Ricchizzi Sarah, Arenbeck Malin, Keller Marius Niklas, Schur Lina, Stummer Walter, Holling Markus, Lu Max Hao, Darici Dogus. (2024). Large language models improve clinical decision making of medical students through patient simulation and structured feedback: a randomized controlled trial. BMC Medical Education. https://doi.org/10.1186/s12909-024-06399-7

`q2 · i3` · `causal · r2`

Double-blind randomized controlled trial in which 21 medical students completed four ChatGPT-simulated history-taking scenarios; the feedback group "outperformed the control group" on the CRI-HTI, F(1,20) = 4.436, p = .049, partial η2 = 0.198.

> "After four scenarios, participants in the feedback group (M = 3.604 ± 0.130; 95% CI: 3.331, 3.878) outperformed the control group (M = 3.017 ± 0.118; 95% CI: 2.770, 3.264), in CDM, F(1,20) = 4.436, p = .049, with a strong effect size, partial η2 = 0.198."

## Studies bearing on this claim

<!-- synthesis:start -->
*Does feedback after a simulated conversation add to what the conversation alone teaches?* This table gathers the studies behind this claim and the 5 narrower claims that bear on it: **7 distinct studies** (5 causal, 2 review), `q2`–`q3`, 3 of 7 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Jiang Juming 2026](https://doi.org/10.2196/82756) | q2 · review · r3 | i? | this claim |
| [Brügge Emilia 2024](https://doi.org/10.1186/s12909-024-06399-7) | q2 · causal · r2 | i3 | this claim |
| [Alexander Borg 2026](https://doi.org/10.2196/90368) | q2 · causal · r2 | i2 | [Medical students given AI-generated feedback after social robotic virtual patient interact](ai-feedback-sari-improves-total-osce.md) (supports) |
| [Qureshi Ayesha Aleem 2020](https://doi.org/10.1186/s12909-019-1914-2) | q2 · causal · r2 | i3 | [Verbal feedback from trained simulated patients significantly improves the OSCE communicat](sp-feedback-improves-clerkship-communication-skills.md) (supports) |
| [Anqi Li 2026](https://doi.org/10.48550/arxiv.2602.21638) | q3 · causal · r1 | i? | [AI-generated feedback significantly improves counselors' responses to client resistance in](ai-feedback-improves-counselor-responses-experiment.md) (supports) |
| [Gilbert Valentin 2026](https://doi.org/10.1186/s12909-026-08804-9) | q3 · review · r3 | i? | [Feedback in AI-VP training shows a differential corrective effect for learners with low ba](adaptive-feedback-low-baseline-empathy.md) (qualifies) |
| [Phillips Anna C. 2017](https://doi.org/10.1186/s12909-017-0973-5) | q2 · causal · r1 | i? | [Optional video feedback added no apparent benefit to satisfaction, confidence, preparednes](optional-video-feedback-no-added-benefit.md) (counts against) |
<!-- synthesis:end -->

## Discussion



## Learner Variables

- [Problem Solving](../learner-variables/problem-solving.md) — outcome: instruction changes it

## Related Claims

- [Clearest LLM-teaching signals appear in settings with clearly defined tasks, immediate feedback, and repeated practice, such as simulated patients and structured feedback](llm-teaching-benefits-task-defined-feedback-settings.md) — a broader claim this one bears on
- [In one randomised trial, multi-agent AI standardized patient training gave higher final OSCE-aligned examination scores than a structured non-LLM control condition](ma-scaffolding-improves-osce-exam-score.md) — related
- [Controlled GenAI virtual-patient and communication studies reported short-term skill gains, but positive findings were not universal](genai-virtual-patient-short-term-gains-mixed.md) — a broader claim this one bears on
- [AI-generated virtual patients in HPE are used mainly for teaching and learning communication skills, diagnostic reasoning and management reasoning, with assessment a minority use case](ai-virtual-patients-hpe-use-case-range.md) — related
- [Adding simulation to online patient-safety training improved nursing students' patient safety competency, but adding classroom teaching to clinical simulation did not further improve teamwork attitudes](blended-simulation-versus-simulation-alone-mixed.md) — related
- [Performance feedback supported skill accuracy and was equally effective when provided by an educator as by automated means in a virtual simulation](feedback-educator-versus-automated-equally-effective.md) — related
- [In an RCT reviewed by this study, an LLM-based digital patient improved ophthalmology medical history-taking skills relative to control](llm-digital-patient-improves-history-taking-rct.md) — related
- [Near-peer feedback improved clinical note scores compared to no feedback in one included study](near-peer-feedback-improves-clinical-note-scores.md) — related
- [Software-based platforms generally improve examination scores, diagnostic accuracy, and decision-making performance](software-platforms-improve-knowledge-and-decision-making.md) — a broader claim this one bears on
- [Immediate feedback combined with reflection improved diagnostic accuracy on training cases versus outpatient clinic attendance or lecture](immediate-feedback-reflection-diagnostic-accuracy-training-cases.md) — related
- [AI-SP training was associated with higher simulated clinical interview scores in information collection, communication, and diagnostic reasoning, but not empathy](ai-sp-interview-performance-empathy-null.md) — related
- [LLM-generated feedback improved the creating context and securing information subdomains of clinical decision making, but not focusing questions](feedback-improves-creating-context-securing-information-not-focusing.md) — related
- [Medical students given AI-generated feedback after social robotic virtual patient interactions scored higher on an OSCE than students without it, in one nonrandomized study (Cohen d=0.74)](ai-feedback-sari-improves-total-osce.md) — related
- [eCREST improved final-year medical students' ability to gather essential information from patients compared with teaching as usual](ecrest-improved-essential-information-gathering.md) — related
- [Interactive e-case questions target three foci: symptom patterns, clinical reasoning, and clinical decision making](e-case-questions-three-foci.md) — related
- [Optional video feedback added no apparent benefit to satisfaction, confidence, preparedness or OSCE scores, with the video-feedback group achieving the lowest OSCE scores](optional-video-feedback-no-added-benefit.md) — related
- [Confirmative feedback alone may not be sufficient for improving students' clinical reasoning skills](confirmative-feedback-insufficient-for-clinical-reasoning.md) — reports the opposite
- [Adding elaborate spoken feedback to ARS questions in lectures does not significantly improve final exam performance compared with ARS questions without feedback](elaborate-feedback-ars-no-exam-gain.md) — reports the opposite
- [AI diagnostic tool outperformed physicians without improving their clinical reasoning](ai-diagnostic-tool-outperformed-physicians-no-reasoning-gain.md) — related
- [Virtual patient tools improve case-specific clinical reasoning domains (data gathering, ideas about diagnoses, patient management) more consistently than general reasoning domains](vp-case-specific-domains-improve-more-consistently.md) — related
- [ChatGPT produced a significantly larger amount of feedback than teachers, distributed relatively equally across content, organisation, and language](chatgpt-larger-more-balanced-feedback-than-teachers.md) — related
