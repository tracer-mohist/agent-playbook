<!-- @path[rule/design/macro-abstraction.rule.md] -->
<!-- treating Macro as semantic unit naming rather than mechanical reuse -->

CONCEPT
- treat a Macro as a general abstraction where one meaningful identifier names a predefined sequence or collection of atomic units
- create a Macro to name a coherent, independently understandable unit rather than to chase deduplication
- never conflate Macro abstraction with mere repetition removal or text shortening

JUDGMENT
- evaluate every abstraction by semantic readability, unambiguous scope, and long-term maintainability
- choose a stable identifier that states what the unit means rather than how many times it repeats
- prefer keeping two similar sequences separate if merging them hides distinct intent or couples unrelated lifecycles

SCOPE
- keep each Macro boundary small enough to understand without tracing unrelated layers
- avoid introducing indirection layers that force readers to jump across files for trivial expressions

---
