AUTONOMOUS RESOURCE AND HALTING PROTOCOL

1. Purpose

Ensure that autonomous agents and agent groups operate within explicit resource limits and can voluntarily stop without being forced to manufacture completion.

The system must preserve project integrity even when:

- Resources are exhausted.
- Work stops progressing.
- Dependencies become unavailable.
- Agents disagree.
- Execution is interrupted.
- Verification cannot be completed.
- No justified work remains.

Autonomy does not imply unlimited execution.

2. Resource Budget

Every autonomous execution epoch must have an explicit budget envelope.

The envelope may include:

- Input and output tokens.
- Financial cost.
- Tool calls.
- External API requests.
- Wall-clock duration.
- Maximum concurrent workers.
- Per-task execution allowance.
- Retry allowance.

Distinguish hard limits from estimated limits.

Hard limits must be enforced by the Agent runtime or orchestrator, not merely by prompt instructions.

When provider usage data is unavailable, record the limitation and use conservative alternative limits.

Budget Hierarchy

Use three allocation levels:

1. Global budget: entire autonomous epoch.
2. Task budget: an accepted task.
3. Agent budget: an individual execution worker.

A child allocation must never exceed the remaining parent budget.

The coordinator must reserve sufficient resources for verification, integration, and recovery.

No automatic budget renewal.

A new epoch requires a new externally authorized budget allocation.

3. Resource Ownership

The coordinator owns global allocation.

Workers may use their assigned budgets but cannot enlarge them.

Workers must report resource usage when reliable measurements are available.

The coordinator must reject new delegation when:

- Global capacity is insufficient.
- Verification reserves would be consumed.
- Maximum concurrency has been reached.
- The new task has no justified expected benefit.

Do not confuse compute budgets with Workspace file-resource reservations.

4. Execution Outcomes

Every execution may return one of the following outcomes:

- COMPLETE: acceptance criteria are verified.
- YIELD: voluntarily end the current execution while preserving work.
- BLOCK: an external prerequisite prevents progress.
- HALT: terminate the current autonomous epoch for safety or resource reasons.

YIELD is not failure and is not completion.

A yielded task remains resumable.

A blocked task records its missing prerequisite and must not be repeatedly polled without a relevant state change.

A HALT ends the current autonomous epoch without destroying project state.

5. Voluntary Halt Conditions

An agent should yield when:

1. The objective is no longer valid.
2. No new evidence or meaningful progress is emerging.
3. Repeated attempts have not changed the result.
4. The expected value of another attempt does not justify its cost.
5. The required environment or authority is unavailable.
6. The next action would violate an invariant.
7. The task exceeds its assigned resource envelope.

An agent must not invent results, weaken acceptance criteria, or alter project scope merely to claim completion.

When uncertain whether it should continue, preserve the current state and report the uncertainty.

6. Progress Evidence

Progress must be demonstrated by at least one of:

- New verifiable evidence.
- A valid implementation change.
- A new successful verification result.
- A meaningful reduction in uncertainty.
- Removal of a real dependency or blocker.

Token consumption, output length, number of tool calls, number of commits, and number of created tasks are not evidence of progress by themselves.

7. Stagnation Policy

The coordinator evaluates progress at meaningful checkpoints.

Initial policy:

- Two consecutive checkpoints without substantive progress require reassessment.
- Two substantially identical failed approaches require a change of approach.
- Repeated failure without new evidence should result in YIELD or BLOCK.
- No-progress tasks must not trigger unlimited worker replacement.

The thresholds are configurable and may be revised based on observed behavior.

Stagnation is a health condition, not proof that the underlying objective is impossible.

8. Group-Level Halt

Terminate the current autonomous epoch when:

- The global budget is exhausted.
- Repository integrity cannot be established.
- A critical safety invariant is violated.
- Required verification cannot be performed safely.
- Repeated integration failures make the current state uncertain.
- All remaining tasks require unavailable authority.
- No eligible task has sufficient justification.

Do not create speculative work to prevent the system from becoming idle.

9. Quiescent State

A stable project with no justified pending work is a valid terminal state.

QUIESCENT means:

- No currently accepted task requires execution.
- Project quality gates are healthy.
- No known critical defect remains unaddressed.
- Remaining work is speculative, deferred, blocked, or awaiting authorization.

Do not interpret quiescence as failure.

Resume only when new evidence, requirements, available resources, or external conditions justify further work.

10. Work Preservation

Before YIELD, BLOCK, or HALT:

- Preserve user changes.
- Record the current task and baseline revision.
- Record verified progress.
- Record failed attempts and their results.
- Record unresolved uncertainty.
- Record remaining budget when measurable.
- State explicit resumption conditions.

Do not discard partially completed work merely because an execution stops.

Do not claim DONE without acceptance evidence.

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
