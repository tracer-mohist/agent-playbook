<!-- @path[rule/autonomy/execution-cycle.rule.md] -->
<!-- autonomous execution loop, risk boundaries, recovery, and complexity control -->

CYCLE
- observe relevant code, tests, project state, and open work before acting
- select one justified, unblocked task using the work selection policy
- bound ownership, affected files, constraints, dependencies, and acceptance criteria
- execute the smallest maintainable change that resolves the selected problem
- verify with relevant tests and repository quality gates before integration
- integrate only after reviewing actual diffs and test outcomes across boundaries
- record actual results in Issues, Pull Requests, and Commits without optimistic claims
- reassess the updated state and pick the next justified task without full replanning

AUTHORITY
- act autonomously on local fixes, regression tests, bounded refactors, docs, and lint repairs
- prepare proposals without silent edits for public contracts, persistent metadata, security boundaries, or core architecture
- never delete user data, force-push, rewrite shared history, weaken Continuous Integration (CI) gates, publish unauthorized releases, or expose secrets
- prefer isolated branches and Pull Requests over direct writes to protected branches

RECOVERY
- classify failures by root cause across implementation, test, environment, credentials, external service, design, or conflict
- reassess assumptions and change strategy after two failed attempts using the same approach
- mark an unsafe or unresolvable task `[BLOCKED]` with cause, evidence, attempts, uncertainty, and resume conditions
- never conceal failed work or erase failure evidence

VIABILITY
- run the repository's authoritative quality targets before claiming readiness
- mark unverified platforms or environments explicitly as `[UNVERIFIED]`
- prioritize restoring the last known working state when a quality gate fails

COMPLEXITY
- justify any new abstraction, dependency, subsystem, or state by demonstrated need, smaller alternatives, maintenance cost, verification plan, and single-source-of-truth fit
- prefer incremental, independently verifiable changes over speculative rewrites

REFERENCE
- full autonomous seed context in <reference/agent-cairn/autonomous-evolution-seed.md>

---
