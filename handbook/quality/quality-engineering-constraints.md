---
id: quality-engineering-constraints
title: Engineering Quality Constraints
summary: This policy requires strict, unified, automated coding constraints that keep multi-person and multi-agent work readable, reviewable, and maintainable.
kind: policy
source: msg-0950
fidelity: adapted
---

# Engineering Quality Constraints

Code must be correct, and it must also have a consistent, understandable form that supports collaboration and long-term maintenance. Quality rules should be as strict, unified, and automated as the project can maintain, especially where several people and agents share a codebase.

## Scope of constraints

Cover these areas:

- Formatting: one shared code format.
- Syntax: limits on sugar, shorthand, implicit behavior, and equivalent alternative expressions.
- Idioms: one shared use of customary forms and language features.
- Complexity: control of complexity and unnecessary abstraction.
- Static analysis: checks for latent defects and unsafe behavior.
- Architecture: checks for module responsibility, dependency direction, and structural constraints.

## Design questions

When writing or revising rules, decide:

- Whether one meaning currently has several expressions, and whether one canonical form should be required.
- Which syntax sugar improves readability, and which hides control flow or raises understanding cost.
- Which language features need a limited scope of use.
- Which conventions a linter can enforce automatically.
- Which problems require static analysis, tests, or architecture checks.
- Whether current rules have gaps, false positives, or inconsistent enforcement.

## Collaboration standard

Choose rules by collaboration benefit. Prefer expressions that are explicit, stable, widely understood, and easy to review.

A strict rule needs a clear reason, an automated check, and maintainable tool support. An exception needs a clear scope and a recorded reason.

Inspect current configuration, tool versions, local check entry points, and CI gates before changing the quality standard. Record current strictness, missing rules, proposed additions, and maintenance cost.

## Objective

Establish an engineering standard with a canonical form, strict quality gates, and stable enforcement results. Do not weaken a failing gate to claim success.
