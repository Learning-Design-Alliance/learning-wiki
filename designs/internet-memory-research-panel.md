---
type: design
id: internet-memory-research-panel
title: "Internet Memory Research panel: a web-based longitudinal testing panel for multi-session long-term memory experiments"
description: "The study used a laboratory-formed \"Internet Memory Research panel\" of 1354 subjects for long-term repeat testing, with the experiment run on a web server using the open source LAMP framework and accessible from any s..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-26
sources:
  - id: nicholas-j-cepeda-2008
    resource: "https://doi.org/10.1111/j.1467-9280.2008.02209.x"
    title: "Nicholas J. Cepeda, Edward Vul, Doug Rohrer, John T. Wixted, and Harold Pashler. (2008). Spacing effects in learning: A temporal ridgeline of optimal retention. Psychological Science, 19(11). https://doi.org/10.1111/j.1467-9280.2008.02209.x"
    author: Nicholas J. Cepeda, Edward Vul, Doug Rohrer, John T. Wixted, and Harold Pashler
---

# Internet Memory Research panel: a web-based longitudinal testing panel for multi-session long-term memory experiments

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 2 studies (2 review), `q2` · 0 of 2 report an effect size · 2 claims rest on one study

## Description
The study used a laboratory-formed "Internet Memory Research panel" of 1354 subjects for long-term repeat testing, with the experiment run on a web server using the open source LAMP framework and accessible from any standard web browser. The appendix argues web-collected data are credible: comparing roughly matched gap and RI values, average final-test performance was 41% in the internet study versus 45% in the laboratory benchmark, and the proportion of "surprisingly good" performers (85%+ correct) was 2.6% online versus 2.1% in the lab, offering little evidence of cheating.

## Design Implications

### Context
#### Requirements
- Email reminders to prompt subjects to return for later sessions; time windows for session completion
#### Constraints
- Non-completion rates increased at longer delays, though completers and non-completers showed no reliable differences in initial performance or demographics

### Target Learners
- adult volunteer panel members (mean age 34, 72% female)

### Learning Goals
- retention of obscure but true trivia facts

### Claims

- [Repeated retrieval enhances long-term retention more than repeated study, with multiple tests better than one (review-reported laboratory studies with undergraduates)](../claims/repeated-retrieval-beats-restudy-long-term.md) [+W]
- [Repeatedly recalling a text without feedback or rereading produces the best one-week retention, while repeated studying leads on a final test at the end of the session](../claims/repeated-recall-without-feedback-beats-repeated-study-at-one-week-but-not-five-minutes.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Join the panel** (enroll): no wiki element named. Joins the laboratory-formed volunteer panel for multi-session long-term memory experiments.
2. **First web session** (test): no wiki element named. Completes an initial recall session on trivia facts through the browser-based experiment.
3. **Reminder to return** (prompt): no wiki element named. Receives email prompts to come back for later sessions within set completion windows.
4. **Spaced retest sessions** (retrieval): [Retrieval Practice](../elements/retrieval-practice.md). Returns at longer delays to recall the trivia again across repeat sessions.
5. **Final test** (assess): [Assess performance](../elements/assess-performance.md). Takes a final test measuring long-term retention after the retention interval.

## Principles Applied
- [Retrieval Practice](../principles/retrieval-practice.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Nicholas J. Cepeda, Edward Vul, Doug Rohrer, John T. Wixted, and Harold Pashler. (2008). Spacing effects in learning: A temporal ridgeline of optimal retention. Psychological Science, 19(11). https://doi.org/10.1111/j.1467-9280.2008.02209.x
