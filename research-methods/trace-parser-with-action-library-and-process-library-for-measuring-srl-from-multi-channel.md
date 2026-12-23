---
type: research-method
id: trace-parser-with-action-library-and-process-library-for-measuring-srl-from-multi-channel
title: Trace parser with action library and process library for measuring SRL from multi-channel data
description: A trace-based measurement protocol that converts raw multi-channel trace data into SRL processes.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-19
---

# Trace parser with action library and process library for measuring SRL from multi-channel data

> **Research Method** · [All research methods](index.md)
> **Evidence** · 10 claims (8 for, 1 mixed, 1 against) · 3 studies (2 design, 1 associational), `q2`–`q3` · 0 of 3 report an effect size · 10 claims rest on one study

## Description
A trace-based measurement protocol that converts raw multi-channel trace data into SRL processes. Its trace parser has two components: "the action library and the process library" — the action library labels raw log data with 12 learning actions, and the process library detects SRL processes from action sequences. The study examined "the eight groups of SRL processes: four groups of metacognitive and four groups of cognitive processes, including Orientation, Planning, Monitoring, Evaluation, First-reading, Re-reading, Elaborating and Organising", grounded in Bannert's (2007) theoretical framework and validated through theory-driven and data-driven perspectives.

## Accounts
<!-- How each source describes or uses the method -->
- **Trace parser with action library and process library for measuring SRL from multi-channel data**: A trace-based measurement protocol that converts raw multi-channel trace data into SRL processes. Its trace parser has two components: "the action library and the process library" — the action library labels raw log data with 12 learning actions, and the process library detects SRL processes from action sequences. The study examined "the eight groups of SRL processes: four groups of metacognitive and four groups of cognitive processes, including Orientation, Planning, Monitoring, Evaluation, First-reading, Re-reading, Elaborating and Organising", grounded in Bannert's (2007) theoretical framework and validated through theory-driven and data-driven perspectives. (Yizhou Fan et al. (2022))
- **FOMM plus Expectation-Maximization clustering of SRL process sequences for detecting SRL strategies**: This methodological approach detects SRL strategies from trace data by first mapping raw logs to learning actions and then to theorised SRL processes via a process library, then applying sequence modelling. As the authors state, "we applied a First-Order Markov Model (FOMM), generated with the pMineR R package, to group these sequences at the student–session level". Transition matrices from the FOMM feed an Expectation-Maximization algorithm that clusters student-sessions into strategy groups, each represented as a process-model graph. The authors present it as a promising approach for consistently identifying SRL strategies in secondary schools, extending prior higher-education work. (Gloria Fernández-Nieto et al. (2026))
- **COPES-grounded trace-mapping framework for operationalizing SRL from event logs**: The article operationalizes self-regulated learning through the COPES model, which conceptualizes SRL as recursive interactions among Conditions, Operations, Products, Evaluations and Standards. A documented process library of operational rules translates low-level event data (page navigation, annotation use, timer checks, rubric views, essay-editor actions) into COPES-grounded process categories such as Standards, Searching, Surveying Task Requirement, Monitoring for Time Constraints, Monitoring for Text Annotations, Surveying Available Resources and Writing-related Operations. The article uses this mapping as the basis for temporal profiling and stresses that trace data are not self-explanatory and require principled operationalization, validation and interpretation. (Onur Ramazan et al. (2026))

### Claims
- [Eye-tracking data enables detection of more frequent Monitoring and Evaluation processes that navigational and peripheral channels miss](../claims/eye-tracking-detects-monitoring-evaluation.md) [+M]
- [Adding peripheral data raises specific transition probabilities in the SRL process map, e.g., Elaboration-to-Monitoring from 24% to 44%](../claims/transition-probabilities-increase-with-channels.md) [+W]
- [Most refinements from adding peripheral data convert First-reading or Re-reading into Organisation, and eye-tracking then corrects many back to First-reading](../claims/refined-processes-reading-to-organisation.md) [+W]
- [A theory-driven trace-based SRL measurement achieved a match rate of 38.97% with think aloud data when evaluated against think aloud as reference point](../claims/theory-driven-srl-trace-measurement-low-match-rate.md) [+W]
- [Adding peripheral data to navigational logs sharply changes the detected distribution of SRL processes, revealing many more Organisation and far fewer First-reading processes](../claims/peripheral-data-changes-srl-process-distribution.md) [+W]
- [The largest source of mismatch between trace-based and think aloud SRL processes was confusion between elaboration/organisation and first-reading processes](../claims/mismatch-elaboration-first-reading.md) [-W]
- [Adding data channels refines roughly 29–52% of detected SRL process time, measured by a new percent-of-processes-refined metric](../claims/percent-processes-refined-metric-results.md) [+W]
- [The combined theory-driven and data-driven validation approach improved the match rate between trace-based SRL processes and think aloud data from 38.97% to 54.24% (training) and 34.54% to 55.09% (testing)](../claims/validation-approach-improves-match-rate.md) [+W]
- [Substantial differences existed between the time distribution of trace-extracted and think aloud-coded SRL processes: 41.66% of session duration had no think aloud code while only 3.19% had no trace process](../claims/time-distribution-differences-trace-vs-thinkaloud.md) [~W]
- [Secondary students' essay-writing trace data reveal three SRL strategies, with Read first, write next the most common](../claims/secondary-essay-three-srl-strategies.md) [+M]

## Related Research Methods

- [Coherence analysis framework and its six activity-trace measures](coherence-analysis-framework-and-its-six-activity-trace-measures.md)
- [Newell-inspired time-scale taxonomy for aligning SRL measurement to theorized process duration](newell-inspired-time-scale-taxonomy-for-aligning-srl-measurement-to-theorized-process-dura.md)

## Key Sources
- Yizhou Fan, Lyn Lim, Joep van der Graaf, Jonathan Kilgour, Mladen Raković, Johanna Moore, Inge Molenaar, Maria Bannert, Maria Bannert, Dragan Gašević. (2022). Improving the measurement of self-regulated learning using multi-channel data. Metacognition and Learning. https://doi.org/10.1007/s11409-022-09304-z
- Gloria Fernández-Nieto, Kiyoshige Garcés, Mladen Raković, Tongguang Li, Xinyu Li, Linxuan Zhao, Dragan Gašević. (2026). Self-Regulated Learning in Essay Writing: Consistency of Strategies and Impact on Outcomes. https://arxiv.org/abs/2605.14228
- Onur Ramazan, Tongguang Li, Conrad Borchers, Mladen Raković, Rui Guan, Xinyu Li, Debarshi Nath, Yizhou Fan, Luzhen Tang, Rafael Ferreira Leite de Mello, Heba Abuzayyad-Nuseibah, and Dragan Gašević. (2026). Tracing Temporal Profiles of Self-Regulated Learning in AI-Scaffolded Multi-Source Writing. arXiv preprint. https://arxiv.org/abs/2612.31569
