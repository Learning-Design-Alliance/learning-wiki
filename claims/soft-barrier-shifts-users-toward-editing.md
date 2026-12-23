---
type: claim
title: In an exploratory pilot, a soft barrier shifted participants from direct copying toward editing, understanding, and iterative resubmission without preventing task completion
description: In an exploratory pilot, a soft barrier shifted participants from direct copying toward editing, understanding, and iterative resubmission without preventing task completion
id: soft-barrier-shifts-users-toward-editing
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: weak
sources:
  - id: human-pilot
    title: human-pilot
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# In an exploratory pilot, a soft barrier shifted participants from direct copying toward editing, understanding, and iterative resubmission without preventing task completion

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2`
> **Currency** · no dated study recorded · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Group A (barrier) reported less direct copying and more code modification than Group B (4.00 vs. 1.00 for Task 1; 3.67 vs. 1.00 for Task 2), with higher understanding and low frustration. [→ human-pilot](#human-pilot)

## Evidence

### human-pilot

Iyiola E. Olatunji, Alberick Euraste Djire, Jacques Klein, and Tegawendé F. Bissyandé. 2026. Do Not Copy/Paste: Soft Barriers for Copying in AI-Assisted Programming. Proceedings of the 41st IEEE/ACM International Conference on Automated Software Engineering (ASE '26). https://doi.org/10.1145/3832783.3834554

`q2 · i?` · `causal · r1`

Exploratory behavioral pilot with 18 participants using GPT-5.2 in a browser-based tool with two Python tasks; Group A used an invisible-character system prompt, Group B the same model without intervention. Likert responses and clipboard/submission logs were collected; results appear in Table 4.

> "Group A reported less direct copying and more code modification than Group B (4.00 vs. 1.00 for Task 1; 3.67 vs. 1.00 for Task 2), consistent with a shift toward editing and reconstruction."

## Discussion

## Related Claims

- [Diagnostic Review revisions contained larger shares of meaning-change, organization, and content/argument work, while Control revisions remained more dependent on surface-level editing](revision-architecture-meaning-change-versus-surface.md) — the general claim this finding bears on, with the studies behind it
- [Automatically updating the flowchart and injecting generated code into editors drew participants away from explanations and toward direct code editing](auto-updates-drew-users-from-explanations.md) — related
- [Step-by-step explanations revealed one at a time, plus removed code auto-insertion and copy buttons, encouraged deeper engagement with generated explanations](step-by-step-friction-deeper-engagement.md) — related
- [Output-level Unicode soft barriers can achieve high copy-paste resistance, but effectiveness is highly model- and task-dependent](soft-barriers-cpr-model-task-dependent.md) — a broader claim this one bears on
- [Constituting AI as a critical file that returns questions instead of revisions is a design requirement for sustaining productive struggle](ai-as-critical-file-design.md) — a broader claim this one bears on
- [Pass@1 is not a sufficient success metric for soft barriers because it conflates successful barriers with model generation failures](pass1-false-narrative-soft-barriers.md) — related
- [Copying occurs on average about 12% of initial submissions nearly independent of ability, while low-ability students guess more than high-ability students](copying-12-percent-guessing-ability-dependent.md) — related
- [Novices use AI code generators in varied patterns including copying task descriptions and submitting generated code unmodified](codex-usage-patterns-novices.md) — related
- [Participants judge ChatGPT-generated code hard for novices to understand, yet expect non-proficient students to use it, suggesting reconfirmation of submissions](chatgpt-code-novice-comprehension-versus-expected-use.md) — related
- [Participants' main strategy for using ChatGPT on programming tasks is copying the assignment's textual description into the tool and then adapting the retrieved code](chatgpt-copy-paste-assignment-description-strategy.md) — related
- [Experimental-group students revised far more often (4.7 vs 1.8 iterations per assignment) and 67.3% of revisions addressed syntactic features highlighted by the automated feedback](revision-behavior-automated-feedback-engagement.md) — related
