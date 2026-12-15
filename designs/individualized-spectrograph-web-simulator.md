---
type: design
id: individualized-spectrograph-web-simulator
title: Индивидуализированный компьютерный симулятор спектрографа на базе web-приложения и Google-сервисов
description: "Симуляторы реализованы как кроссплатформенное web-приложение: стартовая страница принимает идентификационную информацию студента, PHP-скрипт загружает html-шаблон с Java-скриптами математической модели, а индивидуализ..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: заикин-ад-2021
    resource: "https://grotrian.nsu.ru"
    title: "Заикин А.Д., Заикин А.А. (2021). Эмиссионные атомные спектры. Индивидуализированные компьютерные симуляции лабораторных работ. https://grotrian.nsu.ru"
    author: Заикин А.Д., Заикин А.А
---

# Индивидуализированный компьютерный симулятор спектрографа на базе web-приложения и Google-сервисов

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
Симуляторы реализованы как кроссплатформенное web-приложение: стартовая страница принимает идентификационную информацию студента, PHP-скрипт загружает html-шаблон с Java-скриптами математической модели, а индивидуализированные параметры хранятся в Google-таблицах и передаются через сценарий Google Apps Script. В основе эмулятора лежит «алгоритм преобразования длины волны излучения в триплет RGB» по Брутону. Некоторые параметры скрыты и определяются студентом в ходе работы.

## Design Implications

### Context
#### Requirements
- Индивидуализированные параметры, хранящиеся в Google-таблице
- Сценарий Google Apps Script, опубликованный как web-приложение с уникальным URL
- Верификация персональных данных студента
#### Constraints
- Схематичность представления лабораторной установки: «реалистичности экранных изображений» не требуется

### Target Learners
- студенты университетского лабораторного практикума по физике

### Learning Goals
- измерение и обработка результатов измерения спектральных линий

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Identification** (verify identity): no wiki element named. The student's identification information is accepted and verified on the start page.
2. **Individual variant** (personalize): no wiki element named. The simulator loads with individualized parameters passed from the Google sheet via the Apps Script scenario.
3. **Simulator work** (simulate): [Simulation](../elements/simulation.md). The student works the spectrometer emulator, determining hidden parameters in the course of the work.
4. **Measurement and processing** (analyze): [Data Analysis](../elements/data-analysis.md). The student measures spectral lines and processes the measurement results.

## Related Designs
- 

## Examples
-

## Key Sources
- Заикин А.Д., Заикин А.А. (2021). Эмиссионные атомные спектры. Индивидуализированные компьютерные симуляции лабораторных работ. https://grotrian.nsu.ru
