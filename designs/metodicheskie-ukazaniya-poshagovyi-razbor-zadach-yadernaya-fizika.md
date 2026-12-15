---
type: design
id: metodicheskie-ukazaniya-poshagovyi-razbor-zadach-yadernaya-fizika
title: Пошаговый разбор задач с указаниями, выводом формул и численными ответами как формат методических указаний
description: Пособие построено как сборник задач, каждая из которых сопровождается разделом «Указание», пошаговой выкладкой с нумерованными уравнениями и завершается блоком «Ответ».
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-23
sources:
  - id: троицкая-ни-2005
    resource: "https://www.spbstu.ru"
    title: "Троицкая Н.И. (2005). Методические указания к решению задач по ядерной физике. Санкт-Петербургский Государственный Политехнический Университет. https://www.spbstu.ru"
    author: Троицкая Н.И
---

# Пошаговый разбор задач с указаниями, выводом формул и численными ответами как формат методических указаний

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
Пособие построено как сборник задач, каждая из которых сопровождается разделом «Указание», пошаговой выкладкой с нумерованными уравнениями и завершается блоком «Ответ». Автор формулирует цель так: «Основная цель сборника – выработать у студентов навыки научно-исследовательского подхода к решению практических задач по ядерной физике». Формат объединяет справочные сведения, теорию и эталонные решения.

## Design Implications

### Context
#### Requirements
- Задачи должны сопровождаться указанием с необходимыми формулами и обозначениями, а решение — пошаговой выкладкой с эталонным ответом
#### Constraints
- Составлено для практических занятий к курсу лекций «Ядерная физика» для студентов 4-х курсов физико-механического факультета по специальностям «Техническая физика» и «Медицинская ядерная физика»

### Target Learners
- студенты 4-го курса физико-механического факультета

### Learning Goals
- навыки научно-исследовательского подхода к решению практических задач по ядерной физике

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Problem** (present problem): [Problem Presentation](../elements/problem-presentation.md). Takes up a practical nuclear-physics problem from the collection of tasks.
2. **Hint («Указание»)** (guide): [Provide guidance](../elements/provide-guidance.md). Reads the «Указание» section supplying the formulas and notations needed for the solution.
3. **Step-by-step derivation** (model solution): [Worked Examples](../elements/worked-examples.md). Follows the step-by-step derivation with numbered equations through the reference solution.
4. **Answer («Ответ»)** (verify): no wiki element named. Checks the result against the reference answer that closes each problem.

## Related Designs
- 

## Examples
-

## Key Sources
- Троицкая Н.И. (2005). Методические указания к решению задач по ядерной физике. Санкт-Петербургский Государственный Политехнический Университет. https://www.spbstu.ru
