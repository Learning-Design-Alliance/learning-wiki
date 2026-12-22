---
type: design
id: moviebrowser2-four-category-design-rationale
title: "Four-category interface design rationale: selecting a movie, browsing within-movie, playing, and social interactions"
description: "The article organizes its interface design rationale into four categories: selecting a movie (film-poster metaphor with genre/director filtering), browsing within-movie (color-coded timeline and keyframe views), playi..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-22
sources:
  - id: nazlena-mohamad-ali-2011
    title: Nazlena Mohamad Ali, Alan F. Smeaton, Hyowon Lee. (2011). Designing an Interface for a Digital Movie Browsing System in the Film Studies Domain.
    author: Nazlena Mohamad Ali, Alan F. Smeaton, Hyowon Lee
---

# Four-category interface design rationale: selecting a movie, browsing within-movie, playing, and social interactions

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article organizes its interface design rationale into four categories: selecting a movie (film-poster metaphor with genre/director filtering), browsing within-movie (color-coded timeline and keyframe views), playing a movie (static playback area to reduce eye movement), and social interactions (shareable scene notes). Browsing follows Shneiderman's mantra: "Overview first, zoom and filter, details-on-demand."

## Design Implications

### Context
#### Requirements
- Back-end movie content analysis to segment events; single-page layout combining browsing and playback
#### Constraints
- Some user-requested features (language glossary, search, script/subtitle indexing, recommendation) were not incorporated

### Target Learners
- undergraduate film studies students

### Learning Goals
- navigating and analyzing movie content for close scene analysis

### Claims

- [User Study Informed Moviebrowser2 Design](../claims/user-study-informed-moviebrowser2-design.md) [+M]
- [In a focus experiment, MOVIEBROWSER2 yielded higher satisfaction and slightly better essay outcomes than a standard player, but longer task completion times](../claims/focus-experiment-satisfaction-essay-time.md) [+W]

## Patterns Used
- [Video-Based Instruction Cycle](../patterns/video-based-instruction-cycle.md): structuring the film-analysis session around the movie as shared input: selecting and browsing the film sets a purpose before viewing, the static playback runs guided video viewing, and sharing scene notes is the post-viewing response grounded in what was watched

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Select a movie** (choose): no wiki element named. Pick a film using a film-poster metaphor with genre and director filtering.
2. **Browse within the movie** (explore): no wiki element named. Explore the film through its color-coded timeline and keyframe views.
3. **Play the movie** (watch): [Guided Video Viewing](../elements/video-viewing.md). Watch the film in a static playback area that reduces eye movement.
4. **Share scene notes** (interact): no wiki element named. Exchange shareable notes on scenes with other users.

## Related Designs
- 

## Examples
-

## Key Sources
- Nazlena Mohamad Ali, Alan F. Smeaton, Hyowon Lee. (2011). Designing an Interface for a Digital Movie Browsing System in the Film Studies Domain.
