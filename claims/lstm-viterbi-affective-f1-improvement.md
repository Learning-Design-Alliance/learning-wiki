---
type: claim
title: "Temporal CNN-LSTM with HMM-Viterbi decoding plus EAR/MAR/PERCLOS features raises five-state affect classification Macro F1-Score to 91.2% from 71.4% for single-frame emotion recognition and cuts false alarms from 14.2 to 3.8 per hour"
description: "Temporal CNN-LSTM with HMM-Viterbi decoding plus EAR/MAR/PERCLOS features raises five-state affect classification Macro F1-Score to 91.2% from 71.4% for single-frame emotion recognition and cuts false alarms from 14.2..."
id: lstm-viterbi-affective-f1-improvement
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: vemula-2026
    resource: "https://doi.org/10.22214/ijraset.2026.86367"
    title: "Vemula, S., & Kummar S, P. (2026). Adaptive User Interface Design Using Eye-Tracking and Emotion Recognition for Personalized E-Learning Systems. International Journal for Research in Applied Science & Engineering Technology (IJRASET). https://doi.org/10.22214/ijraset.2026.86367"
    author: "Vemula, S., & Kummar S, P."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Temporal CNN-LSTM with HMM-Viterbi decoding plus EAR/MAR/PERCLOS features raises five-state affect classification Macro F1-Score to 91.2% from 71.4% for single-frame emotion recognition and cuts false alarms from 14.2 to 3.8 per hour

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Combining a 10s temporal LSTM, a 5-state HMM Viterbi decoder and EAR/MAR/PERCLOS ocular features improves Macro F1-Score to 91.2% (from 71.4% for single-frame FaceExpressionNet) and lowers false alarms to 3.8 per hour from 14.2 per hour, with 94.2% temporal state consistency. [→ Vemula 2026](#vemula-2026)

## Evidence

### Vemula 2026

Vemula, S., & Kummar S, P. (2026). Adaptive User Interface Design Using Eye-Tracking and Emotion Recognition for Personalized E-Learning Systems. International Journal for Research in Applied Science & Engineering Technology (IJRASET). https://doi.org/10.22214/ijraset.2026.86367

`q2 · i?` · `design · r2`

Temporal affective classification analysis over a 1800-frame test set, reported in Section V.B (Table III). The article prints precision, recall, Macro F1, false alarms per hour and main-thread jank for four inference architectures, with the full LSTM+Viterbi configuration at "91.2%" F1 and "3.8 / hr" false alarms.

> "Using both a 10s long LSTMs and 5x5 HMM Viterbi algorithm for state transitions along with EAR/MAR/PERCLOS data improves Macro F1-Score to 91.2% (from 71.4% for single frame FaceExpressionNet), maintains temporal state consistency of 94.2%"

## Discussion
Problems in the article itself, found on checking this page against it: Table III's false alarms per hour (3.8 to 14.2) are said to come from an 1,800-frame, 3-minute test set, in which 3.8 per hour is about 0.2 of an event, so these rates cannot have been measured on that set; no variances or tests are printed anywhere.

## Related Claims
- [LSTM with HMM session-state features transfers to a different course, significantly outperforming SVM for a majority of configurations](lstm-hmm-features-generalize-across-courses.md) — related
- [A CNN-LSTM deep learning network classifies suturing versus dissection actions from robotic cardiac surgery simulation video with 93% test accuracy](dl-action-recognition-93-percent-robotic-cardiac-wetlab.md) — related
- [A hybrid CNN-GRU deep learning model outperforms traditional machine learning and standalone deep models in predicting quiz performance from fNIRS signals](cnn-gru-outperforms-baselines-fnirs-performance-prediction.md) — related
