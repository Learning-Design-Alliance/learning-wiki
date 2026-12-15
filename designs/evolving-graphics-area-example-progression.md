---
type: design
id: evolving-graphics-area-example-progression
title: One evolving example introduces each object-oriented concept in a linked progression from encapsulation to polymorphism
description: "The article's theory teaching centres on a single graphics-area example that grows: a Circle class with public radius motivates making radius private and adding setRadius(), which introduces \"the concept of encapsulat..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: guowu-yuan-2021
    resource: "https://doi.org/10.1109/TMI.2021.3068404"
    title: "Guowu Yuan, Bing Kong, Haiyan Ding, Jixian Zhang, Yang Zhao. (2021). Teaching Reform and Exploration on Object-Oriented Programming. https://doi.org/10.1109/TMI.2021.3068404"
    author: Guowu Yuan, Bing Kong, Haiyan Ding, Jixian Zhang, Yang Zhao
---

# One evolving example introduces each object-oriented concept in a linked progression from encapsulation to polymorphism

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article's theory teaching centres on a single graphics-area example that grows: a Circle class with public radius motivates making radius private and adding setRadius(), which introduces "the concept of encapsulation"; inconvenience of setting radius after each definition "derives" the construction method; object counting introduces static variables; the Cylinder class, whose "bottom surface of a cylinder is a circle", introduces inheritance; and triangles and rectangles with a unified getArea() under an abstract Graphics superclass introduce polymorphism. The same example later grounds a GUI assignment calculating all figures' areas.

## Design Implications

### Context
#### Requirements
- A base example rich enough that each new concept arises from a genuine limitation of the previous design
#### Constraints
- Printed only as the authors' design; the article reports no comparison of this progression with concept-by-concept teaching

### Target Learners
- undergraduates learning object-oriented programming with Java

### Learning Goals
- understanding encapsulation, constructors, static variables, inheritance and polymorphism as linked concepts

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Public-radius Circle** (motivate encapsulation): no wiki element named. Start with a Circle class whose public radius motivates making radius private and adding setRadius(), introducing encapsulation.
2. **Constructor derivation** (derive concept): no wiki element named. Let the inconvenience of setting radius after each definition derive the construction method.
3. **Object counting** (introduce statics): no wiki element named. Introduce static variables by counting objects in the growing example.
4. **Cylinder inheritance** (introduce inheritance): no wiki element named. Introduce inheritance through the Cylinder class, whose bottom surface is a circle.
5. **Abstract Graphics superclass** (introduce polymorphism): no wiki element named. Introduce polymorphism with triangles and rectangles sharing a unified getArea() under an abstract Graphics superclass.
6. **GUI area assignment** (apply concepts): [Application of Knowledge](../elements/application-of-knowledge.md). Ground a GUI assignment calculating all figures' areas in the same example.

## Related Designs
- 

## Examples
-

## Key Sources
- Guowu Yuan, Bing Kong, Haiyan Ding, Jixian Zhang, Yang Zhao. (2021). Teaching Reform and Exploration on Object-Oriented Programming. https://doi.org/10.1109/TMI.2021.3068404
