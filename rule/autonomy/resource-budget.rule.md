<!-- @path[rule/autonomy/resource-budget.rule.md] -->
<!-- resource envelopes, allocation hierarchy, progress evidence, and layer boundaries -->

ENVELOPE
- assign an explicit budget envelope to every autonomous execution epoch
- include applicable limits for tokens, cost, tool calls, external API requests, wall-clock time, concurrency, per-task allowance, and retries
- distinguish hard limits enforced by the runtime or orchestrator from estimated limits
- record measurement gaps and apply conservative fallback limits when provider usage data is unavailable

HIERARCHY
- allocate resources across three levels of global epoch, accepted task, and individual worker
- keep every child allocation within the remaining parent budget
- reserve global capacity for verification, integration, and recovery before delegating work
- forbid automatic budget renewal and require external authorization for a new epoch

OWNERSHIP
- assign global allocation ownership to the coordinator and forbid workers from enlarging their budgets
- reject new delegation if global capacity is insufficient, verification reserves would be consumed, concurrency is full, or expected benefit is unjustified
- separate compute resource budgets from workspace file reservations

PROGRESS
- require verifiable progress evidence through new facts, valid code changes, new passing checks, reduced uncertainty, or removed blockers
- never treat token spend, output length, tool-call count, commit count, or created tasks as progress by themselves

SEPARATION
- enforce token, cost, time, and concurrency limits in the runtime or orchestrator
- manage budget allocation, task selection, progress checks, and halt decisions in the autonomous protocol
- keep physical workspace structure, identity, metadata, and file operations in workspace tooling without turning it into a scheduler

REFERENCE
- full protocol in <reference/autonomy/resource-halting-protocol.md>

---
