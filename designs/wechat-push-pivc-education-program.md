---
type: design
id: wechat-push-pivc-education-program
title: WeChat push-based PIVC education program (twice-daily micro-messages over 10 days)
description: "A mobile continuing-education intervention in which nurses received \"two to three concise educational messages regarding PIVC placement techniques were delivered through the WeChat platform twice daily (10:00 Am and 6..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-06
sources:
  - id: hu-ai-zhen-2025
    resource: "https://doi.org/10.1038/s41598-025-03430-9"
    title: "Hu Ai-zhen, Yin Xiao-ying, Luo Chen, Lu Liang-ai, Lai Hong-li, Liu Lin. (2025). Impact of a WeChat-based intervention on nurses knowledge and practice in peripheral venous catheter insertion. Scientific Reports. https://doi.org/10.1038/s41598-025-03430-9"
    author: Hu Ai-zhen, Yin Xiao-ying, Luo Chen, Lu Liang-ai, Lai Hong-li, Liu Lin
---

# WeChat push-based PIVC education program (twice-daily micro-messages over 10 days)

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A mobile continuing-education intervention in which nurses received "two to three concise educational messages regarding PIVC placement techniques were delivered through the WeChat platform twice daily (10:00 Am and 6:00 Pm) over a 10-day period". Content followed a 10-day framework from PIVC basics to complication prevention, and message design drew on cognitive load theory principles for clarity. Reading feedback was collected via WeChat to check timely reading. In the trial it outperformed a no-intervention control on knowledge and observed practice.

## Design Implications

### Context
#### Requirements
- Participants need WeChat access and schedules permitting message reading at set times; the study obtained nurses' work schedules and read-receipt feedback
#### Constraints
- Delivered to nurses at a single tertiary hospital; control nurses received no intervention during the study

### Target Learners
- Licensed clinical nurses with PIVC placement qualifications scoring below 75% on baseline knowledge assessment

### Learning Goals
- PIVC placement knowledge
- PIVC insertion and maintenance clinical practice skills

### Claims
- [Wechat Push Messages Increase Nurse Pivc Knowledge](../claims/wechat-push-messages-increase-nurse-pivc-knowledge.md) [+M]
- [Wechat Push Messages Increase Nurse Pivc Practice Scores](../claims/wechat-push-messages-increase-nurse-pivc-practice-scores.md) [+M]

## Patterns Used
- [Spaced Learning](../patterns/spaced-learning.md): distributing concise PIVC micro-messages twice daily across a 10-day schedule instead of a single massed session

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Baseline assessment** (screen): [Assess performance](../elements/assess-performance.md). Measure nurses' baseline PIVC knowledge, targeting those scoring below 75%.
2. **Spaced micro-messages** (deliver content): no wiki element named. Read two to three concise PIVC messages pushed twice daily across the 10-day framework from basics to complication prevention.
3. **Reading check** (monitor reading): no wiki element named. Confirm timely reading of the pushed messages via WeChat read-receipt feedback.
4. **Outcome assessment** (measure outcomes): [Assess performance](../elements/assess-performance.md). Show gains in PIVC knowledge and observed placement practice against control.

## Principles Applied
- [Spaced Learning](../principles/spaced-learning.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Hu Ai-zhen, Yin Xiao-ying, Luo Chen, Lu Liang-ai, Lai Hong-li, Liu Lin. (2025). Impact of a WeChat-based intervention on nurses knowledge and practice in peripheral venous catheter insertion. Scientific Reports. https://doi.org/10.1038/s41598-025-03430-9
