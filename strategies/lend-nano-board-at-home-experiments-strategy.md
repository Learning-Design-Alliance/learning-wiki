---
type: strategy
id: lend-nano-board-at-home-experiments-strategy
title: Lend students a sensor-equipped nano board to expand at-home physics experiments while protecting their smartphones
description: "The article recommends lending nano boards to students for at-home experiments, which became possible \"now that smartphones are ubiquitous\", whether as a pedagogical exercise or imposed by a pandemic situation."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-23
sources:
  - id: f-bouquet-2021
    resource: "https://store.arduino.cc/arduino-nano-33-ble-sense"
    title: "F. Bouquet, G. Creutzer, D. Dorsel, J. Vince and J. Bobroff. (2021). Enhance your smartphone with a Bluetooth Arduino nano board. https://store.arduino.cc/arduino-nano-33-ble-sense"
    author: F. Bouquet, G. Creutzer, D. Dorsel, J. Vince and J. Bobroff
---

# Lend students a sensor-equipped nano board to expand at-home physics experiments while protecting their smartphones

> **Strategy** · [All strategies](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q1` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article recommends lending nano boards to students for at-home experiments, which became possible "now that smartphones are ubiquitous", whether as a pedagogical exercise or imposed by a pandemic situation. Lending a board increases the number of possible experiments by adding sensors such as a thermometer and by substituting for the student's phone in risky activities. Example activities include monitoring temperature and pressure of a sealed jar cooled in a freezer, and measuring the thermal relaxation of hot water.

## Design Implications

### Context
#### Requirements
- Students need a smartphone with the phyphox app and the board's experiment programs, distributed via QRcodes; the board must be pre-loaded and battery-powered.
#### Constraints
- For the freezer experiment, qualitative analysis works well, while precise quantitative analysis requires care because the thermometer thermal inertia is larger than the barometer response time.

### Target Learners
- high-school students
- university students working from home

### Target Learning Goals
- thermodynamics
- ideal gas law
- thermal relaxation and heat loss

## Claims

- [The nano board's RGB light sensor supports crude Beer-Lambert spectrometry experiments, including for iPhone owners](../claims/nano-board-rgb-beer-lambert-spectrometry.md) [+W]
- [A Bluetooth microcontroller paired with a smartphone addresses the three main problems of using smartphones directly in physics experiments](../claims/nano-board-solves-smartphone-teaching-issues.md) [+W]

## Related Patterns
- [Real-Time Data Representation](../patterns/real-time-data-representation.md): carries out Capture and display

## Related Strategies

- [Deploy smartphone-based labs as flexible, low-cost complements to traditional labs across classroom, home, and remote settings](smartipl-flexible-low-cost-deployment-strategy.md)
- [Program micro:bit or Arduino sensor boards so students develop computational thinking while exploring kinematics](missionmotion-sensor-programming-computational-thinking.md)
- [Use the nano board both as a black-box measuring device and as a playground for teaching coding and electronics](nano-board-coding-electronics-playground-strategy.md)

## Examples
-

## Key Sources
- F. Bouquet, G. Creutzer, D. Dorsel, J. Vince and J. Bobroff. (2021). Enhance your smartphone with a Bluetooth Arduino nano board. https://store.arduino.cc/arduino-nano-33-ble-sense
