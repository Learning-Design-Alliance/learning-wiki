---
type: design
id: rss-feed-h323-mcl-pattern
title: Mobile collaborative learning supported through RSS-feed content sharing plus real-time H.323 communication
description: "The article's MCL architecture combines asynchronous and synchronous collaboration."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: khaled-elleithy-2012
    resource: "https://scholar.google.com/scholar?q=Fostering+of+innovative+usability+testing+to+develop+mobile+application+for+mobile+collaborative+learning"
    title: "Khaled Elleithy, Abdul Razaque. (2012). Fostering of innovative usability testing to develop mobile application for mobile collaborative learning (MCL). ICGST-AIML Journal, Volume 12, Issue 1, July 2012. https://scholar.google.com/scholar?q=Fostering+of+innovative+usability+testing+to+develop+mobile+application+for+mobile+collaborative+learning"
    author: Khaled Elleithy, Abdul Razaque
---

# Mobile collaborative learning supported through RSS-feed content sharing plus real-time H.323 communication

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article's MCL architecture combines asynchronous and synchronous collaboration. Participants store files, audio and video in a store component, upload them to RSS feeds, and notify their collaborative group by multicasting message; members then download the required information from the requesting user's RSS feed and begin collaboration. Synchronous discussion is supported "by using H.323 at the server side to facilitate the real-time audio and video communication", whose point-to-multipoint provision lets all members participate simultaneously while maintaining quality of service.

## Design Implications

### Context
#### Requirements
- A server with H.323 support
- RSS feeds for each user to put and get contents
- Multicasting messaging to notify group members
#### Constraints
- The article notes handheld device limitations such as small screen size, low resolution, limited memory and bandwidth can hinder effective MCL

### Target Learners
- students in collaborative groups
- teachers
- administrators

### Learning Goals
- sharing and updating course contents
- group discussion of multimedia materials
- collaborative learning anytime and anywhere

### Claims
- Group Application Android Mcl [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Store content** (captures materials): no wiki element named. Participants store files, audio and video in the store component.
2. **Publish to feed** (shares content): no wiki element named. Learners upload their stored materials to their RSS feed.
3. **Notify group** (alerts members): [Communication Channels](../elements/communication-channels.md). The requesting user multicasts a message to notify their collaborative group.
4. **Retrieve materials** (gets content): no wiki element named. Group members download the required information from the requesting user's RSS feed.
5. **Collaborate asynchronously** (works together): [Peer Collaboration](../elements/peer-collaboration.md). Members begin collaboration on the shared multimedia materials.
6. **Discuss synchronously** (talks in real time): [Collaborative Discussion](../elements/collaborative-discussion.md). All members join real-time audio and video discussion via H.323 point-to-multipoint communication.

## Related Designs
- 

## Examples
-

## Key Sources
- Khaled Elleithy, Abdul Razaque. (2012). Fostering of innovative usability testing to develop mobile application for mobile collaborative learning (MCL). ICGST-AIML Journal, Volume 12, Issue 1, July 2012. https://scholar.google.com/scholar?q=Fostering+of+innovative+usability+testing+to+develop+mobile+application+for+mobile+collaborative+learning
