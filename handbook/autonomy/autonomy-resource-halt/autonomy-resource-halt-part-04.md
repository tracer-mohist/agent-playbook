---
id: autonomy-resource-halt-part-04
title: Autonomous Resource and Halting Protocol, Part 4
summary: This verbatim part records work preservation, authority boundaries, responsibility separation, and the core principle.
kind: policy
source: msg-0300
fidelity: verbatim
---


11. Authority Boundaries

Workers may voluntarily yield their own execution.

The coordinator may suspend or reassign tasks within the approved scope.

No agent may independently increase the global budget, weaken mandatory quality gates, change the project mission, or authorize destructive operations.

High-risk architectural changes and formal releases retain external authorization requirements.

12. Separation of Responsibilities

Agent runtime or orchestrator:

- Enforces token, cost, execution, time, and concurrency limits.

Autonomous protocol:

- Allocates budgets.
- Selects tasks.
- Evaluates progress.
- Decides to continue, yield, block, or halt.

Workspace CLI:

- Manages physical workspace structure, identities, metadata, and safe file operations.

Do not turn Workspace CLI into an Agent resource scheduler.

13. Core Principle

Preserve project viability over task completion.

A safe and honest stop is preferable to an unverified or destructive completion.

A stable project is preferable to unnecessary activity.
