---
type: design
id: four-guided-micro-lab-experiments
title: Four guided experiments on Arduino, ESP32/IoT cloud, and Raspberry Pi including TensorFlow Lite object detection
description: "The proposed curriculum's close-ended component consists of four newly designed guided experiments: (1) Arduino with MQ2 gas sensor interfacing shown on an OLED display, (2) Wi-Fi communication and IoT cloud dashboard..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: fahim-hafiz-2025
    resource: "https://arxiv.org/abs/2503.05741"
    title: "Fahim Hafiz, Md. Jahidul Hoq Emon, Abid Hossain, Md. Saddam Hossain Mukta, Salekul Islam and Swakkhar Shatabda. (2025). Design of a Microprocessors and Microcontrollers Laboratory Course Addressing Complex Engineering Problems and Activities. https://arxiv.org/abs/2503.05741"
    author: Fahim Hafiz, Md. Jahidul Hoq Emon, Abid Hossain, Md. Saddam Hossain Mukta, Salekul Islam and Swakkhar Shatabda
---

# Four guided experiments on Arduino, ESP32/IoT cloud, and Raspberry Pi including TensorFlow Lite object detection

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The proposed curriculum's close-ended component consists of four newly designed guided experiments: (1) Arduino with MQ2 gas sensor interfacing shown on an OLED display, (2) Wi-Fi communication and IoT cloud dashboards using the ESP-32's built-in Wi-Fi module, (3) introduction to Raspberry Pi Gen 4 Model B/B+ with ultrasonic distance measurement, and (4) image and video processing with the Pi camera. The article states there are "four newly designed guided experiments based on Arduino, ESP module, IoT cloud, and RPi", and that in experiment 4 students "complete object detection using TensorFlow Lite and OpenCV which make them prepared to solve computer vision-related problems". The experiments are assessed through Class Performance, Lab Reports, Mid Exam and Final Quiz carrying 40% of marks.

## Design Implications

### Context
#### Requirements
- Experiments are assessed through Class Performance, Lab Reports, Mid Exam (Hardware Setup), and Final Quiz carrying a total of 40% marks
- Students complete additional lab-report tasks such as interfacing DHT11/DHT22 sensors and building IoT systems integrating both experiments
#### Constraints
- The guided experiments cover course outcomes CO1 and CO2 in the new curriculum

### Target Learners
- 8th-semester undergraduate Computer Science and Engineering students

### Learning Goals
- Interfacing sensors and displays with microcontrollers
- Cloud-based IoT monitoring and control
- Image and video processing with machine learning toolkits

### Claims
- Stakeholder Feedback Prioritised Rpi Esp32 [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Guided experiment 1: Arduino gas sensor** (Guided practice): [Guided Practice](../elements/guided-practice.md). Interface an MQ2 gas sensor with Arduino and show readings on an OLED display.
2. **Guided experiment 2: ESP32 IoT cloud** (Guided practice): [Guided Practice](../elements/guided-practice.md). Use the ESP-32's built-in Wi-Fi module for Wi-Fi communication and IoT cloud dashboards.
3. **Guided experiment 3: Raspberry Pi ultrasonic** (Guided practice): [Guided Practice](../elements/guided-practice.md). Get introduced to the Raspberry Pi Gen 4 and measure distance with an ultrasonic sensor.
4. **Guided experiment 4: object detection** (Guided practice): [Guided Practice](../elements/guided-practice.md). Process images and video with the Pi camera and complete object detection using TensorFlow Lite and OpenCV.
5. **Additional lab-report tasks** (Extend and integrate): [Submission](../elements/submission.md). Complete extra lab-report tasks such as interfacing DHT11/DHT22 sensors and building IoT systems integrating both experiments.
6. **Assessment** (Assess performance): [Assess performance](../elements/assess-performance.md). Measure performance through Class Performance, Lab Reports, Mid Exam and Final Quiz worth 40% of marks.

## Related Designs
- 

## Examples
-

## Key Sources
- Fahim Hafiz, Md. Jahidul Hoq Emon, Abid Hossain, Md. Saddam Hossain Mukta, Salekul Islam and Swakkhar Shatabda. (2025). Design of a Microprocessors and Microcontrollers Laboratory Course Addressing Complex Engineering Problems and Activities. https://arxiv.org/abs/2503.05741
