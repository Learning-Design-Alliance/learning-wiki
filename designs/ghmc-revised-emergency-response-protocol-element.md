---
type: design
id: ghmc-revised-emergency-response-protocol-element
title: Revised heavy ion facility emergency response protocol with emergency buttons and monitoring systems
description: "The project produced a revised emergency response protocol for the heavy ion facility, illustrated in figure 2, in which \"the emergency button is used to gather the first responders, ensure rapid activation of the MET..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-08
sources:
  - id: kawamura-hidemasa-2022
    resource: "https://doi.org/10.1136/bmjoq-2021-001578"
    title: "Kawamura Hidemasa, Komatsu Yasuhiro, Tanaka Kazumi, Kanamoto Masafumi, Tobe Masaru, Usami Chisato, Hinohara Hiroshi, Oshima Kiyohiro, Kitada Yoko, Tsuda Kazuhisa, Ogano Tomoaki, Shimada Hirofumi, Ohno Tatsuya. (2022). Implementation of a rapid response system at an isolated radiotherapy facility through simulation training. BMJ Open Quality. https://doi.org/10.1136/bmjoq-2021-001578"
    author: Kawamura Hidemasa, Komatsu Yasuhiro, Tanaka Kazumi, Kanamoto Masafumi, Tobe Masaru, Usami Chisato, Hinohara Hiroshi, Oshima Kiyohiro, Kitada Yoko, Tsuda Kazuhisa, Ogano Tomoaki, Shimada Hirofumi, Ohno Tatsuya
---

# Revised heavy ion facility emergency response protocol with emergency buttons and monitoring systems

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The project produced a revised emergency response protocol for the heavy ion facility, illustrated in figure 2, in which "the emergency button is used to gather the first responders, ensure rapid activation of the MET call from the facility's reception desk and coordinate the MET and patient transport." Supporting equipment included emergency buttons throughout the building sounding alarms at the reception staff station, antennas for monitoring devices, a central monitor in the operator's room, and a monitoring information-sharing system using tablet terminals. The protocol and equipment were confirmed to work in both simulation sessions.

## Design Implications

### Context
#### Requirements
- Emergency buttons placed throughout the building
- cooperation between the ICU and the emergency department
- identification of the shortest ICU-to-facility route
#### Constraints
- Electronic equipment use in the treatment room is limited because of neutron emissions from the treatment beam

### Target Learners
- GHMC staff including receptionists, physicists, technicians, nurses and physicians

### Learning Goals
- rapid emergency detection and MET activation
- coordinated patient transport

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Emergency alert** (alert): [Communication Channels](../elements/communication-channels.md). Staff press a building-wide emergency button whose alarm sounds at the reception staff station.
2. **Gather responders** (mobilize): no wiki element named. The button signal gathers first responders to the emergency.
3. **MET activation** (activate): no wiki element named. The facility's reception desk rapidly activates the MET call.
4. **Coordinated transport** (coordinate): [Communication Channels](../elements/communication-channels.md). Teams coordinate the MET and patient transport while sharing monitoring information on tablet terminals.
5. **Simulation rehearsal** (practice): [Simulation](../elements/simulation.md). Staff run the revised protocol and equipment through simulation sessions to confirm they work.

## Related Designs
- 

## Examples
-

## Key Sources
- Kawamura Hidemasa, Komatsu Yasuhiro, Tanaka Kazumi, Kanamoto Masafumi, Tobe Masaru, Usami Chisato, Hinohara Hiroshi, Oshima Kiyohiro, Kitada Yoko, Tsuda Kazuhisa, Ogano Tomoaki, Shimada Hirofumi, Ohno Tatsuya. (2022). Implementation of a rapid response system at an isolated radiotherapy facility through simulation training. BMJ Open Quality. https://doi.org/10.1136/bmjoq-2021-001578
