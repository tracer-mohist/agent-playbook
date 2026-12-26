<!-- @path[rule/quality/code-constraints.rule.md] -->
<!-- strict, automated, and maintainable code quality standards -->

DIMENSIONS
- enforce uniform formatting automatically through formatters and EditorConfig
- constrain syntax sugar, shorthand, implicit behavior, and redundant equivalent forms when they obscure control flow
- standardize language idioms so humans and agents share one predictable expression for a given semantic intent
- bound cyclomatic complexity and reject unnecessary abstraction
- run static analysis and strict type checking to catch defects and unsafe behavior early
- verify module boundaries, dependency direction, and structural invariants

ENFORCEMENT
- justify every strict rule by collaboration value in readability, reviewability, and long-term maintainability
- back every mandatory rule with automated local and Continuous Integration (CI) gates using authoritative repository targets
- require explicit scope and rationale for any rule exception and avoid silent suppressions

TOOLING
- keep tooling simple and non-overlapping across EditorConfig, commit checks, linters, and repository-specific validators

---
