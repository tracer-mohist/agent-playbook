---
id: quality-engineering-constraints
title: Engineering Quality Constraints
summary: This policy requires strict, unified, automated coding constraints that keep multi-person and multi-agent work readable, reviewable, and maintainable.
kind: policy
source: msg-0950
fidelity: adapted
---

Code must be correct, and it must also have a consistent, understandable form that supports collaboration and long-term maintenance. Quality rules should be as strict, unified, and automated as the project can maintain, especially where several people and agents share a codebase.

Cover formatting, syntax, idioms, complexity, static analysis, and architecture. Formatting means one shared code format. Syntax limits sugar, shorthand, implicit behavior, and equivalent alternative expressions. Idioms keep one shared use of customary forms and language features. Complexity control rejects unnecessary abstraction. Static analysis checks latent defects and unsafe behavior. Architecture checks module responsibility, dependency direction, and structural constraints.

When writing or revising rules, decide whether one meaning currently has several expressions and whether one canonical form should be required; which syntax sugar improves readability and which hides control flow; which language features need a limited scope of use; which conventions a linter can enforce automatically; which problems require static analysis, tests, or architecture checks; and whether current rules have gaps, false positives, or inconsistent enforcement.

Choose rules by collaboration benefit. Prefer expressions that are explicit, stable, widely understood, and easy to review. A strict rule needs a clear reason, an automated check, and maintainable tool support. An exception needs a clear scope and a recorded reason.

Inspect current configuration, tool versions, local check entry points, and CI gates before changing the quality standard. Record current strictness, missing rules, proposed additions, and maintenance cost.

Establish an engineering standard with a canonical form, strict quality gates, and stable enforcement results. Do not weaken a failing gate to claim success.
