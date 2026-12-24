---
type: claim
title: Repeat AI scoring of the same transcripts is stable for history taking and total score but less stable for communication
description: Repeat AI scoring of the same transcripts is stable for history taking and total score but less stable for communication
id: ai-scoring-repeat-stability-communication-weaker
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-17
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: noof-abdullah-saad-shaif-2026
    resource: "https://doi.org/10.2196/103891"
    title: "Noof Abdullah Saad Shaif, Karina K H Yuen, Nathasha Luke, Gene Wai Han Chan, Celestial T Yap. (2026). AI Patient and AI Consultant Simulation for Novice History Taking and Clinical Reasoning as Structured Educational Intervention: Mixed Methods Study. JMIR Medical Education. https://doi.org/10.2196/103891"
    author: Noof Abdullah Saad Shaif, Karina K H Yuen, Nathasha Luke, Gene Wai Han Chan, Celestial T Yap
    q: 3
    i: "?"
    kind: design
    rigour: 2
---

# Repeat AI scoring of the same transcripts is stable for history taking and total score but less stable for communication

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q3 i?` Across 3 AI reruns of the same 36 transcripts, ICCs were excellent for history taking (0.980), clinical reasoning (0.927), and total score (0.978), and good for communication (0.808). [→ Noof Abdullah Saad Shaif 2026](#noof-abdullah-saad-shaif-2026)

## Evidence

### Noof Abdullah Saad Shaif 2026

Noof Abdullah Saad Shaif, Karina K H Yuen, Nathasha Luke, Gene Wai Han Chan, Celestial T Yap. (2026). AI Patient and AI Consultant Simulation for Novice History Taking and Clinical Reasoning as Structured Educational Intervention: Mixed Methods Study. JMIR Medical Education. https://doi.org/10.2196/103891

`q3 · i?` · `design · r2`

Stability analysis: each of 36 transcripts independently rescored by the AI 3 times with the same model version, evaluation prompt, and request format. The study reports agreement "excellent for history taking" and "good for communication" as quoted.

> "The agreement among them was excellent for history taking (ICC 0.980, 95% CI 0.966‐0.989), clinical reasoning (ICC 0.927, 95% CI 0.878‐0.960), and the total score (ICC 0.978, 95% CI 0.961‐0.988), and good for communication (ICC 0.808, 95% CI 0.696‐0.889; Table 5)."

## Discussion

## Related Claims

- [LLM-based essay grading is not fully reproducible: repeated ChatGPT sessions on the same submissions show only moderate consistency (Krippendorff's alpha 0.625)](llm-grading-session-variability-limited-reproducibility.md) — the general claim this finding bears on, with the studies behind it
- [Automated AI scoring shows strong agreement with independent human grading across communication, history taking, clinical reasoning, and total score](ai-consultant-scoring-strong-human-agreement.md) — related
- [The best prompt showed excellent test-retest reliability (intrarater consistency ICC = 0.89) when rerun in ChatGPT 3.5](llm-grading-excellent-intrarater-consistency.md) — related
- [Large closed-weights LLMs show high test-retest reliability when scoring clinical summary statements across repeated runs](llm-high-test-retest-reliability-summary-statement-scoring.md) — a broader claim this one bears on
- [AI grading of the exam is highly stable across five independent runs at the total-score level (ICC(A,1) = 0.967), with lower but still strong cell-level stability (ICC(A,1) = 0.836)](ai-grading-run-to-run-reliability-icc.md) — a broader claim this one bears on
