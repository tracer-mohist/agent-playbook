<!-- @path[rule/collaboration/change-units.rule.md] -->
<!-- conceptual boundaries for Issue, Pull Request, Commit, and verification -->

ISSUE
- define an Issue as an objective engineering proposition covering a problem, requirement, or maintenance condition
- specify the expected state and verifiable acceptance criteria independently of implementation choices
- keep observations, expectations, assumptions, unknowns, and interpretations clearly separated
- preserve solution-space freedom by keeping implementation proposals outside the normative Issue description

PULL REQUEST
- define a Pull Request as a bounded, coherent, independently reviewable engineering change unit
- state the change objective, scope, implementation plan, actual modifications, and verification evidence
- allow one Pull Request to contain multiple commits and decompose large changes into multiple Pull Requests with explicit integration dependencies
- avoid forcing a rigid one-Issue-per-Pull-Request mapping when scope justifies decomposition or grouping

COMMIT
- define a Commit as an atomic, logically coherent step in development history
- follow Conventional Commits 1.0.0 so commit history remains readable and machine-checkable
- keep Commit boundaries independent from Pull Request boundaries
- keep squash-merge commit messages conformant to the repository commit format without raw auto-generated commit lists

RELATIONSHIP
- let Issues establish what should hold, Pull Requests organize and deliver changes, Commits record logical steps, and verification prove acceptance criteria
- never conflate these four engineering responsibilities

---
