---
type: design
id: eurogame-escape-room-concept
title: "Eurogame escape room concept: mandatory sequential physics puzzles combined with optional, arbitrary Eurogame puzzles scored by a victory point system"
description: "The article combines a sequential escape-room structure, in which mandatory physics puzzles (PPs) must be solved in order, with a European board game layer: optional Eurogame puzzles (EPs) earn victory points (VP) in..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: sascha-albert-bräuninger-2024
    resource: "https://arxiv.org/abs/2406.15454"
    title: "Sascha Albert Bräuninger, Damian Alexander Motz, Matthias Lüpke, Hermann Seifert. (2024). Escape Room combined with European Board Game Concepts for self-adjusted Challenge Levels: An educational Eurogame Escape Room in Physics. https://arxiv.org/abs/2406.15454"
    author: Sascha Albert Bräuninger, Damian Alexander Motz, Matthias Lüpke, Hermann Seifert
---

# Eurogame escape room concept: mandatory sequential physics puzzles combined with optional, arbitrary Eurogame puzzles scored by a victory point system

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article combines a sequential escape-room structure, in which mandatory physics puzzles (PPs) must be solved in order, with a European board game layer: optional Eurogame puzzles (EPs) earn victory points (VP) in any arbitrary and independent sequence, allowing self-adjusted challenge levels by student choice. The authors write that "EPs are optional and arbitrary puzzles" and that the VP system lets them "introduce puzzles without a strong topical connection to the subject of interest". A semester-long score list compares groups' VP per run, and PP points also serve as a fallback so players do not end with 0 VP and as a support mechanism by halving points to sell ideas.

## Design Implications

### Context
#### Requirements
- An e-game master who is available by phone with diluted visits to check the workflow
- Knowledge-transfer documents per physics puzzle so every questionnaire question could be answered by them
- A rulebook explaining the VP system with a list of point values for PPs and EPs
#### Constraints
- The article states the eEERP's processing time of 2.5 hours and required intensity should not be used for Group A students (high-end physics education), at least with the presented knowledge-transfer documents
- The article notes the definition of Eurogames is not rigid or sharp from an academic point of view

### Target Learners
- First-semester veterinary medicine students aged 18-22 (Group C: basic physics knowledge)

### Learning Goals
- Stabilisation, repetition and application of physics knowledge from lectures
- Slight extension of knowledge by exemplification and veterinary-associated cases
- Training of experimental skills and hands-on mentality
- Decision-making and setting priorities by gauging puzzles

### Claims
- [Eerp Significant Knowledge Increase](../claims/eerp-significant-knowledge-increase.md) [+M]
- [Eerp Acceptance Ratings](../claims/eerp-acceptance-ratings.md) [+M]

## Patterns Used
- [Educational Escape Room](../patterns/educational-escape-room.md): The design's core sequence is a time-boxed, team-based escape room in which a narrative-framed chain of mandatory physics puzzles must be solved in order, with knowledge-transfer documents supporting the content puzzles and assessment of physics learning

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Mandatory physics puzzle chain** (Solve in order): no wiki element named. Works through the escape room's narrative-framed physics puzzles, each of which must be solved before the next.
2. **Knowledge-transfer support** (Build background): no wiki element named. Reads the knowledge-transfer documents provided per physics puzzle to answer the questionnaire questions.
3. **Optional Eurogame puzzle choice** (Choose challenges): [Decision-Making](../elements/decision-making.md). Gauges and selects optional Eurogame puzzles in any sequence, adjusting their own challenge level.
4. **Victory point scoring** (Score performance): [Assess performance](../elements/assess-performance.md). Earns victory points for puzzles, with group scores compared on a semester-long list and physics puzzle points as a fallback.

## Related Designs
- 

## Examples
-

## Key Sources
- Sascha Albert Bräuninger, Damian Alexander Motz, Matthias Lüpke, Hermann Seifert. (2024). Escape Room combined with European Board Game Concepts for self-adjusted Challenge Levels: An educational Eurogame Escape Room in Physics. https://arxiv.org/abs/2406.15454
