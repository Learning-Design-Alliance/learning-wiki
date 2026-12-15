---
type: design
id: np-session-event-logs
title: NP session event logs as embedded assessment data
description: "Newton's Playground automatically records detailed gameplay telemetry for assessment purposes."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-16
sources:
  - id: ventura-2013
    resource: "https://eric.ed.gov/?q=Assessing+Persistence+in+Educational+Games"
    title: "Ventura, M., Shute, V., & Small, M. (2013). Assessing Persistence in Educational Games. Design Recommendations for Intelligent Tutoring Systems - Volume 2: Adaptive Instructional Management. https://eric.ed.gov/?q=Assessing+Persistence+in+Educational+Games"
    author: "Ventura, M., Shute, V., & Small, M"
---

# NP session event logs as embedded assessment data

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
Newton's Playground automatically records detailed gameplay telemetry for assessment purposes. "NP automatically uploads log files to a server for each gaming session (i.e., log activity between login and logout)." Each event log for a puzzle visit records features such as game_time, pause_time, restart_count, object_count, nudge_count, erase_count, pin_count, agent vectors, ball trajectory, silver and gold trophy status, and whether the problem was solved. These logs supplied the raw data from which the game-based assessment of persistence was derived.

## Design Implications

### Context
#### Requirements
- Log files must be uploaded to a server for each gaming session between login and logout
#### Constraints
- 

### Target Learners
- middle school students

### Learning Goals
- stealth assessment of persistence during gameplay

### Claims

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Gameplay session** (elicit): [Assessment Mechanic](../elements/assessment-mechanic.md). Logs in and plays Newton's Playground puzzles, where persistence shows up as restarts, nudges, erases, and trophy pursuit.
2. **Telemetry capture** (record): no wiki element named. Each puzzle visit is automatically written to an event log of times, counts, trajectories, and trophy status.
3. **Session upload** (collect): no wiki element named. When the session ends at logout, its log files upload automatically to a server.
4. **Persistence assessment** (infer): [Assessment](../elements/assessment.md). The uploaded logs supply the raw data from which persistence is assessed.

## Related Designs
- 

## Examples
-

## Key Sources
- Ventura, M., Shute, V., & Small, M. (2013). Assessing Persistence in Educational Games. Design Recommendations for Intelligent Tutoring Systems - Volume 2: Adaptive Instructional Management. https://eric.ed.gov/?q=Assessing+Persistence+in+Educational+Games
