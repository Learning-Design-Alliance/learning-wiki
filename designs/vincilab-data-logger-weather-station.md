---
type: design
id: vincilab-data-logger-weather-station
title: VinciLab data-logger weather station for ready-made long-term data collection
description: A weather-station version built with the Coach system for STEM education and a VinciLab data logger, intended for schools whose primary goal is working with measured data rather than construction and programming.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: m-hruška-and-m-plesch-2025
    resource: "https://doi.org/10.1088/1742-6596/3155/1/012015"
    title: "M Hruška and M Plesch. (2025). The use of a simple digital weather station (not only) in teaching physics. Journal of Physics: Conference Series 3155 (2025) 012015. https://doi.org/10.1088/1742-6596/3155/1/012015"
    author: M Hruška and M Plesch
---

# VinciLab data-logger weather station for ready-made long-term data collection

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A weather-station version built with the Coach system for STEM education and a VinciLab data logger, intended for schools whose primary goal is working with measured data rather than construction and programming. Pressure, temperature, and humidity sensors were installed in a 0.5 L plastic bottle on a windowsill out of direct sunlight, with the pressure sensor left in the room. The measurement used "a VinciLab data logger, set for long-term measurement (72 hours), with data recording every minute", after which data was processed in MS Excel.

## Design Implications

### Context
#### Requirements
- A VinciLab data logger and suitable sensors; data is transferred via USB flash drive after measurement and processed in Coach 7 software or MS Excel
#### Constraints
- The pressure sensor was kept indoors while temperature and humidity sensors were placed outdoors in a plastic bottle, so measured quantities come from different locations

### Target Learners
- secondary school students focusing on data acquisition, processing, and evaluation

### Learning Goals
- long-term measurement of atmospheric quantities
- data processing and graphing in MS Excel

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Sensor setup** (prepare): no wiki element named. Install pressure, temperature, and humidity sensors in a plastic bottle on a windowsill, keeping the pressure sensor indoors.
2. **Long-term measurement** (collect): no wiki element named. Run the VinciLab data logger for 72 hours, recording data every minute.
3. **Data transfer** (transfer): no wiki element named. Move the recorded data off the logger via USB flash drive after the measurement ends.
4. **Processing and graphing** (analyze): [Data Analysis](../elements/data-analysis.md). Process the measured atmospheric data and graph it in Coach 7 or MS Excel.

## Related Designs
- 

## Examples
-

## Key Sources
- M Hruška and M Plesch. (2025). The use of a simple digital weather station (not only) in teaching physics. Journal of Physics: Conference Series 3155 (2025) 012015. https://doi.org/10.1088/1742-6596/3155/1/012015
