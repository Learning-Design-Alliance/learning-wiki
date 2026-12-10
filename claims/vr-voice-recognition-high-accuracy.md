---
type: claim
title: "The voice recognition system in the VR module was highly accurate, with incorrect NLP interpretations affecting under 2% of scoring modifications"
description: "The voice recognition system in the VR module was highly accurate, with incorrect NLP interpretations affecting under 2% of scoring modifications"
id: vr-voice-recognition-high-accuracy
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-02
evidence_strength: moderate
newest_evidence: 2020
recheck_by: 2023
sources:
  - id: katz-d-2020
    resource: "https://doi.org/10.2196/17425"
    title: "Katz D, Shah R, Kim E, Park C, Shah A, Levine A, Burnett G. (2020). Utilization of a Voice-Based Virtual Reality Advanced Cardiac Life Support Team Leader Refresher: Prospective Observational Study. Journal of Medical Internet Research. https://doi.org/10.2196/17425"
    author: Katz D, Shah R, Kim E, Park C, Shah A, Levine A, Burnett G.
    q: 3
    i: "?"
    kind: causal
    rigour: 2
---

# The voice recognition system in the VR module was highly accurate, with incorrect NLP interpretations affecting under 2% of scoring modifications

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q3`
> **Currency** · newest study 2020 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2023**: tool and model accuracy changes quickly

## Subclaims
`q3 i?` Manual rechecking of voice-capture output showed the NLP rarely misinterpreted learner speech, so voice recognition was unlikely to have driven the lower VR technical scores. [→ Katz D 2020](#katz-d-2020)

## Evidence

### Katz D 2020

Katz D, Shah R, Kim E, Park C, Shah A, Levine A, Burnett G. (2020). Utilization of a Voice-Based Virtual Reality Advanced Cardiac Life Support Team Leader Refresher: Prospective Observational Study. Journal of Medical Internet Research. https://doi.org/10.2196/17425

`q3 · i?` · `causal · r2`

Voice capture output by the natural language processing was manually double-checked for every wrong answer to ensure incorrect scores were not due to NLP failure. The authors conclude this was "not likely contributory" to the technical score gap.

> "The overall accuracy of the voice recognition system was very good, with less than 2% of scoring modifications based on incorrect interpretations."

## Discussion


## Related Claims
- [Technical skill scores are significantly lower in a voice-based VR ACLS team leader refresher than in HFS](vr-acls-technical-scores-lower-than-hfs.md) — related
- [Log analysis showed only 42.7% of virtual patient answers were correctly allocated, with system errors dominating (75%)](vr-speech-recognition-error-analysis.md) — related
- [First-year AI simulation deployment faced operational challenges: unstable Wi-Fi disrupted sessions, background noise interfered with speech recognition, and missing dynamic nonverbal cues reduced realism](ai-sim-operational-challenges-uae.md) — related
- [Educators report ASR features can be inaccurate for learners' diverse accents, dialects, and speech patterns](asr-inaccuracy-diverse-accents.md) — related
- [Educators identify real-time translation, dialect handling, and speech recognition as potentially transformative for multilingual learners and students with disabilities, but current speech tools fail on accents and dialects](ai-multilingual-disability-speech-tool-gaps.md) — related
- [Speech detection showed preliminary success but remained challenging in noisy settings, particularly for speaker differentiation, children's voices, and diverse dialects](speech-detection-preliminary-success-noisy-settings.md) — related
- [Pre-deep-learning speech recognition was markedly less accurate on non-native speech, undermining automated oral feedback for learners, as the article reports citing prior studies](asr-accuracy-drop-non-native-learner-speech.md) — related
- [AI-based speech recognition correction of oral tests is feasible, showing a small score gap versus teacher grading](ai-sr-oral-correction-feasible.md) — related
