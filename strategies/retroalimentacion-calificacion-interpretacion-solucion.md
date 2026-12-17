---
type: strategy
id: retroalimentacion-calificacion-interpretacion-solucion
title: "Retroalimentación tras el calificado: calificación numérica, interpretación cualitativa y solución propuesta de cada ejercicio"
description: "Después del botón calificar, el sistema entrega tres capas de retroalimentación: la calificación numérica de 0 a 10, una interpretación breve (INSUFICIENTE, SUFICIENTE, REGULAR, BIEN, MUY BIEN o EXCELENTE) basada en e..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-19
sources:
  - id: juan-josé-jiménez-torres-2023
    resource: "https://arxiv.org/abs/2302.08006"
    title: "Juan José Jiménez-Torres. (2023). Un sistema automatizado para el adiestramiento y evaluación de estudiantes de física ante exámenes cerrados. A preprint. https://arxiv.org/abs/2302.08006"
    author: Juan José Jiménez-Torres
---

# Retroalimentación tras el calificado: calificación numérica, interpretación cualitativa y solución propuesta de cada ejercicio

> **Strategy** · [All strategies](index.md)
> **Evidence** · no claims cited

## Description
Después del botón calificar, el sistema entrega tres capas de retroalimentación: la calificación numérica de 0 a 10, una interpretación breve (INSUFICIENTE, SUFICIENTE, REGULAR, BIEN, MUY BIEN o EXCELENTE) basada en el sistema de caliﬁcaciones de México, y «una propuesta para la solución de cada uno de los ejercicios». El artículo contrasta esto con sitios que «únicamente se limitan a entregar una caliﬁcación, sin mostrar la física de la solución correcta», dejando al estudiante sin saber por qué su respuesta es incorrecta.

## Design Implications

### Context
#### Requirements
- Ejercicios con soluciones elaboradas y cargadas en el sistema para mostrarlas tras el calificado
- Escala de interpretación deﬁnida (0–5.99 INSUFICIENTE hasta 9.5–10 EXCELENTE)
#### Constraints
- La interpretación cualitativa está basada en el sistema de caliﬁcaciones de la educación en México (SEP 1978)

### Target Learners
- Estudiantes de física de bachillerato y primer año universitario

### Target Learning Goals
- Comparar las respuestas propias con las soluciones para identiﬁcar discrepancias
- Fortalecer la capacidad de solución de ejercicios cerrados

## Related Patterns
- [Generate-Compare-Revise Cycles](../patterns/generate-compare-revise-cycles.md): carries out Compare

## Related Strategies
- 

## Examples
-

## Key Sources
- Juan José Jiménez-Torres. (2023). Un sistema automatizado para el adiestramiento y evaluación de estudiantes de física ante exámenes cerrados. A preprint. https://arxiv.org/abs/2302.08006
