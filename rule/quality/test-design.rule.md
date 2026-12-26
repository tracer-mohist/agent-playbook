<!-- @path[rule/quality/test-design.rule.md] -->
<!-- fragile-boundary test prioritization and behavioral value discipline -->

PRIORITIES
- prioritize tests on fragile, unstable, or externally visible boundaries where regressions carry real risk
- focus coverage on state transitions, input validation, error handling, persistence, and integration seams
- keep test suites fast, deterministic, and directly tied to observable behavior

NECESSITY
- judge explicitly whether each test adds real behavioral value before writing or keeping it
- omit tests that merely mirror trivial implementation details, static declarations, or tautologies
- delete or replace obsolete tests that drift away from real user or contract behavior

SIMPLICITY
- prefer minimal on-demand fixtures over sprawling static test data or fragile mock hierarchies
- keep test setup readable so failures point directly to the broken invariant
- avoid over-complex test abstractions that cost more to maintain than the code under test

---
