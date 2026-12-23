---
type: claim
title: GenAI support showed no significant differences from search-engine support in lexical diversity, sentence complexity, or sentence length
description: GenAI support showed no significant differences from search-engine support in lexical diversity, sentence complexity, or sentence length
id: genai-lexical-diversity-complexity-no-difference
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: weak
newest_evidence: 2026
sources:
  - id: fangzhou-jin-2026
    resource: "https://doi.org/10.1007/s11145-026-10930-1"
    title: "Fangzhou Jin, Zicong Song, Rui Ren, Chin-Hsi Lin. (2026). Reducing stress, but limiting novelty and diversity: exploring generative AI's roles in writing. Reading and Writing. https://doi.org/10.1007/s11145-026-10930-1"
    author: Fangzhou Jin, Zicong Song, Rui Ren, Chin-Hsi Lin
    q: 2
    i: "?"
    kind: causal
    rigour: 2
  - id: fangzhou-jin-2026-2
    resource: "https://doi.org/10.1007/s11145-026-10930-1"
    title: "Fangzhou Jin, Zicong Song, Rui Ren, Chin-Hsi Lin. (2026). Reducing stress, but limiting novelty and diversity: exploring generative AI's roles in writing. Reading and Writing. https://doi.org/10.1007/s11145-026-10930-1"
    author: Fangzhou Jin, Zicong Song, Rui Ren, Chin-Hsi Lin
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# GenAI support showed no significant differences from search-engine support in lexical diversity, sentence complexity, or sentence length

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person
> **Design limits** · Fangzhou Jin 2026: the intervention came bundled with another change; groups were assigned but students were analysed as independent · Fangzhou Jin 2026 (2): the intervention came bundled with another change; groups were assigned but students were analysed as independent (read from the study by two models, 2026-12-23)

## Subclaims
`q2 i?` Length-adjusted lexical-diversity indices (MATTR-50, MTLD, HD-D) did not differ significantly between groups at post-test. [→ Fangzhou Jin 2026](#fangzhou-jin-2026)
`q2 i?` The post-test sentence-complexity ratio difference was non-significant (p = 0.56), and sentence length did not differ significantly (p = 0.09). [→ Fangzhou Jin 2026 (2)](#fangzhou-jin-2026-2)

## Evidence

### Fangzhou Jin 2026

Fangzhou Jin, Zicong Song, Rui Ren, Chin-Hsi Lin. (2026). Reducing stress, but limiting novelty and diversity: exploring generative AI's roles in writing. Reading and Writing. https://doi.org/10.1007/s11145-026-10930-1

`q2 · i?` · `causal · r2`

Automated textual analysis of pre- and post-test essays using Jieba Chinese segmentation, computing raw TTR, MATTR-50, MTLD and HD-D: "the length-adjusted indices did not show evidence of reduced lexical diversity"; raw TTR was interpreted cautiously for length sensitivity.

> "More importantly, the length-adjusted indices did not show evidence of reduced lexical diversity: MATTR-50, MTLD, and HD-D were stable across testing occasions and did not differ significantly between groups."

### Fangzhou Jin 2026 (2)

Fangzhou Jin, Zicong Song, Rui Ren, Chin-Hsi Lin. (2026). Reducing stress, but limiting novelty and diversity: exploring generative AI's roles in writing. Reading and Writing. https://doi.org/10.1007/s11145-026-10930-1

`q2 · i?` · `causal · r2`

Clause-per-sentence ratio (C/S) computed with punctuation-based rules: the GenAI group's ratio "decreased from 3.62 to 3.09" and the search-engine group's from 3.60 to 3.17, with "the post-test inter-group difference was non-significant (p = 0.56)". Equivalence was not tested.

> "For sentence complexity, the GenAI-supported group's sentence-complexity ratio decreased from 3.62 to 3.09, whereas the comparison group's ratio decreased from 3.60 to 3.17. However, the post-test inter-group difference was non-significant (p = 0.56)."

## Discussion
Problems in the article itself, found on checking this page against it: Some printed statistics cannot be right: sentence length is given p = 0.09 with d = -0.09 (means 30.47 and 32.00, SDs 15.77 and 19.54), which implies p of about 0.7; and the single-predictor PLS-SEM path from GenAI use to HRV (0.511) should equal their correlation, printed as 0.41. The novelty-gain path (-0.742) also sits beside a zero-order correlation of -0.07, so it appears only after adjusting for the other gains.

## Learner Variables
- [Syntax](../learner-variables/syntax.md) — outcome: measured as an outcome of the instruction studied

## Related Claims
- [Eighth graders writing with GenAI support scored higher than search-engine peers on focus, structure, content and language](genai-higher-expository-writing-dimensions.md) — related
- [The Maas index changed differentially in the direction indicating lower lexical diversity in the chatbot group, diverging from the MTLD and HD-D results](maas-index-lower-lexical-diversity-divergence.md) — related
- [Supplementary practice with a speech-based chatbot was associated with significantly greater pretest-to-posttest gains in lexical complexity (MTLD, HD-D, and lexical density) than classroom instruction alone in beginner Arabic L2 learners](chatbot-supplementary-practice-lexical-complexity-gains.md) — related
- [In a flipped EFL course, ASR-assisted pre-class oral practice led the experimental group to significantly outscore the control group on all three lexical diversity metrics (G-index, vocd-D, MTLD) at post-intervention](asr-flipped-lexical-diversity-between-groups.md) — related
- [Within-subjects, the ASR experimental group improved significantly on all three lexical diversity metrics over the semester, while the control group improved significantly only on G-index](asr-flipped-lexical-diversity-within-subjects.md) — related
- [Gains in Catalan lexical diversity were driven by greater language productivity: when TNW was controlled, the experimental group's rate of lexical diversity decreased](catalan-ndw-length-controlled-gains-productivity-driven.md) — related
- [GenAI users showed higher RMSSD during writing, indicating lower stress-related physiological arousal than search-engine users](genai-lower-stress-arousal-rmssd.md) — related
- [GPT-assisted writing shows higher lexical diversity, richness, and noun/non-stopword ratios, while independently authored writing shows higher adverb ratio and sentence-length variability](stylometric-feature-differences-gpt-vs-human.md) — related
- [LLM interfaces elicit learning inputs with significantly higher word count and lexical diversity (CTTR) than search interfaces](llm-richer-input-word-count-cttr.md) — related
